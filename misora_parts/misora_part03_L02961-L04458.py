# misora.py PART 03/19 | ORIG L2961-L4458/26399 | SHA:30d1c07530fa
# SYMS: L2961:MisoraApp.destroy, L3046:MisoraApp._cleanup_config_tmp_file, L3075:MisoraApp._load_user_prefs, L3228:MisoraApp._save_user_prefs, L3320:MisoraApp._detect_active_preset_name, L3327:MisoraApp._is_dark_color, L3332:MisoraApp._is_light_theme, L3336:MisoraApp._shift_hex, L3346:MisoraApp._tag_role, L3351:MisoraApp.dialogue_font_family, L3356:MisoraApp.dialogue_font_family, L3363:MisoraApp.dialogue_font_size, L3368:MisoraApp.dialogue_font_size, L3375:MisoraApp._get_available_font_families, L3381:MisoraApp._resolve_active_dialogue_font_parts, L3387:MisoraApp._get_dialogue_font_tuple, L3400:MisoraApp._apply_theme_and_fonts_live, L3765:MisoraApp.set_status, L3796:MisoraApp._reset_status, L3809:MisoraApp.show_toast, L3848:MisoraApp._display_toast, L3905:MisoraApp._dismiss_toast, L3928:MisoraApp._sweep_cstyle_tags, L3936:MisoraApp._configure_editor_rich_tags, L3988:MisoraApp._init_drag_and_drop, L4100:MisoraApp._cleanup_drag_and_drop, L4123:MisoraApp.on_force_open_file, L4133:MisoraApp._check_batch_safety, L4174:MisoraApp._on_dnd_settings_dialog, L4264:MisoraApp._handle_dropped_paths, L4354:MisoraApp._process_opened_folder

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

    def _apply_theme_and_fonts_live(self, save: bool = True) -> None:
        """Re-apply current theme colors (with WCAG contrast) and font sizes across all active widgets."""
        THEME.update(self.theme)
        self._apply_styles()

        t = self.theme
        d_fam = self.dialogue_font_family
        d_sz = self.dialogue_font_size
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        accent_fg = best_contrast_fg(t["misora_pink"])
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.configure(bg=t["bg_dark"])

        for menu_obj in getattr(self, "_all_menus", []):
            try:
                menu_obj.configure(
                    bg=t["bg_panel"],
                    fg=panel_fg,
                    activebackground=t["misora_pink"],
                    activeforeground=accent_fg,
                )
            except Exception:
                pass

        def walk(w: tk.Widget) -> None:
            role = getattr(w, "_misora_role", None)
            try:
                if role == "dark":
                    w.configure(bg=t["bg_dark"])
                elif role == "panel":
                    w.configure(bg=t["bg_panel"])
                elif role == "ribbon":
                    w.configure(bg=t["bg_editor"], highlightbackground=t["border"])
                elif role == "panel_box":
                    w.configure(bg=t["bg_panel"], highlightbackground=t["border"])
                elif role == "editor_box":
                    w.configure(bg=t["bg_editor"])
                elif role == "sash":
                    w.configure(bg=t["border"])
                elif role == "label_panel":
                    w.configure(bg=t["bg_panel"], fg=panel_fg, font=("Segoe UI", u_sz))
                elif role == "label_muted":
                    w.configure(bg=t["bg_panel"], fg=t["fg_muted"], font=("Segoe UI", max(8, u_sz - 1)))
                elif role == "label_ribbon":
                    w.configure(bg=t["bg_editor"], fg=t["fg_muted"], font=("Segoe UI", max(8, u_sz - 1), "bold"))
                elif role == "label_accent":
                    w.configure(bg=t["bg_panel"], fg=t["misora_pink"], font=("Segoe UI", u_sz, "bold"))
                elif role == "label_voice":
                    w.configure(bg=t["bg_panel"], fg=t["accent_blue"], font=("Segoe UI", max(8, u_sz - 1)))
                elif role == "label_sep":
                    w.configure(bg=t["bg_panel"], fg=t["border"])
                elif role == "label_ribbon_sep":
                    w.configure(bg=t["bg_editor"], fg=t["border"])
                elif role == "ribbon_primary_btn":
                    w.configure(
                        bg=t["misora_pink"],
                        fg=accent_fg,
                        activebackground=t["misora_pink_hover"],
                        activeforeground=accent_fg,
                    )
                elif role == "ribbon_btn":
                    dark_p = self._is_dark_color(t["bg_panel"])
                    r_btn_bg = self._shift_hex(t["bg_panel"], 10 if dark_p else -8)
                    r_btn_h = self._shift_hex(t["bg_panel"], 22 if dark_p else -16)
                    r_btn_fg = best_contrast_fg(r_btn_bg, t["fg_text"], "#ffffff")
                    w.configure(
                        bg=r_btn_bg,
                        fg=r_btn_fg,
                        activebackground=r_btn_h,
                        activeforeground=r_btn_fg,
                    )
                elif role in ("ribbon_undo_btn", "ribbon_redo_btn"):
                    dark_p = self._is_dark_color(t["bg_panel"])
                    r_btn_bg = self._shift_hex(t["bg_panel"], 10 if dark_p else -8)
                    r_btn_h = self._shift_hex(t["bg_panel"], 22 if dark_p else -16)
                    grn = t.get("accent_green", "#2e7d32")
                    w.configure(
                        bg=r_btn_bg,
                        fg=grn,
                        activebackground=r_btn_h,
                        activeforeground=grn,
                    )
                elif role == "check_panel":
                    panel_dis_fg = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], panel_fg)
                    panel_chk_fg = _ensure_wcag_fg(panel_fg, t["bg_dark"], t["fg_text"], "#ffffff")
                    w.configure(
                        bg=t["bg_panel"],
                        fg=panel_chk_fg,
                        selectcolor=t["bg_dark"],
                        activebackground=t["bg_panel"],
                        activeforeground=panel_chk_fg,
                        disabledforeground=panel_dis_fg,
                        font=("Segoe UI", u_sz),
                    )
                elif role == "check_accent":
                    panel_dis_fg = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], panel_fg)
                    panel_chk_fg = _ensure_wcag_fg(panel_fg, t["bg_dark"], t["fg_text"], "#ffffff")
                    accent_chk_fg = _ensure_wcag_fg(t["misora_pink"], t["bg_panel"], t["fg_text"], "#ffffff")
                    w.configure(
                        bg=t["bg_panel"],
                        fg=panel_chk_fg,
                        selectcolor=t["bg_dark"],
                        activebackground=t["bg_panel"],
                        activeforeground=accent_chk_fg,
                        disabledforeground=panel_dis_fg,
                        font=("Segoe UI", max(8, u_sz - 1), "bold"),
                    )
                elif role == "check_ribbon":
                    editor_dis_fg = _wcag_muted_fg(t["fg_muted"], t["bg_editor"], editor_fg)
                    editor_chk_fg = _ensure_wcag_fg(editor_fg, t["bg_panel"], t["fg_text"], "#ffffff")
                    ribbon_act_fg = _ensure_wcag_fg(t["misora_pink"], t["bg_editor"], t["fg_text"], "#ffffff")
                    w.configure(
                        bg=t["bg_editor"],
                        fg=editor_chk_fg,
                        selectcolor=t["bg_panel"],
                        activebackground=t["bg_editor"],
                        activeforeground=ribbon_act_fg,
                        disabledforeground=editor_dis_fg,
                        font=("Segoe UI", max(8, u_sz - 1), "bold"),
                    )
                elif role == "entry_editor":
                    w.configure(
                        bg=t["bg_editor"],
                        fg=editor_fg,
                        insertbackground=t["misora_pink"],
                        highlightbackground=t["border"],
                        highlightcolor=t["misora_pink"],
                    )
                elif role == "entry_speaker":
                    w.configure(
                        bg=t["bg_editor"],
                        fg=editor_fg,
                        insertbackground=t["misora_pink"],
                        selectbackground=t["highlight_bg"],
                        selectforeground=hl_fg,
                        font=(d_fam, max(9, d_sz - 1), "bold"),
                    )
            except Exception:
                pass

            for child in w.winfo_children():
                walk(child)

        walk(self)
        # Also re-theme any currently-open child Toplevel windows
        for child_win in self.winfo_children():
            if isinstance(child_win, tk.Toplevel) and child_win.winfo_exists():
                try:
                    child_win.configure(bg=t["bg_panel"])
                except Exception:
                    pass
                walk(child_win)

        self.txt_results.configure(
            bg=t["bg_editor"],
            fg=editor_fg,
            font=("Segoe UI", u_sz),
        )
        self.txt_results.tag_configure("file_header", font=("Segoe UI", u_sz, "bold"), foreground=t["misora_pink"])
        self.txt_results.tag_configure("box_badge", font=("Consolas", max(8, u_sz - 1), "bold"), foreground=t["accent_blue"])
        self.txt_results.tag_configure("speaker_tag", font=("Segoe UI", u_sz, "bold"), foreground=editor_fg)
        self.txt_results.tag_configure("selected_row", background=t["highlight_bg"], foreground=hl_fg)
        self.txt_results.tag_configure(
            "match_hl",
            background=t["misora_pink"],
            foreground=accent_fg,
            font=("Segoe UI", u_sz, "bold"),
        )

        if hasattr(self, "txt_opened_files"):
            self.txt_opened_files.configure(
                bg=t["bg_editor"],
                fg=editor_fg,
                font=("Segoe UI", u_sz),
            )
            self.txt_opened_files.tag_configure("file_active", font=("Segoe UI", u_sz, "bold"), foreground=t["misora_pink"], background=t["highlight_bg"])
            self.txt_opened_files.tag_configure("file_dirty", font=("Segoe UI", u_sz, "bold"), foreground=t["accent_yellow"])
            self.txt_opened_files.tag_configure("file_normal", font=("Segoe UI", u_sz), foreground=editor_fg)
            self.txt_opened_files.tag_configure("file_dim", font=("Segoe UI", max(8, u_sz - 1)), foreground=t["fg_muted"])

        gutter_bg = "#e8e8e8" if self._is_light_theme() else "#2d2d30"
        gutter_fg = "#707070" if self._is_light_theme() else "#858585"
        if hasattr(self, "gutter_clean"):
            self.gutter_clean.configure(
                bg=gutter_bg,
                fg=gutter_fg,
                font=d_font_tuple,
                pady=8,
                spacing1=3,
                spacing3=3,
            )
            self._apply_gutter_overflow_tag(self.gutter_clean)
        if hasattr(self, "gutter_cont"):
            self.gutter_cont.configure(bg=gutter_bg, fg=gutter_fg)
        if hasattr(self, "ruler_clean"):
            self.ruler_clean.configure(bg=gutter_bg)
        if hasattr(self, "ruler_cont"):
            self.ruler_cont.configure(bg=gutter_bg)

        self.txt_dialogue.configure(
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=hl_fg,
            highlightthickness=0,
            bd=1,
            relief="solid",
        )
        self._configure_editor_rich_tags(self.txt_dialogue, d_fam, d_sz)
        self._apply_overflow_highlights(self.txt_dialogue)
        self._redraw_pixel_rulers()
        self._update_char_overflow_indicator()

        self.txt_continuous.configure(
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=hl_fg,
            highlightthickness=0,
            bd=1,
            relief="solid",
        )
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
            self.cont_canvas.configure(bg=t["bg_panel"])
        if hasattr(self, "txt_all_script"):
            self.txt_all_script.configure(
                font=d_font_tuple,
                bg=t["bg_panel"],
                fg=editor_fg,
                selectbackground=t["highlight_bg"],
                selectforeground=hl_fg,
            )
            self._configure_editor_rich_tags(self.txt_all_script, d_fam, d_sz)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get() and self.current_doc:
            self._render_continuous_view()
        if hasattr(self, "_update_bottom_tab_styles"):
            self._update_bottom_tab_styles()
        if hasattr(self, "qe_body_wrap") and self.qe_body_wrap.winfo_exists():
            self.qe_body_wrap.configure(bg=t["bg_panel"])
        if hasattr(self, "lbl_qe_segs_badge") and self.lbl_qe_segs_badge.winfo_exists():
            self.lbl_qe_segs_badge.configure(
                font=("Segoe UI", max(8, u_sz - 1), "bold"),
                fg=t["fg_muted"],
                bg=t["bg_panel"],
            )
        if hasattr(self, "lbl_qe_placeholder") and self.lbl_qe_placeholder.winfo_exists():
            self.lbl_qe_placeholder.configure(
                font=("Segoe UI", u_sz),
                fg=t["fg_muted"],
                bg=t["bg_panel"],
            )
        if hasattr(self, "txt_quick_edit") and self.txt_quick_edit.winfo_exists():
            self.txt_quick_edit.configure(
                font=d_font_tuple,
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
                selectbackground=t["highlight_bg"],
                selectforeground=hl_fg,
            )
        if hasattr(self, "_qe_seg_widgets"):
            for qw in self._qe_seg_widgets:
                try:
                    if qw is not getattr(self, "txt_quick_edit", None) and qw.winfo_exists():
                        qw.configure(
                            font=d_font_tuple,
                            bg=t["bg_editor"],
                            fg=editor_fg,
                            insertbackground=t["misora_pink"],
                            selectbackground=t["highlight_bg"],
                            selectforeground=hl_fg,
                        )
                except Exception:
                    pass
        if hasattr(self, "txt_box0_summary"):
            self.txt_box0_summary.configure(
                font=d_font_tuple,
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
                selectbackground=t["highlight_bg"],
                selectforeground=hl_fg,
                highlightthickness=0,
                bd=1,
                relief="solid",
            )
            self._configure_editor_rich_tags(self.txt_box0_summary, d_fam, d_sz)
        if hasattr(self, "entry_box0_title"):
            self.entry_box0_title.configure(
                font=d_font_tuple,
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
            )
        if hasattr(self, "entry_box0_subtitle"):
            self.entry_box0_subtitle.configure(
                font=d_font_tuple,
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
            )

        if hasattr(self, "txt_raw"):
            self.txt_raw.configure(
                highlightthickness=0,
                bd=1,
                relief="solid",
            )
        self.txt_continuous.tag_configure("cont_divider", foreground=t["misora_pink"], font=("Consolas", max(8, d_sz - 1), "bold"), spacing1=4, spacing3=2)
        self.txt_continuous.tag_configure("cont_badge", foreground=t["misora_pink"], font=("Consolas", max(8, d_sz - 2), "bold"))
        self.txt_continuous.tag_configure("cont_speaker", foreground=editor_fg, font=(d_fam, max(9, d_sz - 1), "bold"))
        self.txt_continuous.tag_configure("cont_narrator", foreground=t["fg_muted"], font=(d_fam, max(8, d_sz - 2), "italic"))
        self.txt_continuous.tag_configure("cont_voice", foreground=t["accent_blue"], font=("Segoe UI", max(8, d_sz - 3)))
        self.txt_continuous.tag_configure("cont_active_header", background=t["highlight_bg"])
        self.txt_continuous.tag_configure("cont_body", foreground=editor_fg, font=(d_fam, d_sz))
        self._configure_editor_rich_tags(self.txt_continuous, d_fam, d_sz)

        raw_bg = self._shift_hex(t["bg_editor"], -6)
        self.txt_raw.configure(
            font=("Consolas", r_sz),
            bg=raw_bg,
            fg=t["fg_muted"],
            insertbackground=t["misora_pink"],
        )

        if hasattr(self, "txt_console"):
            self._apply_console_theme()

        if hasattr(self, "txt_glossary"):
            self.txt_glossary.configure(bg=t["bg_editor"], fg=editor_fg, font=("Segoe UI", u_sz))
            self.txt_glossary.tag_configure("gl_tag", font=("Consolas", u_sz, "bold"), foreground=t["misora_pink"])
            self.txt_glossary.tag_configure("gl_title", font=("Segoe UI", u_sz, "bold"), foreground=editor_fg)
            self.txt_glossary.tag_configure("gl_syntax", font=("Consolas", max(8, u_sz - 1)), foreground=t["accent_blue"])
            self.txt_glossary.tag_configure("gl_desc", font=("Segoe UI", max(8, u_sz - 1)), foreground=t["fg_muted"])
            self.txt_glossary.tag_configure("gl_selected", background=t["highlight_bg"], foreground=hl_fg)
            self._render_glossary_list()

        if hasattr(self, "_apply_mtl_all_script_theme_tags"):
            self._apply_mtl_all_script_theme_tags()

        for key, btn in self._theme_swatch_buttons.items():
            if key in t:
                btn.configure(bg=t[key], activebackground=t[key])
            if key in self._theme_hex_vars and self._theme_hex_vars[key].get().lower() != t[key].lower():
                self._theme_hex_vars[key].set(t[key])

        if self.var_preview_compiled.get():
            self._update_views()
        else:
            self._highlight_ngui_tags()
            self._auto_resize_dialogue_box()

        if save:
            self._save_user_prefs()

    def set_status(
        self,
        message: str,
        is_error: bool = False,
        timeout_ms: Optional[int] = None,
    ) -> None:
        """Update the main status bar label text with contrast/error styling and optional timeout."""
        try:
            if hasattr(self, "_status_after_id") and self._status_after_id:
                try:
                    self.after_cancel(self._status_after_id)
                except Exception:
                    pass
                self._status_after_id = None

            if not hasattr(self, "lbl_status") or not self.lbl_status or not self.lbl_status.winfo_exists():
                return

            t = self.theme
            if is_error:
                error_fg = "#d94862" if t.get("fg_muted") != "#d94862" else "#ff7da7"
                self.lbl_status.config(text=message, fg=error_fg)
            else:
                normal_fg = t.get("fg_muted", "#9c8ec0")
                self.lbl_status.config(text=message, fg=normal_fg)

            if timeout_ms is not None and timeout_ms > 0:
                self._status_after_id = self.after(timeout_ms, self._reset_status)
        except Exception:
            pass

    def _reset_status(self) -> None:
        """Restore the status bar to default text and normal theme styling."""
        try:
            self._status_after_id = None
            if hasattr(self, "lbl_status") and self.lbl_status and self.lbl_status.winfo_exists():
                t = self.theme
                self.lbl_status.config(
                    text=self._default_status_text,
                    fg=t.get("fg_muted", "#9c8ec0"),
                )
        except Exception:
            pass

    def show_toast(
        self,
        message: str,
        duration_ms: int = 2200,
        is_accent: bool = True,
        is_error: bool = False,
        status_bar: bool = True,
    ) -> None:
        """Display a non-intrusive floating toast notification above the action bar."""
        try:
            if status_bar:
                self.set_status(message, is_error=is_error)

            # Check if active toast has identical message (coalesce duplicate)
            if self._toast_active and hasattr(self, "_toast_widget") and self._toast_widget and self._toast_widget.winfo_exists():
                try:
                    current_text = self._toast_widget.cget("text")
                except Exception:
                    current_text = None
                if current_text == message:
                    if self._toast_after_id:
                        try:
                            self.after_cancel(self._toast_after_id)
                        except Exception:
                            pass
                    self._toast_after_id = self.after(duration_ms, self._dismiss_toast)
                    return

            if self._toast_active:
                if hasattr(self, "_toast_queue"):
                    if self._toast_queue and self._toast_queue[-1][0] == message:
                        return
                    self._toast_queue.append((message, duration_ms, is_accent, is_error))
                return

            self._display_toast(message, duration_ms, is_accent, is_error)
        except Exception:
            pass

    def _display_toast(
        self,
        message: str,
        duration_ms: int,
        is_accent: bool,
        is_error: bool,
    ) -> None:
        """Render and place the toast widget with appropriate theme styling and auto-dismiss timer."""
        try:
            self._toast_active = True
            if not hasattr(self, "_toast_widget") or not self._toast_widget or not self._toast_widget.winfo_exists():
                self._toast_widget = tk.Label(
                    self,
                    text="",
                    font=("Segoe UI", 10, "bold"),
                    bd=1,
                    relief="solid",
                    padx=14,
                    pady=6,
                    cursor="hand2",
                )
                self._toast_widget.bind("<Button-1>", lambda _e=None: self._dismiss_toast())

            t = self.theme
            if is_error:
                bg_col = "#d94862"
                fg_col = best_contrast_fg(bg_col, "#14141a", "#ffffff")
            elif is_accent:
                bg_col = t.get("misora_pink", "#a66cff")
                fg_col = best_contrast_fg(bg_col)
            else:
                bg_col = t.get("bg_editor", "#282c34")
                fg_col = best_contrast_fg(bg_col)

            border_col = t.get("border", "#4b5263")
            self._toast_widget.configure(
                text=message,
                bg=bg_col,
                fg=fg_col,
                highlightthickness=1,
                highlightbackground=border_col,
            )
            # Geometry: place anchored south-east above action bar without occluding buttons
            self._toast_widget.place(relx=1.0, rely=1.0, x=-16, y=-52, anchor="se")
            self._toast_widget.lift()

            if hasattr(self, "_toast_after_id") and self._toast_after_id:
                try:
                    self.after_cancel(self._toast_after_id)
                except Exception:
                    pass
                self._toast_after_id = None

            self._toast_after_id = self.after(duration_ms, self._dismiss_toast)
        except Exception:
            self._toast_active = False

    def _dismiss_toast(self) -> None:
        """Dismiss active toast and display next queued notification if any."""
        try:
            if hasattr(self, "_toast_after_id") and self._toast_after_id:
                try:
                    self.after_cancel(self._toast_after_id)
                except Exception:
                    pass
                self._toast_after_id = None

            if hasattr(self, "_toast_widget") and self._toast_widget and self._toast_widget.winfo_exists():
                self._toast_widget.place_forget()

            if hasattr(self, "_toast_queue") and self._toast_queue:
                msg, dur, acc, err = self._toast_queue.popleft()
                if len(self._toast_queue) > 2 and dur > 1200:
                    dur = 1200
                self._display_toast(msg, dur, acc, err)
            else:
                self._toast_active = False
        except Exception:
            self._toast_active = False

    def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:
        """Delete all cached compiled NGUI style tags (`cstyle_*`) from `widget` (GEM-E03)."""
        if not widget or not widget.winfo_exists():
            return
        for tag_name in list(widget.tag_names()):
            if tag_name.startswith("cstyle_"):
                widget.tag_delete(tag_name)

    def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:
        """Configure syntax highlight & compiled NGUI preview tags on a dialogue text widget."""
        t = self.theme
        hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")
        widget.tag_configure(
            "secret_whitespace",
            background="",
        )
        widget.tag_configure(
            "ngui_tag",
            foreground=t["accent_yellow"],
            font=("Consolas", max(8, d_sz - 1)),
        )
        widget.tag_configure(
            "compiled_ruby",
            foreground=hl_fg,
            background=t["highlight_bg"],
            font=(d_fam, max(7, d_sz - 3), "bold"),
            offset=5,
        )
        widget.tag_configure(
            "compiled_player",
            foreground=best_contrast_fg(t["highlight_bg"], t["accent_blue"], "#ffffff"),
            background=t["highlight_bg"],
            font=(d_fam, d_sz, "bold"),
        )
        ov_bg = "#4a1c24" if not self._is_light_theme() else "#ffd6dc"
        ov_fg = best_contrast_fg(
            ov_bg,
            "#ff8fa3" if not self._is_light_theme() else "#9b111e",
            "#ffffff" if not self._is_light_theme() else "#1a1a1a",
        )
        widget.tag_configure(
            "line_overflow",
            background=ov_bg,
            foreground=ov_fg,
            underline=True,
        )
        widget.tag_configure(
            "search_hit",
            background=t["highlight_bg"],
            foreground=hl_fg,
            underline=True,
        )
        self._sweep_cstyle_tags(widget)
        widget.tag_raise("line_overflow")
        widget.tag_raise("ngui_tag")
        widget.tag_raise("search_hit")

    # -------------------------------------------------------------------------
    # Native Windows Drag & Drop — Crash-Safe Single-HWND Subclassing (#1)
    # -------------------------------------------------------------------------
    def _init_drag_and_drop(self) -> None:
        """Register native Win32 WM_DROPFILES handler safely on the top-level outer HWND."""
        if sys.platform != "win32":
            return

        try:
            self.update_idletasks()
            user32 = ctypes.windll.user32
            shell32 = ctypes.windll.shell32

            is_64bit = ctypes.sizeof(ctypes.c_void_p) == 8
            GWLP_WNDPROC = -4
            WM_DROPFILES = 0x0233
            WM_COPYDATA = 0x004A
            WM_COPYGLOBALDATA = 0x0049
            MSGFLT_ALLOW = 1

            LRESULT = ctypes.c_ssize_t
            LONG_PTR = ctypes.c_ssize_t

            user32.GetParent.argtypes = [wintypes.HWND]
            user32.GetParent.restype = wintypes.HWND

            shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
            shell32.DragAcceptFiles.restype = None

            shell32.DragQueryFileW.argtypes = [
                wintypes.HANDLE, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT
            ]
            shell32.DragQueryFileW.restype = wintypes.UINT

            shell32.DragFinish.argtypes = [wintypes.HANDLE]
            shell32.DragFinish.restype = None

            user32.CallWindowProcW.argtypes = [
                LONG_PTR, wintypes.HWND, wintypes.UINT,
                wintypes.WPARAM, wintypes.LPARAM
            ]
            user32.CallWindowProcW.restype = LRESULT

            get_wnd_proc = user32.GetWindowLongPtrW if is_64bit else user32.GetWindowLongW
            get_wnd_proc.argtypes = [wintypes.HWND, ctypes.c_int]
            get_wnd_proc.restype = LONG_PTR

            set_wnd_proc = user32.SetWindowLongPtrW if is_64bit else user32.SetWindowLongW
            set_wnd_proc.argtypes = [wintypes.HWND, ctypes.c_int, LONG_PTR]
            set_wnd_proc.restype = LONG_PTR

            inner_hwnd = int(self.winfo_id())
            parent_hwnd = int(user32.GetParent(inner_hwnd) or 0)
            target_hwnd = parent_hwnd if parent_hwnd else inner_hwnd
            self._drop_hwnd = target_hwnd

            try:
                user32.ChangeWindowMessageFilterEx.argtypes = [
                    wintypes.HWND, wintypes.UINT, wintypes.DWORD, ctypes.c_void_p
                ]
                user32.ChangeWindowMessageFilterEx.restype = wintypes.BOOL
                for hwnd in {h for h in (target_hwnd, inner_hwnd) if h}:
                    for msg_id in (WM_DROPFILES, WM_COPYDATA, WM_COPYGLOBALDATA):
                        user32.ChangeWindowMessageFilterEx(hwnd, msg_id, MSGFLT_ALLOW, None)
            except Exception as filter_exc:
                self.logger.debug("Drag & Drop", f"ChangeWindowMessageFilterEx skipped: {filter_exc}")

            WNDPROC = ctypes.WINFUNCTYPE(
                LRESULT, wintypes.HWND, wintypes.UINT,
                wintypes.WPARAM, wintypes.LPARAM
            )

            self._wndprocs = {}

            def _make_wndproc(orig_proc_addr: int):
                def _wndproc(hwnd, msg, wparam, lparam):
                    try:
                        if msg == WM_DROPFILES:
                            hdrop = wintypes.HANDLE(wparam)
                            dropped: List[Path] = []
                            try:
                                count = shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0)
                                for idx in range(count):
                                    length = shell32.DragQueryFileW(hdrop, idx, None, 0)
                                    if length > 0:
                                        buf = ctypes.create_unicode_buffer(length + 1)
                                        shell32.DragQueryFileW(hdrop, idx, buf, length + 1)
                                        if buf.value:
                                            dropped.append(Path(buf.value))
                            finally:
                                shell32.DragFinish(hdrop)

                            if dropped and not self._dnd_in_progress:
                                self._dnd_in_progress = True
                                self.after(50, self._handle_dropped_paths, dropped)
                            return 0
                    except Exception as cb_exc:
                        self.logger.exception("Drag & Drop WNDPROC error:", cb_exc)
                        return 0

                    return user32.CallWindowProcW(orig_proc_addr, hwnd, msg, wparam, lparam)

                return WNDPROC(_wndproc)

            shell32.DragAcceptFiles(target_hwnd, True)
            orig_addr = int(get_wnd_proc(target_hwnd, GWLP_WNDPROC) or 0)
            if orig_addr:
                cb = _make_wndproc(orig_addr)
                cb_addr = ctypes.cast(cb, ctypes.c_void_p).value
                set_wnd_proc(target_hwnd, GWLP_WNDPROC, cb_addr)
                self._wndprocs[target_hwnd] = (cb, orig_addr)
                self.logger.debug("Drag & Drop", f"Subclassed top-level HWND={hex(target_hwnd)}")
        except Exception as e:
            self.logger.warning("Drag & Drop", f"Drag-and-drop hook warning: {e}")

    def _cleanup_drag_and_drop(self) -> None:
        """Restore original WNDPROC on registered HWNDs prior to window destruction."""
        if sys.platform != "win32" or not self._wndprocs:
            return
        try:
            user32 = ctypes.windll.user32
            is_64bit = ctypes.sizeof(ctypes.c_void_p) == 8
            GWLP_WNDPROC = -4
            LONG_PTR = ctypes.c_ssize_t
            set_wnd_proc = user32.SetWindowLongPtrW if is_64bit else user32.SetWindowLongW
            set_wnd_proc.argtypes = [wintypes.HWND, ctypes.c_int, LONG_PTR]
            set_wnd_proc.restype = LONG_PTR

            for hwnd, (_cb, orig_addr) in list(self._wndprocs.items()):
                try:
                    if user32.IsWindow(hwnd) and orig_addr:
                        set_wnd_proc(hwnd, GWLP_WNDPROC, orig_addr)
                except Exception:
                    pass
            self._wndprocs.clear()
        except Exception:
            pass

    def on_force_open_file(self) -> None:
        """Prompt user to open ANY file (bypassing format/extension guards) as raw/plain text."""
        p = filedialog.askopenfilename(
            title="Force Open Any File (Raw / Plain Text)",
            filetypes=[("All Files (*.*)", "*.*")],
            initialdir=str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) else None,
        )
        if p:
            self.open_file(Path(p))

    def _check_batch_safety(self, files: List[Path]) -> bool:
        """Prompt confirmation if dropping many files or very large files."""
        batch_thresh = getattr(self, "dnd_batch_threshold", 10)
        size_thresh_mb = getattr(self, "dnd_size_threshold_mb", 25.0)

        # 1. Batch count check
        if batch_thresh > 0 and len(files) > batch_thresh:
            ok = messagebox.askyesno(
                "Confirm Large Batch",
                f"You are about to open {len(files)} files at once.\n\n"
                f"Opening many files may take a few moments. Proceed?",
                default=messagebox.YES,
            )
            if not ok:
                return False

        # 2. File size check
        if size_thresh_mb > 0:
            large_files: List[Tuple[Path, float]] = []
            for f in files:
                try:
                    sz_mb = f.stat().st_size / (1024 * 1024)
                    if sz_mb >= size_thresh_mb:
                        large_files.append((f, sz_mb))
                except Exception:
                    pass
            if large_files:
                sample_list = "\n".join(f"• {f.name} ({sz:.1f} MB)" for f, sz in large_files[:5])
                if len(large_files) > 5:
                    sample_list += f"\n• ... and {len(large_files) - 5} more"
                ok = messagebox.askyesno(
                    "Confirm Large File(s)",
                    f"The following file(s) exceed {size_thresh_mb:g} MB:\n\n"
                    f"{sample_list}\n\n"
                    f"Opening very large files may consume extra memory. Proceed?",
                    default=messagebox.YES,
                )
                if not ok:
                    return False
        return True

    def _on_dnd_settings_dialog(self) -> None:
        """Dialog to configure Drag & Drop safety thresholds and filters."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Drag & Drop Safety Settings")
        dlg.geometry("480x280")
        dlg.minsize(440, 240)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        content = tk.Frame(dlg, bg=t["bg_panel"], padx=18, pady=16)
        content.pack(fill="both", expand=True)

        tk.Label(
            content,
            text="Drag & Drop Safety Settings",
            font=("Segoe UI", 11, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="w", pady=(0, 10))

        var_filter = tk.BooleanVar(master=dlg, value=getattr(self, "dnd_filter_binary", True))
        cb = tk.Checkbutton(
            content,
            text="Filter out binary files (.exe, .dll, images, media, archives) on drop",
            variable=var_filter,
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
        )
        cb.pack(anchor="w", pady=(0, 10))

        # Row 1: Batch threshold
        r1 = tk.Frame(content, bg=t["bg_panel"])
        r1.pack(fill="x", pady=4)
        tk.Label(r1, text="Batch prompt threshold (files):", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=28, anchor="w").pack(side="left")
        var_batch = tk.StringVar(master=dlg, value=str(getattr(self, "dnd_batch_threshold", 10)))
        ent_batch = tk.Entry(r1, textvariable=var_batch, width=8, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid")
        ent_batch.pack(side="left", padx=4)
        tk.Label(r1, text="(0 = never prompt)", font=("Segoe UI", 8), bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left", padx=4)

        # Row 2: Size threshold
        r2 = tk.Frame(content, bg=t["bg_panel"])
        r2.pack(fill="x", pady=4)
        tk.Label(r2, text="Large file threshold (MB):", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=28, anchor="w").pack(side="left")
        var_size = tk.StringVar(master=dlg, value=str(getattr(self, "dnd_size_threshold_mb", 25.0)))
        ent_size = tk.Entry(r2, textvariable=var_size, width=8, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid")
        ent_size.pack(side="left", padx=4)
        tk.Label(r2, text="(0 = never prompt)", font=("Segoe UI", 8), bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left", padx=4)

        # Bottom buttons
        btn_bar = tk.Frame(dlg, bg=t["bg_panel"], padx=18, pady=12)
        btn_bar.pack(fill="x", side="bottom")

        def _safe_close(_e: Optional[tk.Event] = None):
            safe_grab_release(dlg)
            dlg.destroy()

        def _save():
            try:
                b_val = max(0, int(var_batch.get().strip()))
            except ValueError:
                b_val = 10
            try:
                s_val = max(0.0, float(var_size.get().strip()))
            except ValueError:
                s_val = 25.0
            self.dnd_batch_threshold = b_val
            self.dnd_size_threshold_mb = s_val
            self.dnd_filter_binary = bool(var_filter.get())
            self._save_user_prefs(silent=True)
            self.lbl_status.config(text="Drag & Drop safety settings saved.")
            safe_grab_release(dlg)
            dlg.destroy()
            messagebox.showinfo(
                "Settings Saved",
                "Drag & Drop safety settings have been saved.",
                parent=self,
            )

        dlg.protocol("WM_DELETE_WINDOW", _safe_close)
        dlg.bind("<Escape>", _safe_close)
        ttk.Button(btn_bar, text="Save Settings", style="Accent.TButton", command=_save).pack(side="left", padx=(0, 6))
        ttk.Button(btn_bar, text="Cancel", style="TButton", command=_safe_close).pack(side="left")

    def _handle_dropped_paths(self, paths: List[Path]) -> None:
        """Process files or folders dropped onto the Misora window safely."""
        self._dnd_in_progress = False  # reset early so crashes don't lock DnD
        try:
            if not paths:
                return
            self.logger.info("Drag & Drop", f"Received {len(paths)} dropped item(s): {[str(p) for p in paths]}")

            known_binary_exts = {
                ".exe", ".dll", ".so", ".dylib", ".bin", ".dat",
                ".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico", ".tga",
                ".zip", ".7z", ".rar", ".tar", ".gz", ".bz2",
                ".db", ".sqlite", ".db3",
                ".mp3", ".wav", ".ogg", ".flac", ".aac",
                ".mp4", ".mkv", ".avi", ".mov", ".usm",
                ".pdf", ".doc", ".docx", ".xls", ".xlsx"
            }

            files = [p for p in paths if p.is_file()]
            dirs = [p for p in paths if p.is_dir()]

            # Guard: check for completely empty files (0 bytes)
            if files:
                empty_files = [f for f in files if f.stat().st_size == 0]
                if empty_files and len(empty_files) == len(files):
                    self.lbl_status.config(text="Dropped file(s) are empty (0 bytes). Scope and documents unchanged.")
                    messagebox.showwarning(
                        "Empty File(s)",
                        f"The dropped file(s) are completely empty (0 bytes).\n\n"
                        f"No files were opened, and search/project scopes were left unchanged.",
                        parent=self
                    )
                    return

            # 1. Process dropped files
            if files:
                misora_files = [f for f in files if f.suffix.lower() == MISORA_WORKSPACE_EXT and f.stat().st_size > 0]
                regular_files = [f for f in files if f.suffix.lower() != MISORA_WORKSPACE_EXT]
                if misora_files:
                    self.open_project(misora_files[0])
                files = regular_files

            if files:
                filter_bin = getattr(self, "dnd_filter_binary", True)
                if filter_bin:
                    to_open = [f for f in files if f.suffix.lower() not in known_binary_exts and f.stat().st_size > 0]
                    skipped = [f for f in files if f.suffix.lower() in known_binary_exts or f.stat().st_size == 0]
                else:
                    to_open = [f for f in files if f.stat().st_size > 0]
                    skipped = [f for f in files if f.stat().st_size == 0]

                if skipped and not to_open:
                    self.lbl_status.config(
                        text=f"Skipped {len(skipped)} binary/unsupported file(s). Use 'File -> Force Open Any File...' to override."
                    )
                    self.logger.warning("Drag & Drop", f"Skipped binary/empty files: {[f.name for f in skipped]}")
                elif to_open:
                    if self._check_batch_safety(to_open):
                        opened = 0
                        for f in to_open:
                            try:
                                self.open_file(f)
                                opened += 1
                            except Exception as exc:  # noqa: BLE001
                                self.logger.error("Drag & Drop", f"Could not open {f.name}: {exc}")
                        msg = f"Opened {opened} file(s) via drag & drop."
                        if skipped:
                            msg += f" ({len(skipped)} binary file(s) skipped)"
                        self.lbl_status.config(text=msg)
                    else:
                        self.lbl_status.config(text="File drop cancelled by user.")

            # 2. Process dropped folder(s)
            if dirs:
                if len(dirs) > 1:
                    extra_count = len(dirs) - 1
                    extra_names = ", ".join(f"'{d.name}'" for d in dirs[1:4])
                    if extra_count > 3:
                        extra_names += f" and {extra_count - 3} more"
                    warn_msg = f"Multiple folders dropped ({len(dirs)}). Opened first folder '{dirs[0].name}'; remaining {extra_count} folder(s) ignored."
                    self.lbl_status.config(text=warn_msg)
                    self.show_toast(f"⚠ Only 1 folder opened. {extra_count} ignored: {extra_names}")
                    self.logger.warning("Drag & Drop", warn_msg)
                self._process_opened_folder(dirs[0], source_label="Drag & Drop")
        except Exception as exc:
            self.logger.exception("Error while handling dropped path(s):", exc)
            messagebox.showerror("Drag & Drop Error", f"Failed to open dropped item:\n{exc}")
        finally:
            self._dnd_in_progress = False

    def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:
        """Handle opening a folder with consistent multi-file prompt, batch safety, and scope assignment."""
        folder = Path(folder).resolve()
        try:
            story_files = (
                sorted(folder.glob("*.unity3d")) +
                sorted(folder.glob("*.asset")) +
                sorted(folder.glob("*.txt"))
            )
        except (OSError, PermissionError) as scan_err:
            self.logger.error(source_label, f"Error scanning folder '{folder}': {scan_err}")
            messagebox.showerror("Folder Access Error", f"Could not access folder '{folder.name}':\n{scan_err}", parent=self)
            return

        if not story_files:
            if source_label == "Drag & Drop":
                self.lbl_status.config(
                    text=f"Dropped folder '{folder.name}' contains no story files (.unity3d/.asset/.txt). Scope unchanged."
                )
                self.show_toast(f"No story files in: {folder.name}")
                messagebox.showwarning(
                    "No Story Files Found",
                    f"Folder '{folder.name}' contains no Princess Connect story files (.unity3d, .asset, .txt).\n\n"
                    f"Search and project scopes were left completely unchanged.",
                    parent=self
                )
                return

            ans = True
            if source_label not in ("Test", "unittest"):
                ans = messagebox.askyesno(
                    "Set Search Scope",
                    f"No story files (.unity3d, .asset, .txt) were found in '{folder.name}'.\n\n"
                    f"Do you want to set your search scope to this folder anyway?",
                    parent=self,
                    default=messagebox.NO
                )
            if ans:
                self.selected_search_folder = folder
                self.last_opened_dir = folder
                self.folder_path_var.set(str(folder))
                self.scope_var.set("folder")
                self._sync_scope_widgets()
                self._save_user_prefs(silent=True)
                self.lbl_status.config(text=f"Search scope set to folder: '{folder.name}' (no story files found to open)")
                self.show_toast(f"Search folder set to: {folder.name}")
            return

        self.last_opened_dir = folder
        if len(story_files) == 1:
            try:
                self.open_file(story_files[0])
                self.scope_var.set("current")
                self._sync_scope_widgets()
                self._save_user_prefs(silent=True)
                self.lbl_status.config(
                    text=f"Opened \"{story_files[0].name}\" from folder. Search scope set to Current File(s)."
                )
            except Exception as exc:  # noqa: BLE001
                self.logger.error(source_label, f"Could not open {story_files[0].name}: {exc}")
        else:
            ans = messagebox.askyesnocancel(
                "Open Folder Story Files",
                f"Found {len(story_files)} story file(s) in folder '{folder.name}'.\n\n"
                f"  Yes    – Open all {len(story_files)} files as editor tabs\n"
                f"  No     – Set search scope to this folder only (open nothing)\n"
                f"  Cancel – Abort: do nothing, keep current state",
                default=messagebox.YES,
            )
            if ans is True:
                if self._check_batch_safety(story_files):
                    opened = 0
                    for sf in story_files:
                        try:
                            self.open_file(sf)
                            opened += 1
                        except Exception as exc:  # noqa: BLE001
                            self.logger.error(source_label, f"Could not open {sf.name}: {exc}")
                    # When all files are opened into tabs, switch scope to Current File(s)
                    self.scope_var.set("current")
                    self._sync_scope_widgets()
                    self._save_user_prefs(silent=True)
                    self.lbl_status.config(
                        text=f"Opened {opened} file(s) into tabs. Search scope set to Current File(s)."
                    )
                else:
                    self.lbl_status.config(text=f"{source_label} cancelled by user.")
            elif ans is False:
                # "No" = Set search scope to this folder only (open nothing)
                self.selected_search_folder = folder
                self.folder_path_var.set(str(folder))
                self.scope_var.set("folder")
                self._sync_scope_widgets()
                self._save_user_prefs(silent=True)
                self.lbl_status.config(
                    text=f"Search scope set to folder: '{folder.name}' ({len(story_files)} story file(s) found). No files opened."
                )
                self.show_toast(f"Search folder set to: {folder.name}")
            else:
                # "Cancel" = Abort: do nothing, touch nothing!
                self.lbl_status.config(text=f"{source_label} cancelled. No changes made.")

    # -------------------------------------------------------------------------
    # Environment & WCAG Contrast-Safe ttk Styling (#13, #4, #7)
    # -------------------------------------------------------------------------
