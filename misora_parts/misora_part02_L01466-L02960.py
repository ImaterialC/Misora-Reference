# misora.py PART 02/19 | ORIG L1466-L2960/26392 | SHA:a00dc33fc7cd
# SYMS: L1466:ProjectDiffDialog.__init__, L1581:def write_atomic_utf8, L1592:def make_collision_resistant_backup_path, L1623:def _get_box_uid, L1635:def _hash_mtl_source, L1640:def compute_stable_lock_key, L1645:def get_document_stable_locks, L1662:def restore_stable_locks, L1688:class _ReplaceRowProxy, L1691:_ReplaceRowProxy.__init__, L1694:_ReplaceRowProxy.pack_forget, L1698:_ReplaceRowProxy.grid_remove, L1702:_ReplaceRowProxy.pack, L1706:_ReplaceRowProxy.grid, L1710:_ReplaceRowProxy.winfo_viewable, L1713:_ReplaceRowProxy.winfo_manager, L1717:class _AllScriptPoolCard, L1720:_AllScriptPoolCard.__init__, L1809:class _AllScriptBox0Card, L1812:_AllScriptBox0Card.__init__, L1872:class _XuatBoxSnapshot, L1880:class _XuatDocSnapshot, L1883:_XuatDocSnapshot.__init__, L1908:_XuatDocSnapshot.get_metadata, L1912:class _ProgressTask, L1922:class _ProgressTaskManager, L1939:_ProgressTaskManager.__init__, L1954:_ProgressTaskManager.post_start, L1963:_ProgressTaskManager.post_progress, L1977:_ProgressTaskManager.post_complete, L1980:_ProgressTaskManager.post_fail, L1983:_ProgressTaskManager.post_cancel, L1989:_ProgressTaskManager.start, L2000:_ProgressTaskManager.update, L2011:_ProgressTaskManager.complete, L2016:_ProgressTaskManager.fail, L2021:_ProgressTaskManager.cancel, L2026:_ProgressTaskManager._ensure_polling, L2037:_ProgressTaskManager._poll, L2045:_ProgressTaskManager.drain_now, L2115:_ProgressTaskManager._refresh_display, L2164:_ProgressTaskManager.shutdown, L2196:class MisoraApp, L2199:MisoraApp.__init__, L2610:MisoraApp._close_splash_safely, L2619:MisoraApp.withdraw, L2625:MisoraApp.deiconify, L2629:MisoraApp._clamp_window_to_work_area, L2659:MisoraApp.get_icon, L2663:MisoraApp.safe_clipboard_get, L2675:MisoraApp.safe_clipboard_set, L2691:MisoraApp._install_exception_hooks, L2708:MisoraApp.report_callback_exception, L2717:MisoraApp._on_app_exit, L2799:MisoraApp._teardown_app_resources, L2957:MisoraApp._on_root_destroy

    def __init__(
        self,
        parent: "MisoraApp",
        diff_entries: List[WorkspaceDiffEntry],
        target_name: str = "",
    ) -> None:
        super().__init__(parent)
        self.parent = parent
        self.result: str = "cancel"
        self.title("Open Project — Review Open Files")
        self.geometry("620x380")
        self.minsize(480, 280)
        apply_window_icon(self)

        t = dict(getattr(parent, "theme", None) or THEME)
        t.setdefault("bg_main", t.get("bg_dark", THEME["bg_dark"]))
        self.configure(bg=t["bg_main"])
        fg_main = best_contrast_fg(t["bg_main"], t["fg_text"], "#ffffff")
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")

        header_frame = tk.Frame(self, bg=t["bg_panel"], padx=12, pady=10)
        header_frame.pack(fill="x")
        proj_label = f"'{target_name}'" if target_name else "this project"
        tk.Label(
            header_frame,
            text=f"Opening {proj_label} will replace your currently open files.",
            bg=t["bg_panel"],
            fg=t.get("misora_pink", fg_panel),
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        ).pack(fill="x")
        tk.Label(
            header_frame,
            text="Review the file changes below. Unsaved edits will be lost unless you save first.",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9),
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

        table_frame = tk.Frame(self, bg=t["bg_main"], padx=12, pady=8)
        table_frame.pack(fill="both", expand=True)

        cols = ("file", "status", "dirty")
        tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=10)
        tree.heading("file", text="File")
        tree.heading("status", text="Change")
        tree.heading("dirty", text="State")
        tree.column("file", width=340, anchor="w")
        tree.column("status", width=110, anchor="center")
        tree.column("dirty", width=110, anchor="center")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        status_labels = {"added": "Added", "removed": "Removed", "kept": "Kept"}
        for entry in diff_entries:
            tree.insert(
                "",
                "end",
                values=(
                    entry.display_name,
                    status_labels.get(entry.status, entry.status.title()),
                    "* Unsaved" if entry.is_dirty else "Clean",
                ),
            )

        btn_bar = tk.Frame(self, bg=t["bg_main"], padx=12, pady=10)
        btn_bar.pack(fill="x")

        def _finish(choice: str) -> None:
            self.result = choice
            safe_grab_release(self)
            try:
                if self.winfo_exists():
                    self.destroy()
            except Exception:
                pass

        has_dirty = any(e.is_dirty for e in diff_entries)
        btn_save = ttk.Button(
            btn_bar,
            text="Save Current",
            style="Accent.TButton" if has_dirty else "TButton",
            command=lambda: _finish("save"),
        )
        btn_save.pack(side="right", padx=(6, 0))
        if not has_dirty:
            btn_save.state(["disabled"])

        ttk.Button(
            btn_bar,
            text="Discard & Open",
            style="TButton" if has_dirty else "Accent.TButton",
            command=lambda: _finish("discard"),
        ).pack(side="right", padx=(6, 0))
        ttk.Button(
            btn_bar,
            text="Cancel",
            style="TButton",
            command=lambda: _finish("cancel"),
        ).pack(side="right")

        self.protocol("WM_DELETE_WINDOW", lambda: _finish("cancel"))
        self.bind("<Escape>", lambda _e: _finish("cancel"))
        self.transient(parent)
        try:
            self.grab_set()
        except Exception:
            pass
        parent.wait_window(self)


def write_atomic_utf8(
    path: Union[str, Path],
    content: str,
    encoding: str = "utf-8",
    has_bom: bool = False,
    newline: Optional[str] = None,
) -> None:
    """Write text content atomically: delegates to write_atomic_encoded (S3 / S8b-3)."""
    write_atomic_encoded(path, content, encoding=encoding, has_bom=has_bom, newline=newline)


