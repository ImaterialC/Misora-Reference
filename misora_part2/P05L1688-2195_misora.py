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


