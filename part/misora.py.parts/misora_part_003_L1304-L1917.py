    _TK_VAR_ATTRS = (
        "var_log_to_file", "var_xuat_safety_backup", "var_log_level",
        "var_console_autoscroll", "var_continuous_view", "var_preview_compiled",
        "var_show_ngui_ribbon", "var_show_left_panel", "var_show_line_numbers",
        "var_show_column_ruler", "var_case", "var_regex", "var_ignore_ws",
        "var_inc_bundles", "var_inc_text", "folder_path_var",
        "var_dialogue_box_sel", "var_font_family", "var_custom_font",
        "var_dlg_font_sz", "var_raw_font_sz", "var_ui_font_sz", "var_preset",
        "var_glossary_filter", "var_sync_xuat", "var_mtl_all_engine",
        "var_box0_title", "var_box0_subtitle", "var_select_box_mode",
        "search_var", "replace_var", "scope_var", "speaker_var",
    )

    def _teardown_app_resources(self) -> None:
        """Idempotent teardown of Tk resources, workers, child dialogs, and hooks (MAP-007/008/009)."""
        if getattr(self, "_teardown_done", False):
            return
        self._teardown_done = True
        self._destroyed = True

        if hasattr(self, "_close_splash_safely"):
            try:
                self._close_splash_safely()
            except Exception:
                pass

        # Restore sys.excepthook only if still pointing to our installed hook (MAP-008)
        prev = getattr(self, "_prev_excepthook", None)
        installed = getattr(self, "_installed_excepthook", None)
        if prev is not None and installed is not None and sys.excepthook is installed:
            sys.excepthook = prev

        # Signal worker cancellations
        self.search_cancel_flag = True
        if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
            try:
                self._search_cancel_event.set()
            except Exception:
                pass
        if hasattr(self, "_cancel_mtl_all_batch"):
            try:
                self._cancel_mtl_all_batch()
            except Exception:
                pass

        # Sweep all pending Tk after jobs first (BUG-32)
        try:
            for job_id in self.tk.call("after", "info"):
                try:
                    self.after_cancel(job_id)
                except Exception:
                    pass
        except Exception:
            pass

        for job_attr in (
            "_search_poll_job",
            "_mtl_poll_job",
            "_mtl_drawer_poll_id",
            "_xuat_index_poll_id",
            "_toast_after_id",
            "_status_after_id",
            "_speaker_focus_out_after_id",
            "_cont_resize_job",
            "_eyedropper_after_id",
        ):
            if hasattr(self, job_attr):
                job_id = getattr(self, job_attr)
                if job_id:
                    try:
                        self.after_cancel(job_id)
                    except Exception:
                        pass
                    setattr(self, job_attr, None)

        # Cancel & bounded-join XUAT index worker (queue-only, deadlock-free)
        if hasattr(self, "_xuat_index_cancel") and self._xuat_index_cancel is not None:
            try:
                self._xuat_index_cancel.set()
            except Exception:
                pass
            self._xuat_index_cancel = None
        if hasattr(self, "_xuat_index_thread") and self._xuat_index_thread is not None:
            try:
                if self._xuat_index_thread.is_alive():
                    self._xuat_index_thread.join(timeout=1.0)
            except Exception:
                pass
            self._xuat_index_thread = None

        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
            try:
                self._progress_mgr.shutdown()
            except Exception:
                pass

        if hasattr(self, "_close_speaker_autocomplete"):
            try:
                self._close_speaker_autocomplete()
            except Exception:
                pass

        if hasattr(self, "_toast_queue"):
            self._toast_queue.clear()
        if hasattr(self, "_toast_widget") and self._toast_widget:
            try:
                self._toast_widget.destroy()
            except Exception:
                pass
            self._toast_widget = None
        self._toast_active = False

        # Non-interactive child Toplevel sweep (MAP-009)
        import inspect
        _tk_or_img_types: Tuple[type, ...] = (
            (tk.Variable, tk.Image, tkfont.Font, ImageTk.PhotoImage)
            if ImageTk is not None
            else (tk.Variable, tk.Image, tkfont.Font)
        )
        try:
            for child in list(self.winfo_children()):
                if isinstance(child, tk.Toplevel):
                    try:
                        if hasattr(child, "_on_close"):
                            sig = inspect.signature(child._on_close)
                            if "interactive" in sig.parameters:
                                child._on_close(interactive=False)
                            else:
                                child._on_close()
                        elif hasattr(child, "close"):
                            child.close()
                        else:
                            safe_grab_release(child)
                            if child.winfo_exists():
                                child.destroy()
                        for c_attr, c_val in list(child.__dict__.items()):
                            if isinstance(c_val, _tk_or_img_types):
                                setattr(child, c_attr, None)
                    except tk.TclError:
                        pass
                    except Exception:
                        pass
        except Exception:
            pass

        for dlg_attr in (
            "_xuat_cleanup_dialog",
            "_xuat_cleanup_settings_dialog",
            "_import_xuat_dialog",
            "_about_dialog",
            "_translator_dialog",
            "_color_picker_win",
            "_support_me_dialog",
        ):
            if hasattr(self, dlg_attr):
                setattr(self, dlg_attr, None)

        # Detach Tk Variable, Tk Image, and PIL ImageTk.PhotoImage references on self before super().destroy() (MAP-007)
        for attr in self._TK_VAR_ATTRS:
            if hasattr(self, attr):
                setattr(self, attr, None)
        for container in ("var_log_categories", "_theme_hex_vars", "_mtl_drawer_engine_vars"):
            c = getattr(self, container, None)
            if isinstance(c, dict):
                c.clear()
        for attr, val in list(self.__dict__.items()):
            if isinstance(val, _tk_or_img_types):
                setattr(self, attr, None)

        self._cleanup_drag_and_drop()

    def _on_root_destroy(self, event: tk.Event) -> None:
        if event.widget is self:
            self._teardown_app_resources()

    def destroy(self) -> None:
        self._teardown_app_resources()

        # S8b-2: Dispose all open document environments and prune icon cache
        try:
            for entry in list(getattr(self, "open_documents", {}).values()):
                if isinstance(entry, dict) and entry.get("env"):
                    dispose_unity_env(entry["env"])
            if getattr(self, "current_unity_env", None):
                dispose_unity_env(self.current_unity_env)
                self.current_unity_env = None
            prune_icon_cache(self)
            prune_preview_cache(self)
            if hasattr(self, "_all_script_render_images"):
                self._all_script_render_images.clear()
            if hasattr(self, "_dialogue_preview_images"):
                self._dialogue_preview_images.clear()
            if hasattr(self, "_clear_card_registry"):
                self._clear_card_registry()
            if hasattr(self, "_as_card_pool"):
                self._as_card_pool.clear()
            self._as_box0_card = None
            if hasattr(self, "_qe_seg_widgets"):
                self._qe_seg_widgets.clear()
            self._qe_session = None
        except Exception:
            pass

        if hasattr(self, "font_manager") and self.font_manager:
            try:
                self.font_manager.dispose()
            except Exception:
                pass

        # Collect descendant widget refs before super().destroy() clears children dicts
        _dead_widgets: List[Any] = []
        _w_stack = list(getattr(self, "children", {}).values())
        while _w_stack:
            _w = _w_stack.pop()
            _dead_widgets.append(_w)
            _ch = getattr(_w, "children", None)
            if isinstance(_ch, dict) and _ch:
                _w_stack.extend(_ch.values())

        # Collect detached Tk variables/images/fonts on the live Tcl main thread before super().destroy()
        gc.collect()
        try:
            super().destroy()
        except tk.TclError:
            pass
        finally:
            # Break remaining widget/helper cycles so self.app = None frees _tkinter.tkapp synchronously on main thread
            self._progress_mgr = None
            if hasattr(self, "_all_menus") and isinstance(self._all_menus, list):
                self._all_menus.clear()
            for _w in _dead_widgets:
                _ch = getattr(_w, "children", None)
                if isinstance(_ch, dict):
                    _ch.clear()
                if hasattr(_w, "master"):
                    _w.master = None
                if hasattr(_w, "_tclCommands"):
                    _w._tclCommands = None
                if hasattr(_w, "tk"):
                    _w.tk = None
            _dead_widgets.clear()
            if hasattr(self, "children") and isinstance(self.children, dict):
                self.children.clear()
            for attr, val in list(self.__dict__.items()):
                if val is not self and (
                    isinstance(val, tk.Misc)
                    or type(val).__name__ in ("_ProgressTaskManager", "_ReplaceRowProxy")
                ):
                    setattr(self, attr, None)
            gc.collect()
            # Terminate background logger last inside safe try/except (BUG-32)
            if hasattr(self, "logger") and self.logger:
                try:
                    self.logger.close()
                except Exception:
                    pass

    # -------------------------------------------------------------------------
    # Persistent Preferences & Contrast-Safe Theme Helpers (#2 & #13)
    # -------------------------------------------------------------------------
    def _cleanup_config_tmp_file(self, tmp_path: Path) -> bool:
        """Remove an orphaned config .tmp file safely, clearing read-only bits on Windows (STAB-EXTRA-02)."""
        try:
            if not tmp_path.exists():
                return True
        except OSError as exc:
            if getattr(self, "logger", None):
                self.logger.warning("UI / Theme / Config", f"Could not stat config temp file '{tmp_path}': {exc}")
            return False
        try:
            tmp_path.unlink(missing_ok=True)
            return True
        except PermissionError as first_err:
            try:
                os.chmod(tmp_path, 0o666)
                tmp_path.unlink(missing_ok=True)
                return True
            except Exception as exc:
                if getattr(self, "logger", None):
                    self.logger.warning(
                        "UI / Theme / Config",
                        f"Failed removing orphan config temp file '{tmp_path}': {exc or first_err}",
                    )
                return False
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning("UI / Theme / Config", f"Failed removing orphan config temp file '{tmp_path}': {exc}")
            return False

    def _load_user_prefs(self) -> Dict[str, Any]:
        """Load saved font, theme & debug settings from misora_config.json."""
        orphan_tmp = CONFIG_PATH.with_suffix(".json.tmp")
        try:
            if orphan_tmp.exists():
                if self._cleanup_config_tmp_file(orphan_tmp) and getattr(self, "logger", None):
                    self.logger.info("UI / Theme / Config", f"Removed orphaned config temp file '{orphan_tmp}'")
        except OSError:
            pass
        merged_theme = dict(DEFAULT_PREFS["theme"])
        merged_debug: Dict[str, Any] = {
            "log_to_file": False,
            "level": "Info",
            "categories": {cat: True for cat in LOG_CATEGORIES},
        }
        prefs: Dict[str, Any] = {
            "dialogue_font_family": DEFAULT_PREFS["dialogue_font_family"],
            "dialogue_font_size": DEFAULT_PREFS["dialogue_font_size"],
            "raw_font_size": DEFAULT_PREFS["raw_font_size"],
            "ui_font_size": DEFAULT_PREFS["ui_font_size"],
            "theme": merged_theme,
            "debug": merged_debug,
        }
        if CONFIG_PATH.is_file():
            try:
                raw = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    if isinstance(raw.get("dialogue_font_family"), str) and raw["dialogue_font_family"].strip():
                        raw_fam = raw["dialogue_font_family"].strip()
                        if hasattr(self, "font_manager"):
                            migrated_fam, was_migrated = self.font_manager.migrate_legacy_font(raw_fam)
                            prefs["dialogue_font_family"] = migrated_fam
                            if was_migrated:
                                self._font_migration_notice = (
                                    f"Migrated legacy font '{raw_fam}' to '{migrated_fam}'."
                                )
                                self.logger.info("UI / Theme / Config", self._font_migration_notice)
                        else:
                            prefs["dialogue_font_family"] = raw_fam
                    for k, lo, hi in (
                        ("dialogue_font_size", 8, 28),
                        ("raw_font_size", 7, 22),
                        ("ui_font_size", 8, 16),
                    ):
                        val = raw.get(k)
                        if isinstance(val, int) and not isinstance(val, bool) and lo <= val <= hi:
                            prefs[k] = val
                    saved_theme = raw.get("theme")
                    if isinstance(saved_theme, dict):
                        for tk_key in merged_theme:
                            hv = saved_theme.get(tk_key)
                            if isinstance(hv, str) and HEX_COLOR_RE.match(hv.strip()):
                                merged_theme[tk_key] = hv.strip().lower()
                    saved_dbg = raw.get("debug")
                    if isinstance(saved_dbg, dict):
                        # Legacy console_visible key is tolerated and silently ignored (RM-01)
                        if isinstance(saved_dbg.get("log_to_file"), bool):
                            merged_debug["log_to_file"] = saved_dbg["log_to_file"]
                        if saved_dbg.get("level") in LOG_LEVELS:
                            merged_debug["level"] = saved_dbg["level"]
                        scats = saved_dbg.get("categories")
                        if isinstance(scats, dict):
                            for cat in LOG_CATEGORIES:
                                if cat == ALWAYS_ON_CATEGORY:
                                    merged_debug["categories"][cat] = True
                                elif isinstance(scats.get(cat), bool):
                                    merged_debug["categories"][cat] = scats[cat]
                self.logger.debug("UI / Theme / Config", f"Loaded config from {CONFIG_PATH}")
                # Load Step 3-4 path/dock config (additive; no version bump needed)
                def _load_path(key: str) -> Optional[Path]:
                    v = raw.get(key)
                    return Path(v) if isinstance(v, str) and v else None
                self.backup_folder = _load_path("backup_folder")
                self.project_folder = _load_path("project_folder") or _load_path("bepinex_project_folder")
                self.bepinex_project_folder = self.project_folder
                self.datamine_exe = _load_path("datamine_exe")
                self.external_editor_path = _load_path("external_editor_path")
                self.notepadpp_path = _load_path("notepadpp_path")
                self.last_opened_dir = _load_path("last_opened_dir")
                self.selected_search_folder = _load_path("selected_search_folder")
                if isinstance(raw.get("saved_opened_files"), list):
                    self._saved_opened_files = [Path(p) for p in raw["saved_opened_files"] if isinstance(p, str) and p and Path(p).exists()]
                else:
                    self._saved_opened_files = []
                self._saved_active_file = _load_path("saved_active_file")
                if isinstance(raw.get("recent_files"), list):
                    self.recent_files = [Path(p) for p in raw["recent_files"] if isinstance(p, str) and p and Path(p).exists()]
                else:
                    self.recent_files = []
                if isinstance(raw.get("left_dock_tab"), str):
                    self._left_dock_tab = raw["left_dock_tab"]
                if isinstance(raw.get("left_dock_width"), int):
                    self._left_dock_width = max(140, min(600, raw["left_dock_width"]))
                if isinstance(raw.get("datamine_confirm_skip"), bool):
                    self._datamine_confirm_skip = raw["datamine_confirm_skip"]
                if isinstance(raw.get("show_line_numbers"), bool):
                    self.show_line_numbers = raw["show_line_numbers"]
                if isinstance(raw.get("show_column_ruler"), bool):
                    self.show_column_ruler = raw["show_column_ruler"]
                if isinstance(raw.get("mtl"), dict):
                    self.mtl_config = MTLConfig.from_dict(raw["mtl"])
                if isinstance(raw.get("dnd_batch_threshold"), int):
                    self.dnd_batch_threshold = max(0, raw["dnd_batch_threshold"])
                if isinstance(raw.get("dnd_size_threshold_mb"), (int, float)):
                    self.dnd_size_threshold_mb = max(0.0, float(raw["dnd_size_threshold_mb"]))
                if isinstance(raw.get("dnd_filter_binary"), bool):
                    self.dnd_filter_binary = raw["dnd_filter_binary"]
                if isinstance(raw.get("window_geometry"), str) and raw["window_geometry"].strip():
                    self._saved_geometry = raw["window_geometry"].strip()
                if isinstance(raw.get("continuous_view"), bool):
                    self._saved_continuous_view = raw["continuous_view"]
                if isinstance(raw.get("sync_xuat"), bool):
                    self._saved_sync_xuat = raw["sync_xuat"]
                if isinstance(raw.get("show_ngui_ribbon"), bool):
                    self._saved_show_ngui_ribbon = raw["show_ngui_ribbon"]
                if isinstance(raw.get("mtl_drawer_enabled_engines"), dict):
                    defaults = {
                        "XUAT Cache": True,
                        "Google": True,
                        "DeepL": False,
                        "Local / Sugoi": False,
                        "LLM / OpenAI": False,
                    }
                    for eng_name in defaults:
                        val = raw["mtl_drawer_enabled_engines"].get(eng_name)
                        if isinstance(val, bool):
                            defaults[eng_name] = val
                    self._mtl_drawer_enabled_engines = defaults
                raw_xc = raw.get("xuat_cleanup")
                if isinstance(raw_xc, dict):
                    if isinstance(raw_xc.get("safety_backup_enabled"), bool):
                        self.xuat_safety_backup_enabled = raw_xc["safety_backup_enabled"]
                    arch_dir_str = raw_xc.get("archive_dir")
                    if isinstance(arch_dir_str, str) and arch_dir_str.strip():
                        self.xuat_archive_dir = Path(arch_dir_str.strip())
                    arch_ext_str = raw_xc.get("archive_ext")
                    if isinstance(arch_ext_str, str) and arch_ext_str.strip():
                        ext_clean = arch_ext_str.strip()
                        self.xuat_archive_ext = ext_clean if ext_clean.startswith(".") else "." + ext_clean
                    arch_strat = raw_xc.get("archive_strategy")
                    if isinstance(arch_strat, str) and arch_strat in VALID_ARCHIVE_STRATEGIES:
                        self.xuat_archive_strategy = arch_strat
            except Exception as exc:
                self.logger.warning("UI / Theme / Config", f"Failed to parse {CONFIG_PATH}: {exc}")
                try:
                    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                    bak_path = CONFIG_PATH.parent / f"misora_config.bak_{ts}.json"
                    shutil.copy2(CONFIG_PATH, bak_path)
                    self.logger.info("UI / Theme / Config", f"Preserved corrupt config as {bak_path}")
                except Exception as bak_err:
                    self.logger.error("UI / Theme / Config", f"Failed to preserve corrupt config: {bak_err}")
        return prefs

    def _save_user_prefs(self, silent: bool = False) -> bool:
        """Atomically persist current font, theme, path & MTL preferences to misora_config.json."""
        tmp_path: Optional[Path] = None
        try:
            dbg_snapshot = self.logger.get_config_snapshot()
            self.prefs["debug"] = dbg_snapshot

            payload = {
                "config_version": 4,
                "dialogue_font_family": str(self.prefs["dialogue_font_family"]),
                "dialogue_font_size": int(self.prefs["dialogue_font_size"]),
                "raw_font_size": int(self.prefs["raw_font_size"]),
                "ui_font_size": int(self.prefs["ui_font_size"]),
                "theme": dict(self.theme),
                "debug": dbg_snapshot,
                # Path & dock state
                "backup_folder": str(self.backup_folder) if self.backup_folder else "",
                "project_folder": str(self.project_folder) if getattr(self, "project_folder", None) else (str(self.bepinex_project_folder) if getattr(self, "bepinex_project_folder", None) else ""),
                "bepinex_project_folder": str(self.bepinex_project_folder) if getattr(self, "bepinex_project_folder", None) else (str(self.project_folder) if getattr(self, "project_folder", None) else ""),
                "datamine_exe": str(self.datamine_exe) if self.datamine_exe else "",
                "external_editor_path": str(self.external_editor_path) if self.external_editor_path else "",
                "notepadpp_path": str(self.notepadpp_path) if self.notepadpp_path else "",
                "last_opened_dir": str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) else "",
                "selected_search_folder": str(self.selected_search_folder) if getattr(self, "selected_search_folder", None) else "",
                "saved_opened_files": [str(p) for p in getattr(self, "open_documents", {}).keys() if p.exists()],
                "saved_active_file": str(self.current_file_path) if getattr(self, "current_file_path", None) and self.current_file_path.exists() else "",
                "recent_files": [str(p) for p in getattr(self, "recent_files", [])[:15] if isinstance(p, Path) and p.exists()],
                "left_dock_tab": self._left_dock_tab if hasattr(self, "_left_dock_tab") else "search",
                "left_dock_width": self._left_dock_width if hasattr(self, "_left_dock_width") else 340,
                "datamine_confirm_skip": self._datamine_confirm_skip if hasattr(self, "_datamine_confirm_skip") else False,
                # Line numbers & rulers
                "show_line_numbers": bool(self.var_show_line_numbers.get()) if hasattr(self, "var_show_line_numbers") else self.show_line_numbers,
                "show_column_ruler": bool(self.var_show_column_ruler.get()) if hasattr(self, "var_show_column_ruler") else self.show_column_ruler,
                # MTL translation configuration (Rule 17: DPAPI encrypted secrets on disk)
                "mtl": self.mtl_config.to_dict(secure=True) if hasattr(self, "mtl_config") else {},
                # Drag & Drop safety configuration
                "dnd_batch_threshold": getattr(self, "dnd_batch_threshold", 10),
                "dnd_size_threshold_mb": getattr(self, "dnd_size_threshold_mb", 25.0),
                "dnd_filter_binary": getattr(self, "dnd_filter_binary", True),
                # Window geometry & view toggles (Bug #2 / MAP-042)
                "window_geometry": _resolve_persistable_window_geometry(self),
                "continuous_view": bool(self.var_continuous_view.get()) if hasattr(self, "var_continuous_view") else False,
                "sync_xuat": bool(self.var_sync_xuat.get()) if hasattr(self, "var_sync_xuat") else True,
                "show_ngui_ribbon": bool(self.var_show_ngui_ribbon.get()) if hasattr(self, "var_show_ngui_ribbon") else getattr(self, "_saved_show_ngui_ribbon", False),
                "mtl_drawer_enabled_engines": dict(getattr(self, "_mtl_drawer_enabled_engines", {})),
                "xuat_cleanup": {
                    "safety_backup_enabled": bool(
                        self.var_xuat_safety_backup.get()
                        if hasattr(self, "var_xuat_safety_backup")
                        else getattr(self, "xuat_safety_backup_enabled", True)
                    ),
                    "archive_dir": str(self.xuat_archive_dir) if getattr(self, "xuat_archive_dir", None) else "",
                    "archive_ext": str(getattr(self, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
                    "archive_strategy": (
                        self.xuat_archive_strategy
                        if getattr(self, "xuat_archive_strategy", "combined") in VALID_ARCHIVE_STRATEGIES
                        else "combined"
                    ),
                },
            }
            # In-memory serialization before file write ensures DPAPISecurityError never truncates config (BUG-33)
            encoded_payload = json.dumps(payload, indent=2, ensure_ascii=False)
            CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
            tmp_path = CONFIG_PATH.with_suffix(".json.tmp")
            self._cleanup_config_tmp_file(tmp_path)
            tmp_path.write_text(encoded_payload, encoding="utf-8")
            os.replace(tmp_path, CONFIG_PATH)
            if not silent:
                self.logger.debug("UI / Theme / Config", f"Saved config to {CONFIG_PATH}")
            return True
        except DPAPISecurityError as sec_err:
            self.logger.error("UI / Theme / Config", f"DPAPI security failure: {sec_err}. Preferences save aborted to prevent secret leakage.")
            if not silent:
                try:
                    if hasattr(self, "winfo_exists") and self.winfo_exists():
                        self.show_toast("Security Error: Failed to encrypt credentials. Save aborted.", is_error=True)
                except (tk.TclError, Exception):
                    pass
            return False
        except Exception as e:
            self.logger.error("UI / Theme / Config", f"Failed to save config '{CONFIG_PATH}': {e}")
            if not silent:
                try:
                    if hasattr(self, "winfo_exists") and self.winfo_exists():
                        self.show_toast(f"Failed to save preferences: {e}", is_error=True)
                except (tk.TclError, Exception):
                    pass
            return False
        finally:
            if tmp_path is not None:
                self._cleanup_config_tmp_file(tmp_path)

    def _detect_active_preset_name(self) -> str:
        """Return matching preset name if current theme equals a preset, else 'Custom'."""
        for name, preset in THEME_PRESETS.items():
            if all(self.theme.get(k, "").lower() == v.lower() for k, v in preset.items()):
                return name
        return "Custom"

    @staticmethod
    def _is_dark_color(hex_color: str) -> bool:
        """Return True if a #RRGGBB color has low WCAG relative luminance."""
        return wcag_relative_luminance(hex_color) < 0.179

    def _is_light_theme(self) -> bool:
        """Return True if current active theme panel background is light."""
        return not self._is_dark_color(self.theme.get("bg_panel", "#ffffff"))

    @staticmethod
    def _shift_hex(hex_color: str, delta: int) -> str:
        """Lighten or darken a #RRGGBB color by `delta` per channel."""
        if not HEX_COLOR_RE.match(hex_color):
            return hex_color
        r = max(0, min(255, int(hex_color[1:3], 16) + delta))
        g = max(0, min(255, int(hex_color[3:5], 16) + delta))
        b = max(0, min(255, int(hex_color[5:7], 16) + delta))
        return f"#{r:02x}{g:02x}{b:02x}"

    def _tag_role(self, widget: tk.Widget, role: str) -> tk.Widget:
        """Attach a semantic theme role to a Tk widget for live re-theming."""
        setattr(widget, "_misora_role", role)
        return widget

    @property
    def dialogue_font_family(self) -> str:
        """Resolved active Tk font family backed by self.prefs."""
        return self._resolve_active_dialogue_font_parts()[0]

    @dialogue_font_family.setter
    def dialogue_font_family(self, value: str) -> None:
        val = str(value).strip() or PRESET_GLOBAL
        self.prefs["dialogue_font_family"] = val
        if hasattr(self, "var_font_family") and val in BUILTIN_FONT_PRESETS:
            self.var_font_family.set(val)

    @property
    def dialogue_font_size(self) -> int:
        """Active dialogue font size (pt) backed by self.prefs."""
        return int(self.prefs.get("dialogue_font_size", 11))

    @dialogue_font_size.setter
    def dialogue_font_size(self, value: int) -> None:
        sz = max(8, min(28, int(value)))
        self.prefs["dialogue_font_size"] = sz
        if hasattr(self, "var_dlg_font_sz"):
            self.var_dlg_font_sz.set(sz)

    def _get_available_font_families(self) -> Tuple[str, ...]:
        try:
            return tuple(tkfont.families(root=self))
        except Exception:
            return ()

    def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:
        sel = self.prefs.get("dialogue_font_family", PRESET_GLOBAL)
        if hasattr(self, "font_manager"):
            return self.font_manager.resolve_font_parts(sel, available_families=self._get_available_font_families())
        return (str(sel or "Segoe UI"), None)

    def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:
        fam, weight = self._resolve_active_dialogue_font_parts()
        sz = int(size if size is not None else self.dialogue_font_size)
        style_list: List[str] = []
        if weight and weight not in styles:
            style_list.append(weight)
        for st in styles:
            if st and st not in style_list:
                style_list.append(st)
        if style_list:
            return (fam, sz, *style_list)
        return (fam, sz)