def make_collision_resistant_backup_path(
    source_path: Union[str, Path],
    backup_dir: Union[str, Path],
    tag: str = "bak",
) -> Path:
    """Generate a unique, collision-resistant backup path for a source file (BUG-20 / QW-B17 + Grok-N03).

    Format: <stem>.<tag>_<timestamp_microseconds>_<sha256_path_prefix><suffix>
    Guarantees that same-stem files in different folders saved within the same second
    or microsecond never overwrite each other, disambiguating if the target already exists.
    """
    src_p = Path(source_path)
    b_dir = Path(backup_dir)
    b_dir.mkdir(parents=True, exist_ok=True)

    try:
        norm_str = os.path.normcase(str(src_p.resolve()))
    except Exception:
        norm_str = os.path.normcase(str(src_p))

    path_hash = hashlib.sha256(norm_str.encode("utf-8")).hexdigest()[:8]
    ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    candidate = b_dir / f"{src_p.stem}.{tag}_{ts}_{path_hash}{src_p.suffix}"
    counter = 1
    while candidate.exists():
        candidate = b_dir / f"{src_p.stem}.{tag}_{ts}_{path_hash}_{counter}{src_p.suffix}"
        counter += 1
    return candidate


def _get_box_uid(box: Any) -> Optional[int]:
    """Get runtime UID from a Box, falling back to its primary segment record UID (S06 / BUG-12)."""
    if box is None:
        return None
    uid = getattr(box, "uid", None)
    if uid is not None and uid != 0:
        return uid
    if hasattr(box, "segs") and box.segs and getattr(box.segs[0], "record", None):
        return getattr(box.segs[0].record, "uid", None)
    return uid


def _hash_mtl_source(text: str) -> str:
    """Canonical SHA-256 hash helper for MTL source text identity matching (BUG-27)."""
    return hashlib.sha256((text or "").strip().encode("utf-8")).hexdigest()


def compute_stable_lock_key(box_ordinal: int, original_jp_text: str) -> Tuple[int, str]:
    """Compute stable lock identity (box_ordinal, sha256(original_jp_text)) (S06 / BUG-12 / Invariant 6)."""
    return (box_ordinal, hashlib.sha256(original_jp_text.encode("utf-8")).hexdigest())


def get_document_stable_locks(
    doc: Any,
    locked_uids: Set[int],
    original_jp_by_uid: Dict[int, str],
) -> List[Tuple[int, str]]:
    """Extract list of stable lock keys (box_ordinal, sha256(jp)) for locked boxes in doc."""
    if not doc or not getattr(doc, "boxes", None):
        return []
    stable_locks: List[Tuple[int, str]] = []
    for i, box in enumerate(doc.boxes):
        b_uid = _get_box_uid(box)
        if b_uid is not None and b_uid in locked_uids:
            jp_text = original_jp_by_uid.get(b_uid, box.clean_text)
            stable_locks.append(compute_stable_lock_key(i, jp_text))
    return stable_locks


def restore_stable_locks(
    doc: Any,
    stable_locks: Iterable[Tuple[int, str]],
    original_jp_by_uid: Optional[Dict[int, str]] = None,
) -> Tuple[Set[int], List[Tuple[int, str]]]:
    """Restore stable lock keys against doc.boxes, returning (matched_uids, unresolved_locks) (S06 / BUG-12)."""
    matched_uids: Set[int] = set()
    unresolved: List[Tuple[int, str]] = []
    if not doc or not getattr(doc, "boxes", None):
        return matched_uids, list(stable_locks)

    orig_map = original_jp_by_uid or {}
    for ordinal, expected_hash in stable_locks:
        if 0 <= ordinal < len(doc.boxes):
            box = doc.boxes[ordinal]
            b_uid = _get_box_uid(box)
            jp_text = orig_map.get(b_uid, box.clean_text)
            actual_hash = hashlib.sha256(jp_text.encode("utf-8")).hexdigest()
            if actual_hash == expected_hash:
                if b_uid is not None:
                    matched_uids.add(b_uid)
                continue
        unresolved.append((ordinal, expected_hash))
    return matched_uids, unresolved


