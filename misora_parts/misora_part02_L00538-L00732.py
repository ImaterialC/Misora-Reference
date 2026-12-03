# misora.py PART 02/46 | ORIG L538-L732/24390 | SHA:0c6620dfbde8
# SYMS: L538:_AllScriptPoolCard.__init__, L627:class _AllScriptBox0Card, L630:_AllScriptBox0Card.__init__, L690:class _XuatBoxSnapshot, L698:class _XuatDocSnapshot, L701:_XuatDocSnapshot.__init__, L726:_XuatDocSnapshot.get_metadata, L730:class MisoraApp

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


class MisoraApp(tk.Tk):
    """Main Application Window for Misora: Story Editor."""