class _ReplaceRowProxy:
    """Proxy object maintaining backwards compatibility for self.row_replace."""

    def __init__(self, app: Any) -> None:
        self.app = app

    def pack_forget(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def grid_remove(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def pack(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def grid(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def winfo_viewable(self) -> bool:
        return bool(getattr(self.app, "_replace_row_visible", False))

    def winfo_manager(self) -> str:
        return "grid" if getattr(self.app, "_replace_row_visible", False) else ""


class _AllScriptPoolCard(tk.Frame):
    """Reusable read-only virtualized All Script dialogue card widget (S10)."""

    def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:
        super().__init__(master, bd=0, highlightthickness=1, takefocus=0)
        self.app = app
        self.bound_box_idx: Optional[int] = None
        self.bound_box_uid: Optional[int] = None
        self.win_id: Optional[int] = None

        self.hdr = tk.Frame(self, padx=8, pady=4)
        self.hdr.pack(fill="x")

        self.sel_slot = tk.Frame(self.hdr, width=30, height=20)
        self.sel_slot.pack_propagate(False)
        self.sel_slot.pack(side="left", padx=(0, 4))
        self.lbl_sel = tk.Label(
            self.sel_slot, text="    ", font=("Consolas", 9, "bold"), anchor="w", cursor="hand2"
        )
        self.lbl_sel.pack(fill="both", expand=True)

        self.lbl_lock = tk.Label(
            self.hdr, text="🔓", font=("Segoe UI", 9), width=3, anchor="center", cursor="hand2"
        )
        self.lbl_lock.pack(side="left", padx=(0, 4))

        self.lbl_badge = tk.Label(
            self.hdr, text="◆ [BOX #001]", font=("Consolas", 9, "bold"), anchor="w"
        )
        self.lbl_badge.pack(side="left", padx=(0, 6))

        self.lbl_speaker = tk.Label(self.hdr, text="", anchor="w")
        self.lbl_speaker.pack(side="left", padx=(0, 6))

        self.lbl_voice = tk.Label(self.hdr, text="", anchor="w")
        self.lbl_voice.pack(side="left", padx=(0, 6))

        self.lbl_segs = tk.Label(self.hdr, text="", anchor="w")
        self.lbl_segs.pack(side="left")

        self.body_wrap = tk.Frame(self, padx=0, pady=0, bd=0, highlightthickness=0)
        self.body_wrap.pack_propagate(False)
        self.body_wrap.pack(anchor="w", padx=12, pady=(0, 6))

        self.txt_body = tk.Text(
            self.body_wrap,
            width=1,
            height=3,
            wrap="none",
            undo=False,
            state="disabled",
            cursor="arrow",
            bd=1,
            relief="solid",
            highlightthickness=0,
            padx=8,
            pady=4,
            takefocus=1,
            exportselection=False,
        )
        self.txt_body.pack(fill="both", expand=True)
        self.txt_body._as_pool_card = self  # type: ignore[attr-defined]

        # Dynamic event bindings reading card.bound_box_idx at event time (zero stale closures)
        self.lbl_sel.bind("<Button-1>", lambda _e, c=self: self.app._on_as_card_sel_click(c))
        self.lbl_lock.bind("<Button-1>", lambda _e, c=self: self.app._on_as_card_lock_click(c))

        for w in (self, self.hdr, self.sel_slot, self.lbl_badge, self.lbl_speaker, self.lbl_voice, self.lbl_segs, self.body_wrap):
            w.bind("<Button-1>", lambda _e, c=self: self.app._on_as_card_click(c))
            w.bind("<Double-Button-1>", lambda _e, c=self: self.app._on_as_card_double_click(c))
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)
        for w in (self.lbl_sel, self.lbl_lock):
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)

        self.txt_body.bind(
            "<Button-1>",
            lambda _e, c=self: (c.txt_body.focus_set(), self.app._on_as_card_click(c))[1],
        )
        self.txt_body.bind(
            "<Double-Button-1>",
            lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1],
        )
        self.txt_body.bind("<Return>", lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1])
        self.txt_body.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.txt_body.bind("<Shift-MouseWheel>", lambda e, c=self: self.app._on_as_card_shift_mousewheel(e, c))
        self.txt_body.bind("<Up>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "up"))
        self.txt_body.bind("<Down>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "down"))
        self.txt_body.bind("<Prior>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "prior"))
        self.txt_body.bind("<Next>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "next"))
        self.app._install_shortcuts_bindtag(self.txt_body)


class _AllScriptBox0Card(tk.Frame):
    """Full-width, auto-wrapped Box 0 Story Metadata & Synopsis block for All Script (U-17, U-18)."""

    def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:
        super().__init__(master, bd=0, highlightthickness=1, takefocus=0)
        self.app = app
        self.bound_box_idx: int = -1
        self.win_id: Optional[int] = None

        self.hdr = tk.Frame(self, padx=8, pady=4)
        self.hdr.pack(fill="x")

        self.sel_slot = tk.Frame(self.hdr, width=30, height=20)
        self.sel_slot.pack_propagate(False)
        self.sel_slot.pack(side="left", padx=(0, 4))
        self.lbl_sel = tk.Label(
            self.sel_slot, text="    ", font=("Consolas", 9, "bold"), anchor="w", cursor="hand2"
        )
        self.lbl_sel.pack(fill="both", expand=True)

        self.lbl_lock_pad = tk.Label(self.hdr, text="   ", width=3, anchor="center")
        self.lbl_lock_pad.pack(side="left", padx=(0, 4))

        self.lbl_badge = tk.Label(
            self.hdr, text="◆ [BOX #000]", font=("Consolas", 9, "bold"), anchor="w"
        )
        self.lbl_badge.pack(side="left", padx=(0, 6))

        self.lbl_title_tag = tk.Label(
            self.hdr, text="[STORY METADATA & SYNOPSIS]", font=("Segoe UI", 9, "bold"), anchor="w"
        )
        self.lbl_title_tag.pack(side="left")

        self.lbl_meta = tk.Label(self, text="", anchor="w", justify="left", padx=12, pady=2)
        self.lbl_meta.pack(fill="x")

        self.txt_summary = tk.Text(
            self,
            width=1,
            height=3,
            wrap="word",
            undo=False,
            state="disabled",
            cursor="arrow",
            bd=1,
            relief="solid",
            highlightthickness=0,
            padx=10,
            pady=6,
            takefocus=1,
            exportselection=False,
        )
        self.txt_summary.pack(fill="both", expand=True, padx=12, pady=(2, 8))

        self.lbl_sel.bind("<Button-1>", lambda _e: self.app._on_as_box0_sel_click())
        for w in (self, self.hdr, self.sel_slot, self.lbl_lock_pad, self.lbl_badge, self.lbl_title_tag, self.lbl_meta, self.txt_summary):
            w.bind("<Button-1>", lambda _e: self.app._on_as_box0_click())
            w.bind("<Double-Button-1>", lambda _e: (self.app._on_as_box0_double_click(), "break")[1])
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.lbl_sel.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.app._install_shortcuts_bindtag(self.txt_summary)


@dataclass(frozen=True)
class _XuatBoxSnapshot:
    """Immutable pure-Python snapshot of one StoryDocument Box for background XUAT workers."""
    speaker: str
    clean_text: str
    text: str


class _XuatDocSnapshot:
    """Immutable, Tk-free snapshot of StoryDocument boxes & Box 0 metadata (Guardrail #1)."""

    def __init__(self, doc: Any) -> None:
        boxes_snap: List[_XuatBoxSnapshot] = []
        if doc and getattr(doc, "boxes", None):
            for b in doc.boxes:
                boxes_snap.append(
                    _XuatBoxSnapshot(
                        speaker=str(getattr(b, "speaker", "") or ""),
                        clean_text=str(getattr(b, "clean_text", "") or ""),
                        text=str(getattr(b, "text", "") or ""),
                    )
                )
        self.boxes: Tuple[_XuatBoxSnapshot, ...] = tuple(boxes_snap)
        raw_meta: Dict[str, str] = {}
        if doc and callable(getattr(doc, "get_metadata", None)):
            try:
                m = doc.get_metadata() or {}
                raw_meta = {
                    "title": str(m.get("title", "") or ""),
                    "subtitle": str(m.get("subtitle", "") or ""),
                    "summary": str(m.get("summary", "") or ""),
                }
            except Exception:
                raw_meta = {}
        self._meta: Dict[str, str] = raw_meta

    def get_metadata(self) -> Dict[str, str]:
        return dict(self._meta)


@dataclass
class _ProgressTask:
    """Represents one active background progress task in the unified status bar."""
    task_id: str
    label: str
    gen: int
    progress: float = -1.0  # <0 => indeterminate; 0.0..1.0 => determinate
    is_active: bool = True


class _ProgressTaskManager:
    """Unified status-bar progress controller (U-12 / U-13).

    Separates two thread-safe channels:
      1. O(1) lock-protected latest-progress dict (_latest_progress[task_id]) so high-frequency
         progress updates coalesce without unbounded queue growth or dropping terminal events.
      2. Dedicated reliable _lifecycle_queue for discrete start/complete/fail/cancel events.

    Workers NEVER touch Tkinter directly; only the main thread drains queues and updates widgets.
    """

    TASK_PRIORITY: Dict[str, int] = {
        "archiving_scan": 3,
        "search": 2,
        "reload_xuat": 1,
    }

    def __init__(self, app: "MisoraApp") -> None:
        self.app = app
        self._progress_lock = threading.Lock()
        self._latest_progress: Dict[str, Tuple[int, float, str]] = {}
        self._lifecycle_queue: queue.Queue = queue.Queue()
        self._active_tasks: Dict[str, _ProgressTask] = {}
        self._latest_gen: Dict[str, int] = {}
        self._cancel_events: Dict[Tuple[str, int], threading.Event] = {}
        self._poll_job: Optional[str] = None
        self._indeterminate_running: bool = False
        self._last_terminal_msg: str = ""

    # ------------------------------------------------------------------
    # Worker-safe methods (ZERO Tkinter calls)
    # ------------------------------------------------------------------
    def post_start(
        self,
        task_id: str,
        gen: int,
        label: str,
        cancel_event: Optional[threading.Event] = None,
    ) -> None:
        self._lifecycle_queue.put(("start", str(task_id), int(gen), (str(label), cancel_event)))

    def post_progress(
        self,
        task_id: str,
        gen: int,
        fraction: float,
        label: Optional[str] = None,
    ) -> None:
        with self._progress_lock:
            self._latest_progress[str(task_id)] = (
                int(gen),
                float(fraction),
                str(label) if label is not None else "",
            )

    def post_complete(self, task_id: str, gen: int, message: str = "") -> None:
        self._lifecycle_queue.put(("complete", str(task_id), int(gen), str(message)))

    def post_fail(self, task_id: str, gen: int, message: str = "") -> None:
        self._lifecycle_queue.put(("fail", str(task_id), int(gen), str(message)))

    def post_cancel(self, task_id: str, gen: int, message: str = "") -> None:
        self._lifecycle_queue.put(("cancel", str(task_id), int(gen), str(message)))

    # ------------------------------------------------------------------
    # Main-thread convenience API (thread-safe if called off main thread)
    # ------------------------------------------------------------------
    def start(
        self,
        task_id: str,
        gen: int,
        label: str,
        cancel_event: Optional[threading.Event] = None,
    ) -> None:
        self.post_start(task_id, gen, label, cancel_event=cancel_event)
        if threading.current_thread() is threading.main_thread():
            self.drain_now()

    def update(
        self,
        task_id: str,
        gen: int,
        fraction: float,
        label: Optional[str] = None,
    ) -> None:
        self.post_progress(task_id, gen, fraction, label=label)
        if threading.current_thread() is threading.main_thread():
            self.drain_now()

    def complete(self, task_id: str, gen: int, message: str = "") -> None:
        self.post_complete(task_id, gen, message=message)
        if threading.current_thread() is threading.main_thread():
            self.drain_now()

    def fail(self, task_id: str, gen: int, message: str = "") -> None:
        self.post_fail(task_id, gen, message=message)
        if threading.current_thread() is threading.main_thread():
            self.drain_now()

    def cancel(self, task_id: str, gen: int, message: str = "") -> None:
        self.post_cancel(task_id, gen, message=message)
        if threading.current_thread() is threading.main_thread():
            self.drain_now()

    def _ensure_polling(self) -> None:
        if (
            self._poll_job is None
            and not getattr(self.app, "_destroyed", False)
            and self.app.winfo_exists()
        ):
            try:
                self._poll_job = self.app.after(40, self._poll)
            except Exception:
                self._poll_job = None

    def _poll(self) -> None:
        self._poll_job = None
        if getattr(self.app, "_destroyed", False) or not self.app.winfo_exists():
            return
        self.drain_now()
        if self._active_tasks or not self._lifecycle_queue.empty():
            self._ensure_polling()

    def drain_now(self) -> None:
        """Process all queued lifecycle events and coalesced progress on the Tk main thread."""
        if getattr(self.app, "_destroyed", False) or not self.app.winfo_exists():
            return

        # 1. Drain discrete reliable lifecycle events (never dropped)
        while True:
            try:
                kind, task_id, gen, payload = self._lifecycle_queue.get_nowait()
            except queue.Empty:
                break

            prev_latest = self._latest_gen.get(task_id, -1)
            if kind == "start":
                if gen < prev_latest:
                    continue
                self._latest_gen[task_id] = gen
                label, cancel_ev = payload
                if cancel_ev is not None:
                    self._cancel_events[(task_id, gen)] = cancel_ev
                self._active_tasks[task_id] = _ProgressTask(
                    task_id=task_id,
                    label=label,
                    gen=gen,
                    progress=-1.0,
                    is_active=True,
                )
            elif kind in ("complete", "fail", "cancel"):
                if gen < prev_latest:
                    continue
                cur_task = self._active_tasks.get(task_id)
                if cur_task is not None and cur_task.gen != gen:
                    if gen < cur_task.gen:
                        continue
                if kind == "cancel":
                    cev = self._cancel_events.get((task_id, gen))
                    if cev is not None:
                        try:
                            cev.set()
                        except Exception:
                            pass
                self._cancel_events.pop((task_id, gen), None)
                self._active_tasks.pop(task_id, None)
                with self._progress_lock:
                    prog_entry = self._latest_progress.get(task_id)
                    if prog_entry is not None and prog_entry[0] <= gen:
                        self._latest_progress.pop(task_id, None)
                if payload:
                    self._last_terminal_msg = str(payload)

        # 2. Apply coalesced latest progress snapshot (O(1) per task_id)
        with self._progress_lock:
            snap = dict(self._latest_progress)
            # Prune entries belonging to inactive tasks with older/equal generation
            for tid, (pgen, _frac, _lbl) in list(self._latest_progress.items()):
                cur_task = self._active_tasks.get(tid)
                if cur_task is None or pgen < cur_task.gen:
                    self._latest_progress.pop(tid, None)

        for tid, (pgen, frac, lbl) in snap.items():
            cur_task = self._active_tasks.get(tid)
            if cur_task is not None and cur_task.gen == pgen:
                cur_task.progress = frac
                if lbl:
                    cur_task.label = lbl

        self._refresh_display()
        if self._active_tasks:
            self._ensure_polling()

    def _refresh_display(self) -> None:
        if getattr(self.app, "_destroyed", False) or not self.app.winfo_exists():
            return
        bar = getattr(self.app, "status_progress_bar", None)
        lbl = getattr(self.app, "lbl_status", None)

        if self._active_tasks:
            top = max(
                self._active_tasks.values(),
                key=lambda t: (self.TASK_PRIORITY.get(t.task_id, 0), t.gen),
            )
            n_active = len(self._active_tasks)
            prefix = f"[{n_active} active] " if n_active > 1 else ""
            if lbl is not None and lbl.winfo_exists():
                lbl.config(text=f"{prefix}{top.label}")
            if bar is not None and bar.winfo_exists():
                if not bar.winfo_manager():
                    pack_kw: Dict[str, Any] = {"side": "left", "padx": (4, 8), "pady": 4}
                    if lbl is not None and lbl.winfo_exists() and lbl.winfo_manager():
                        pack_kw["after"] = lbl
                    bar.pack(**pack_kw)
                if top.progress < 0:
                    if str(bar.cget("mode")) != "indeterminate":
                        bar.config(mode="indeterminate")
                    if not self._indeterminate_running:
                        bar.start(12)
                        self._indeterminate_running = True
                else:
                    if self._indeterminate_running:
                        bar.stop()
                        self._indeterminate_running = False
                    if str(bar.cget("mode")) != "determinate":
                        bar.config(mode="determinate")
                    bar["value"] = max(0.0, min(100.0, top.progress * 100.0))
        else:
            if bar is not None and bar.winfo_exists():
                if self._indeterminate_running:
                    try:
                        bar.stop()
                    except Exception:
                        pass
                    self._indeterminate_running = False
                bar["value"] = 0
                if bar.winfo_manager():
                    bar.pack_forget()
            if self._last_terminal_msg and lbl is not None and lbl.winfo_exists():
                lbl.config(text=self._last_terminal_msg)
                self._last_terminal_msg = ""

    def shutdown(self) -> None:
        if self._poll_job is not None:
            try:
                self.app.after_cancel(self._poll_job)
            except Exception:
                pass
            self._poll_job = None
        if self._indeterminate_running:
            bar = getattr(self.app, "status_progress_bar", None)
            if bar is not None:
                try:
                    if bar.winfo_exists():
                        bar.stop()
                except Exception:
                    pass
            self._indeterminate_running = False
        for cev in list(self._cancel_events.values()):
            try:
                cev.set()
            except Exception:
                pass
        self._cancel_events.clear()
        self._active_tasks.clear()
        with self._progress_lock:
            self._latest_progress.clear()
        while True:
            try:
                self._lifecycle_queue.get_nowait()
            except queue.Empty:
                break


class MisoraApp(tk.Tk):
    """Main Application Window for Misora: Story Editor."""

    def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):
        super().__init__()
        self._startup_init_complete: bool = False
        self._caller_withdrew: bool = False
        self._splash: Optional[MisoraSplashScreen] = None

        self.title("Misora: Story Editor")
        self.geometry("1280x820")
        self.minsize(980, 620)
        # Use super().withdraw() internally so initial splash hiding never flips _caller_withdrew (Q-05)
        super().withdraw()

        splash: Optional[MisoraSplashScreen] = None
        if show_splash and _progress_callback is None:
            try:
                splash = MisoraSplashScreen(parent=self)
                self._splash = splash
                splash.process_events()
            except Exception:
                splash = None
                self._splash = None

        def _rpt(val: float, msg: str = ""):
            sp = getattr(self, "_splash", None)
            if sp is not None:
                try:
                    sp.set_progress(val, msg)
                    sp.process_events()
                except Exception:
                    pass
            elif _progress_callback:
                try:
                    _progress_callback(val, msg)
                except Exception:
                    pass

        _rpt(0.10, "Loading core modules…")
        # Central Logger initialized early so startup & config load are recorded
        self.logger = MisoraLogger(DEBUG_LOG_PATH)
        self._install_exception_hooks()

        # Path config & persistent workspace states (initialized before _load_user_prefs)
        self.backup_folder: Optional[Path] = None
        self.project_folder: Optional[Path] = None
        self.bepinex_project_folder: Optional[Path] = None  # Backward-compatible alias
        self.datamine_exe: Optional[Path] = None
        self.external_editor_path: Optional[Path] = None
        self.notepadpp_path: Optional[Path] = None
        self._datamine_confirm_skip: bool = False
        self._left_dock_tab: str = "search"
        self._left_dock_width: int = 340
        self._dock_collapsed: bool = False
        self.show_line_numbers: bool = True
        self.show_column_ruler: bool = False
        self.mtl_config: MTLConfig = MTLConfig()
        self._translator_dialog: Optional[Any] = None
        self._side_drawer_pinned: bool = False
        self.dnd_batch_threshold: int = 10
        self.dnd_size_threshold_mb: float = 25.0
        self.dnd_filter_binary: bool = True
        self.xuat_safety_backup_enabled: bool = True
        self.xuat_archive_dir: Optional[Path] = None
        self.xuat_archive_ext: str = DEFAULT_ARCHIVE_EXT
        self.xuat_archive_strategy: str = "combined"

        _rpt(0.25, "Loading saved preferences…")
        self.font_manager = FontManager(SCRIPT_DIR / "assets" / "fonts", logger=self.logger)
        self._font_migration_notice: Optional[str] = None
        # Load persistent user preferences (fonts, theme colors, paths, mtl settings)
        self.prefs: Dict[str, Any] = self._load_user_prefs()
        self.theme: Dict[str, str] = dict(self.prefs["theme"])
        THEME.update(self.theme)

        dbg_cfg = self.prefs.get("debug", {})
        self.logger.configure(
            level_name=dbg_cfg.get("level", "Info"),
            log_to_file=bool(dbg_cfg.get("log_to_file", False)),
            categories=dbg_cfg.get("categories"),
            log_file_path=DEBUG_LOG_PATH,
        )

        self.configure(bg=self.theme["bg_dark"])
        apply_window_icon(self)

        # State Variables
        self.current_file_path: Optional[Path] = None
        self._current_project_path: Optional[Path] = None
        self.current_doc: Optional[StoryDocument] = None
        self.current_unity_env: Any = None
        self.current_text_obj: Any = None
        self.current_box_idx: int = 0
        self.is_box0_active: bool = False
        self.var_box0_title: tk.StringVar = tk.StringVar(master=self, value="")
        self.var_box0_subtitle: tk.StringVar = tk.StringVar(master=self, value="")
        self.is_bundle_file: bool = False
        self.is_dirty: bool = False
        self._plain_text_content: str = ""
        self.xuat_search_roots: List[Path] = []
        self.xuat_index: Optional[XuatIndex] = None
        self.xuat_entries: Optional[XuatIndex] = None
        self._xuat_index_queue: queue.Queue = queue.Queue()
        self._xuat_index_poll_id: Optional[str] = None
        self._xuat_index_seq: int = 0
        self._xuat_index_cancel: Optional[threading.Event] = None
        self._xuat_index_thread: Optional[threading.Thread] = None
        self._xuat_index_callbacks: List[Tuple[int, Callable[[Optional[XuatIndex], Optional[str]], None]]] = []
        self._xuat_global_choice_overrides: Dict[str, str] = {}
        self._import_xuat_dialog: Optional[Any] = None
        self._xuat_cleanup_dialog: Optional[Any] = None
        self._xuat_cleanup_settings_dialog: Optional[Any] = None
        self._progress_mgr: _ProgressTaskManager = _ProgressTaskManager(self)
        self._ui_ready: bool = False
        self._exit_in_progress: bool = False
        self.selected_search_folder: Optional[Path] = None

        # Steps 3-4: Undo journal & opened-files cache
        self.undo_journal: MasterUndoJournal = MasterUndoJournal()
        self.open_documents: Dict[Path, Any] = {}   # path -> open doc info dict

        # Active NGUI Ribbon color state
        self._active_ngui_color: str = "#7b42bc"
        self._active_ngui_grad_end: str = "#ff7da7"
        self._color_picker_win: Optional[NguiColorPickerPopup] = None

        # Multi-box edit tracking for Continuous View & XUAT sync
        self._original_box_texts: Dict[int, str] = {}
        self._modified_boxes: Set[int] = set()
        # S2: Per-document saved-state checkpoint map (SHA-256 fingerprints keyed by resolved str(path))
        self._saved_state_checkpoints: Dict[str, str] = {}
        self._cont_header_spans: Dict[int, Tuple[str, str]] = {}
        self._suppress_continuous_events: bool = False
        self._card_widgets: Dict[int, Dict[str, Any]] = {}
        self._all_script_block_ranges: Dict[int, Tuple[int, int]] = {}
        self._all_script_line_to_box: Dict[int, int] = {}
        self._all_script_sel_ranges: Dict[int, Tuple[str, str]] = {}
        self._all_script_lock_ranges: Dict[int, Tuple[str, str]] = {}
        self._all_script_body_starts: Dict[int, str] = {}
        self._all_script_render_images: List[Any] = []
        # S10 Virtualized All Script Card Pool & Quick Edit state
        self._as_card_pool: List[_AllScriptPoolCard] = []
        self._as_visible_cards: Dict[int, _AllScriptPoolCard] = {}
        self._as_box0_card: Optional[_AllScriptBox0Card] = None
        self._as_slots: List[Dict[str, Any]] = []
        self._as_slot_offsets: List[int] = []
        self._as_slot_heights: List[int] = []
        self._as_total_height: int = 0
        self._as_scroll_y: float = 0.0
        self._as_card_slot_h: int = 120
        self._as_body_w: int = 480
        self._as_body_h: int = 68
        self._as_pool_overscan: int = 3
        self._as_highlighted_idx: Optional[int] = None
        self._bottom_tab: str = "raw"
        self._qe_session: Optional[Dict[str, Any]] = None
        self._qe_seg_widgets: List[tk.Text] = []
        self._qe_stale: bool = False
        self._suppress_qe_events: bool = False
        self._idx_view_preview: Optional[int] = None
        self._dialogue_preview_images: List[Any] = []
        self.var_select_box_mode: tk.BooleanVar = tk.BooleanVar(master=self, value=False)
        self._selected_boxes: Set[int] = set()
        self._locked_boxes: Set[int] = set()
        self._locked_box_uids: Set[int] = set()
        self._modified_box_uids: Set[int] = set()
        self._original_jp_by_uid: Dict[int, str] = {}
        self._original_metadata_by_path: Dict[str, Dict[str, str]] = {}
        self._box_clipboard: List[Any] = []
        self._box_clipboard_jp_keys: Optional[List[Optional[str]]] = None
        self._is_speaker_pinned: bool = False
        self._pinned_speaker_name: Optional[str] = None
        self._icon_cache: dict = {}
        self._cont_resize_job: Optional[str] = None

        # S8b-1: Toast & Status Notification Manager state
        self._toast_queue: collections.deque = collections.deque()
        self._toast_active: bool = False
        self._toast_after_id: Optional[str] = None
        self._status_after_id: Optional[str] = None
        self._default_status_text: str = "Ready. Drag & Drop or open a .unity3d bundle or folder to begin."
        self._toast_widget: Optional[tk.Label] = None

        # Side Drawer (Customization, NGUI Glossary, & MTL) state
        self._side_drawer_visible: bool = False
        self._side_drawer_tab: str = "customize"
        self._theme_swatch_buttons: Dict[str, tk.Button] = {}
        self._theme_hex_vars: Dict[str, tk.StringVar] = {}
        self._glossary_line_map: Dict[int, int] = {}
        self._selected_glossary_idx: int = 0
        self._filtered_glossary_items: List[Dict[str, str]] = list(NGUI_GLOSSARY_ITEMS)
        self._mtl_drawer_queue: queue.Queue = queue.Queue()
        self._mtl_drawer_poll_id: Optional[str] = None
        self._mtl_single_pending: int = 0
        self._mtl_batch_pending: Dict[int, int] = {}
        self._mtl_drawer_req_seq: int = 0
        self._mtl_drawer_latest_seq: Dict[str, int] = {}
        self._mtl_drawer_cache: "collections.OrderedDict[Tuple[str, str], str]" = collections.OrderedDict()
        self._mtl_drawer_mode: str = "dialogue"
        self._mtl_drawer_cards: Dict[str, Dict[str, Any]] = {}
        if not hasattr(self, "_mtl_drawer_enabled_engines") or not isinstance(self._mtl_drawer_enabled_engines, dict):
            self._mtl_drawer_enabled_engines: Dict[str, bool] = {
                eng: (eng in ("XUAT Cache", "Google"))
                for eng in self._MTL_DRAWER_ENGINE_ORDER
            }
        self._mtl_drawer_engine_vars: Dict[str, tk.BooleanVar] = {}
        for eng in self._MTL_DRAWER_ENGINE_ORDER:
            enabled = bool(self._mtl_drawer_enabled_engines.get(eng, eng in ("XUAT Cache", "Google")))
            self._mtl_drawer_enabled_engines[eng] = enabled
            self._mtl_drawer_engine_vars[eng] = tk.BooleanVar(master=self, value=enabled)
        self._mtl_drawer_active_context: Optional[Tuple[str, int, Any, str]] = None
        self._mtl_all_req_seqs: Dict[Tuple[Any, str], int] = {}
        self._mtl_all_results: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_statuses: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_errors: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_selected_uid: Any = None
        self._mtl_all_block_ranges: List[Tuple[int, int, Any]] = []
        self._mtl_all_last_ctx: Optional[Tuple[str, int, Any, str]] = None
        self._mtl_all_batch_cancel: Optional[threading.Event] = None
        self._mtl_all_batch_gen: int = 0
        self._mtl_all_executor: Optional[concurrent.futures.ThreadPoolExecutor] = None

        # Native Win32 Drag & Drop references (kept alive to prevent GC)
        self._wndprocs: Dict[int, Tuple[Any, Any]] = {}
        self._drop_hwnd: Any = None
        self._dnd_in_progress: bool = False

        # Debug logging & safety state
        self.var_log_to_file = tk.BooleanVar(master=self, value=bool(dbg_cfg.get("log_to_file", False)))
        self.var_xuat_safety_backup = tk.BooleanVar(master=self, value=bool(self.xuat_safety_backup_enabled))

        # Speaker autocomplete popup state (U-3 / U-4)
        self._speaker_popup: Optional[tk.Toplevel] = None
        self._speaker_listbox: Optional[tk.Listbox] = None
        self._speaker_popup_items: List[Tuple[str, str]] = []
        self._speaker_focus_out_after_id: Optional[str] = None
        self._suppress_speaker_popup: bool = False
        self._speaker_popup_navigated: bool = False
        self._speaker_ac_user_typed: bool = False
        self._speaker_ac_initial_text: str = ""
        self._about_dialog: Optional[tk.Toplevel] = None
        self._support_me_dialog: Optional[tk.Toplevel] = None
        self.var_log_level = tk.StringVar(master=self, value=str(dbg_cfg.get("level", "Info")))
        self.var_console_autoscroll = tk.BooleanVar(master=self, value=True)
        self.var_log_categories: Dict[str, tk.BooleanVar] = {}
        saved_cats = dbg_cfg.get("categories", {}) if isinstance(dbg_cfg.get("categories"), dict) else {}
        for cat in LOG_CATEGORIES:
            enabled = True if cat == ALWAYS_ON_CATEGORY else bool(saved_cats.get(cat, True))
            self.var_log_categories[cat] = tk.BooleanVar(master=self, value=enabled)

        # Background search worker & highlighting state
        self.search_engine = ProjectSearchEngine()
        self.sync_manager = XUnitySyncManager()
        self.search_queue: queue.Queue = queue.Queue(maxsize=2048)
        self._search_cancel_event: threading.Event = threading.Event()
        self.search_cancel_flag: bool = False
        self._is_searching: bool = False
        self._search_poll_job: Optional[str] = None
        self.active_search_results: List[SearchResult] = []
        self.active_search_options: Optional[SearchOptions] = None
        self.search_file_groups: List[Dict[str, Any]] = []
        self._file_group_lookup: Dict[str, Dict[str, Any]] = {}
        self._result_line_map: Dict[int, Tuple[str, Any]] = {}
        self._result_idx_to_line: Dict[int, int] = {}
        self._selected_result_idx: Optional[int] = None

        # Background MTL worker queue and request sequencing (Rule 15 / BUG-27)
        self._mtl_queue: queue.Queue = queue.Queue()
        self._mtl_request_seq: int = 0
        self._mtl_pending: int = 0
        self._latest_applied_mtl_seq: Dict[Any, int] = {}
        self._mtl_poll_job: Optional[str] = None
        self._hash_mtl_source = _hash_mtl_source
        self._get_box_uid = _get_box_uid

        # Auto-detect project paths
        self._detect_environment()

        try:
            _rpt(0.55, "Building UI layout…")
            # Build UI
            self._apply_styles()
            self._build_menu()
            self._build_search_bar()

            _rpt(0.70, "Initializing editor panels…")
            self._build_main_panels()
            self._build_side_drawer()
            self._build_status_bar()
            self._bind_shortcuts()

            _rpt(0.85, "Applying theme and fonts…")
            # Sync initial widget fonts & colors with saved preferences
            self._apply_theme_and_fonts_live(save=False)
            self._update_empty_state_visibility()

            # Flush config on exit and unhook Win32 WNDPROC cleanly
            self.protocol("WM_DELETE_WINDOW", self._on_app_exit)
            self.bind("<Destroy>", self._on_root_destroy)

            _rpt(0.88, "Enabling drag & drop…")
            # Enable native OS Drag & Drop safely on the outer frame HWND
            self._init_drag_and_drop()

            # Background polling starts on-demand when work is dispatched (BONUS-03)
            self._search_poll_job = None
            self._mtl_poll_job = None

            # Restore saved window geometry and view toggles (Bug #2 / S9c / MAP-042)
            if hasattr(self, "_saved_geometry") and self._saved_geometry:
                try:
                    sw = int(self.winfo_screenwidth() or 1920)
                    sh = int(self.winfo_screenheight() or 1080)
                    safe_geom = sanitize_window_geometry(
                        self._saved_geometry, sw, sh, work_area_fn=self._get_monitor_work_area
                    )
                    if safe_geom:
                        self.geometry(safe_geom)
                except tk.TclError as exc:
                    self.logger.warning("UI / Theme / Config", f"Failed to apply saved window geometry: {exc}")
                except Exception as exc:
                    self.logger.warning("UI / Theme / Config", f"Unexpected error restoring saved window geometry: {exc}")
            if hasattr(self, "_saved_continuous_view") and hasattr(self, "var_continuous_view"):
                if self._saved_continuous_view:
                    self.var_continuous_view.set(True)
                    self._on_toggle_continuous_view()
                else:
                    self.var_continuous_view.set(False)
            if hasattr(self, "_saved_sync_xuat") and hasattr(self, "var_sync_xuat"):
                self.var_sync_xuat.set(self._saved_sync_xuat)

            self.logger.info("UI / Theme / Config", f"Misora initialized. Config path: {CONFIG_PATH}")
        except Exception:
            if self._splash is not None:
                try:
                    self._splash.close()
                except Exception:
                    pass
                self._splash = None
            raise

        self._startup_init_complete = True
        self._ui_ready = True
        splash_owns_reveal = self._splash is not None
        if not splash_owns_reveal:
            _rpt(1.00, "Ready!")
            self._rpt_done = True
            self.deiconify()
        else:
            self._rpt_done = False

        # Defer session file restoration to idle loop so startup stays non-blocking while splash remains open (Q-05 / BUG-35)
        def _deferred_restore() -> None:
            if not self.winfo_exists() or getattr(self, "_destroyed", False):
                self._close_splash_safely()
                return
            try:
                if splash_owns_reveal:
                    _rpt(0.95, "Restoring session files…")
                if restore_session and getattr(self, "xuat_search_roots", None) and self.xuat_index is None:
                    self._refresh_xuat_index_async(show_progress=False)
                if initial_path and os.path.exists(initial_path):
                    init_p = Path(initial_path)
                    if init_p.is_dir():
                        try:
                            self._process_opened_folder(init_p, source_label="Initial Path")
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed opening initial folder '{initial_path}': {exc}")
                    else:
                        try:
                            self.open_file(init_p)
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed opening initial file '{initial_path}': {exc}")
                    if splash_owns_reveal:
                        _rpt(0.98, "Loading initial workspace…")
                elif restore_session and hasattr(self, "_saved_opened_files") and self._saved_opened_files:
                    restored_paths = [
                        fp for fp in self._saved_opened_files
                        if (isinstance(fp, (str, Path)) and Path(fp).exists())
                    ]
                    total_fp = max(1, len(restored_paths))
                    for idx_fp, fp in enumerate(restored_paths, start=1):
                        if not self.winfo_exists() or getattr(self, "_destroyed", False):
                            return
                        try:
                            self.open_file(fp)
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed restoring session file '{fp}': {exc}")
                        if splash_owns_reveal:
                            _rpt(0.95 + (0.04 * (idx_fp / total_fp)), f"Restoring file {idx_fp}/{total_fp}…")
                    if hasattr(self, "_saved_active_file") and self._saved_active_file:
                        act_exists = Path(self._saved_active_file).exists() if isinstance(self._saved_active_file, (str, Path)) else False
                        if act_exists:
                            try:
                                self.open_file(self._saved_active_file)
                            except Exception as exc:
                                self.logger.error("File I/O", f"Failed activating session file '{self._saved_active_file}': {exc}")
                if splash_owns_reveal:
                    _rpt(1.00, "Ready!")
                    self._rpt_done = True
            finally:
                self._close_splash_safely()
                if (
                    splash_owns_reveal
                    and self.winfo_exists()
                    and not getattr(self, "_destroyed", False)
                    and not getattr(self, "_caller_withdrew", False)
                ):
                    self.deiconify()
                self._clamp_window_to_work_area()

        self.after_idle(_deferred_restore)

    def _close_splash_safely(self) -> None:
        sp = getattr(self, "_splash", None)
        if sp is not None:
            self._splash = None
            try:
                sp.close()
            except Exception:
                pass

    def withdraw(self) -> None:  # type: ignore[override]
        """Track external withdraw() calls after __init__ so _deferred_restore never overrides them."""
        if getattr(self, "_startup_init_complete", False):
            self._caller_withdrew = True
        super().withdraw()

    def deiconify(self) -> None:  # type: ignore[override]
        self._caller_withdrew = False
        super().deiconify()

    def _clamp_window_to_work_area(self) -> None:
        """Clamp a revealed normal main window strictly inside its monitor work area (MAP-042)."""
        try:
            if (
                not self.winfo_exists()
                or getattr(self, "_destroyed", False)
                or getattr(self, "_caller_withdrew", False)
            ):
                return
            if self.state() != "normal":
                return
            self.update_idletasks()
            cur_geom = self.geometry()
            parsed = _parse_tk_geometry(cur_geom)
            if parsed is None or parsed[0] <= 1 or parsed[1] <= 1:
                return
            sw = int(self.winfo_screenwidth() or 1920)
            sh = int(self.winfo_screenheight() or 1080)
            safe_geom = sanitize_window_geometry(
                cur_geom, sw, sh, work_area_fn=self._get_monitor_work_area
            )
            if safe_geom and safe_geom != cur_geom:
                self.geometry(safe_geom)
        except Exception as exc:
            try:
                if hasattr(self, "logger") and self.logger:
                    self.logger.warning("UI / Theme / Config", f"Post-reveal geometry clamp skipped: {exc}")
            except Exception:
                pass

    def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:
        """Retrieve an illustrated icon PhotoImage bound to this MisoraApp Tk instance."""
        return get_icon(name, size, master=self, dpi_aware=dpi_aware)

    def safe_clipboard_get(self) -> str:
        """Read text from clipboard with retry on TclError and CRLF/CR normalization (AGENTS.md Rule 14)."""
        for _ in range(5):
            try:
                val = self.clipboard_get()
                return val.replace("\r\n", "\n").replace("\r", "\n")
            except tk.TclError:
                time.sleep(0.05)
            except Exception:
                break
        return ""

    def safe_clipboard_set(self, text: str) -> None:
        """Write text to clipboard with retry on TclError (AGENTS.md Rule 14)."""
        for _ in range(5):
            try:
                self.clipboard_clear()
                self.clipboard_append(text)
                self.update_idletasks()
                return
            except tk.TclError:
                time.sleep(0.05)
            except Exception:
                break

    # -------------------------------------------------------------------------
    # Global Exception Hooks & Exit Lifecycle
    # -------------------------------------------------------------------------
    def _install_exception_hooks(self) -> None:
        self._prev_excepthook = sys.excepthook
        app_ref = weakref.ref(self)

        def _sys_excepthook(exc_type, exc_value, exc_tb):
            if issubclass(exc_type, KeyboardInterrupt):
                sys.__excepthook__(exc_type, exc_value, exc_tb)
                return
            app = app_ref()
            if app is not None and hasattr(app, "logger") and app.logger:
                app.logger.exception("Unhandled Python exception:", exc_value)
            else:
                sys.__excepthook__(exc_type, exc_value, exc_tb)

        sys.excepthook = _sys_excepthook
        self._installed_excepthook = _sys_excepthook

    def report_callback_exception(self, exc, val, tb) -> None:  # type: ignore[override]
        self.logger.exception("Unhandled Tkinter callback exception:", val)
        try:
            err_msg = f"Error: {val}"
            self.set_status(err_msg, is_error=True)
            self.show_toast(err_msg, duration_ms=4000, is_accent=False, is_error=True, status_bar=False)
        except Exception:
            pass

    def _on_app_exit(self) -> None:
        """Save configuration cleanly on window close and exit (S3).

        Prompts Save/Discard/Cancel per dirty document.
        Aborts exit if Cancel is chosen or if any save fails.
        """
        if getattr(self, "_exit_in_progress", False):
            return
        self._exit_in_progress = True
        completed_destroy = False
        try:
            if not self._flush_active_widget():
                if getattr(self, "logger", None):
                    self.logger.warning("UI / Theme / Config", "Exit aborted: failed to flush active editor widget.")
                return

            dirty_paths = [
                p for p, d in list(self.open_documents.items())
                if (p == self.current_file_path and self.is_dirty) or d.get("dirty")
            ]
            if self.current_file_path and self.is_dirty:
                cur_p = Path(self.current_file_path).resolve()
                if cur_p not in [p.resolve() for p in dirty_paths]:
                    dirty_paths.append(cur_p)

            for p in dirty_paths:
                ans = messagebox.askyesnocancel(
                    "Unsaved Changes",
                    f"'{p.name}' has unsaved changes.\nSave before exiting?",
                    parent=self,
                )
                if ans is None:
                    return
                if ans:
                    if not self._save_document_entry(p):
                        return

            # Sweep pending after jobs first (BUG-32)
            try:
                for job_id in self.tk.call("after", "info"):
                    try:
                        self.after_cancel(job_id)
                    except Exception:
                        pass
            except Exception:
                pass

            self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
            if not self._save_user_prefs(silent=True):
                if getattr(self, "logger", None):
                    self.logger.warning(
                        "UI / Theme / Config",
                        f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
                    )
                try:
                    if hasattr(self, "winfo_exists") and self.winfo_exists():
                        if hasattr(self, "set_status"):
                            self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
                        elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
                            self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
                except tk.TclError:
                    pass
            self._cleanup_drag_and_drop()
            completed_destroy = True
            self.destroy()
        finally:
            if not completed_destroy:
                self._exit_in_progress = False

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

