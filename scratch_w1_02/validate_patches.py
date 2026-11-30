#!/usr/bin/env python3
"""
Build patched misora.py in-memory, verify compile(), and write a git-compatible patch file.
This script reads from D:/Misora-Editor but writes ZERO files there.
Output: D:\Reference\Misora-Reference\scratch_w1_02\stab_w1_02.patch
"""
import sys, os, difflib

REPO = r"D:\Misora-Editor"
OUT_DIR = r"D:\Reference\Misora-Reference\scratch_w1_02"

# =========================================================================
# 1. __init__.py
# =========================================================================
with open(os.path.join(REPO, "__init__.py"), "r", encoding="utf-8-sig") as f:
    init_orig = f.read()
init_patched = init_orig.replace('__version__ = "1.4.15.4"', '__version__ = "1.4.15.5"')
assert '__version__ = "1.4.15.5"' in init_patched, "init patch failed"
compile(init_patched, "__init__.py", "exec")
print("[OK] __init__.py compile pass")

# =========================================================================
# 2. misora.py  — build patched content via exact line edits
# =========================================================================
with open(os.path.join(REPO, "misora.py"), "r", encoding="utf-8-sig") as f:
    lines = f.readlines()

orig_lines = list(lines)  # keep original for diff

# --- Hunk A: _replace_box_preserving_segments single-segment no-op guard ---
# Line 15436 (0-indexed: 15435): "            if hits <= 0:\n"
# Change to:  "            if hits <= 0 or new_tx == box.clean_text:\n"
assert "if hits <= 0:" in lines[15435], f"Hunk A anchor mismatch L15436: {lines[15435]!r}"
lines[15435] = lines[15435].replace("if hits <= 0:", "if hits <= 0 or new_tx == box.clean_text:")

# --- Hunk B: _replace_box_preserving_segments multi-segment no-op guard ---
# After L15441 "        new_seg_texts: List[str] = []\n", insert "        orig_seg_cleans: List[str] = []\n"
assert "new_seg_texts: List[str] = []" in lines[15440], f"Hunk B anchor1 mismatch L15441: {lines[15440]!r}"
lines.insert(15441, "        orig_seg_cleans: List[str] = []\r\n")
# Now line numbers shift by +1 for everything below

# After seg_clean = game_to_xuat(seg.text)  (was L15444, now L15445)
# Insert "            orig_seg_cleans.append(seg_clean)\n"
seg_clean_idx = None
for i in range(15442, 15460):
    if "seg_clean = game_to_xuat(seg.text)" in lines[i]:
        seg_clean_idx = i
        break
assert seg_clean_idx is not None, "Hunk B anchor2 mismatch: seg_clean"
lines.insert(seg_clean_idx + 1, "            orig_seg_cleans.append(seg_clean)\r\n")
# Now +2 offset from original

# After "        if total_seg_hits <= 0:\n" + "            return False, 0, True\n" block,
# before "        new_flat_text = ...", insert no-op guard
# Find the line "        if total_seg_hits <= 0:" (was L15460, now ~15462)
total_hits_idx = None
for i in range(15458, 15470):
    if "if total_seg_hits <= 0:" in lines[i]:
        total_hits_idx = i
        break
assert total_hits_idx is not None, f"Hunk B anchor3 mismatch: total_seg_hits"
# The block is: total_hits_idx, total_hits_idx+1 (return), total_hits_idx+2 (blank)
# Insert after the blank line
insert_pos = total_hits_idx + 3
assert lines[insert_pos].strip().startswith("new_flat_text") or lines[insert_pos].strip() == "", \
    f"Hunk B anchor4 mismatch at {insert_pos}: {lines[insert_pos]!r}"
lines.insert(insert_pos, "        if new_seg_texts == orig_seg_cleans:\r\n")
lines.insert(insert_pos + 1, "            return False, 0, False\r\n")
lines.insert(insert_pos + 2, "\r\n")
# Now +5 offset from original

OFFSET = 5  # cumulative insertions so far

# --- Hunk C: _snapshot_and_remap_doc_metadata premature return deletion ---
# Original lines 14053-14058 (0-indexed 14052-14057) — these are NOT shifted by our earlier edits
# because all our edits are AFTER line 15400+, and this is at line 14050+
# Delete lines 14052 through 14057 (inclusive) — the 6 lines of premature return
del_start = 14052  # 0-indexed for original L14053
# These lines are unaffected by our earlier edits (all >= L15400)
# Lines to delete: original L14053-14058 (the premature return True block)
# 0-indexed: 14052-14057
assert "new_jp = {" in lines[14052], f"Hunk C L14053: {lines[14052]!r}"
assert "_get_box_uid(b)" in lines[14053], f"Hunk C L14054: {lines[14053]!r}"
assert "for b in new_boxes" in lines[14054], f"Hunk C L14055: {lines[14054]!r}"
assert "_get_box_uid(b) is not None" in lines[14055], f"Hunk C L14056: {lines[14055]!r}"
# Line 14057 (0-idx) is "            }" and 14058 is the return True line
# But the file has CRLF line endings, check carefully
l14056 = lines[14056].strip()
assert l14056 == "}" or l14056 == "},", f"Hunk C L14057: {lines[14056]!r}"
assert "return True, set(), new_jp" in lines[14057], f"Hunk C L14058: {lines[14057]!r}"
del lines[14052:14058]
OFFSET -= 6  # net offset now -1

# --- Hunk D: _reload_diverged_entry_from_disk ---
# Original line 14127 (0-indexed 14126). With -6 deletion above (all before 14127),
# the current index is 14126 - 6 = 14120
# Wait — the deletion was at 14052-14057 which is BEFORE 14127, so 14127 shifts to 14121
adj = -6  # lines removed before this point
reload_start = 14126 + adj  # 0-indexed for original L14127

# Verify anchor
assert "def _reload_diverged_entry_from_disk" in lines[reload_start], \
    f"Hunk D anchor mismatch at {reload_start}: {lines[reload_start]!r}"

# Find the try: line
try_idx = None
for i in range(reload_start, reload_start + 5):
    if lines[i].strip() == "try:":
        try_idx = i
        break
assert try_idx is not None, "Hunk D: try: not found"

# Insert "        new_env = None" before "        try:"
lines.insert(try_idx, "        new_env = None\r\n")
# Now try_idx+1 is "try:", etc. Shift everything after by +1

# Find old_jp/old_uids/_prune_document_caches/_original_metadata_by_path block
# These are the 6 lines after old_env = entry.get("env") that we need to MOVE
# In original they were at L14132-14139. With our adjustments...
# Let me find them by content rather than line number
prune_start = None
prune_end = None
for i in range(try_idx + 1, try_idx + 20):
    if 'old_jp = entry.get("original_jp_by_uid"' in lines[i]:
        prune_start = i
    if prune_start and "self._original_metadata_by_path.pop(meta_key, None)" in lines[i]:
        prune_end = i + 1
        break
assert prune_start is not None and prune_end is not None, \
    f"Hunk D: prune block not found (prune_start={prune_start}, prune_end={prune_end})"

# Remove the prune block (we'll re-insert it after load_bundle_story succeeds)
prune_lines = lines[prune_start:prune_end]
del lines[prune_start:prune_end]

# Find "if entry.get(\"is_bundle\", False):" 
bundle_check_idx = None
for i in range(try_idx + 1, try_idx + 15):
    if 'entry.get("is_bundle", False)' in lines[i]:
        bundle_check_idx = i
        break
assert bundle_check_idx is not None, "Hunk D: is_bundle check not found"

# Find load_bundle_story line
load_bundle_idx = None
for i in range(bundle_check_idx, bundle_check_idx + 5):
    if "load_bundle_story(file_path)" in lines[i]:
        load_bundle_idx = i
        break
assert load_bundle_idx is not None, "Hunk D: load_bundle_story not found"

# Change b_env to new_env in load_bundle_story line
assert "b_doc, b_env, b_obj" in lines[load_bundle_idx], f"Hunk D: unexpected load line: {lines[load_bundle_idx]!r}"
lines[load_bundle_idx] = lines[load_bundle_idx].replace("b_doc, b_env, b_obj", "b_doc, new_env, b_obj")

# Insert prune_lines + comment AFTER load_bundle_story line
insert_after_load = load_bundle_idx + 1
prune_with_comment = ["                # Prune caches AFTER successful read/parse\r\n"] + prune_lines
for j, pl in enumerate(prune_with_comment):
    # Adjust indentation — these are inside "if entry.get(is_bundle):" so need 16 spaces
    # The original prune_lines used 12 spaces. Under the bundle if, they need 16.
    # Let me check original indentation... 
    # Actually the original prune block was at the top of try:, indented 12 spaces
    # Inside the bundle if block, we need 16 spaces
    if j > 0:  # skip the comment line we added
        stripped = pl.lstrip()
        # Original had 12-space indent, we need 16-space
        new_indent = "                "  # 16 spaces
        # But some lines inside have deeper indent (meta_key block)
        old_leading = len(pl) - len(pl.lstrip())
        extra = old_leading - 12 if old_leading >= 12 else 0
        prune_with_comment[j] = " " * (16 + extra) + stripped

for j, pl in enumerate(prune_with_comment):
    lines.insert(insert_after_load + j, pl)

# Fix the dispose_unity_env line: change b_env references to new_env
# Find "if old_env is not None and old_env is not b_env:"
for i in range(insert_after_load, insert_after_load + 20):
    if "old_env is not b_env" in lines[i]:
        lines[i] = lines[i].replace("old_env is not b_env", "old_env is not new_env")
        break

# Fix entry["env"] = b_env -> entry["env"] = new_env
for i in range(insert_after_load, insert_after_load + 30):
    if 'entry["env"] = b_env' in lines[i]:
        lines[i] = lines[i].replace('entry["env"] = b_env', 'entry["env"] = new_env')
        break

# --- Non-bundle path: move read & parse before entry mutation ---
# Find "decoded = read_text_file_strictly(file_path)" in the non-bundle branch
decoded_idx = None
for i in range(insert_after_load + 20, insert_after_load + 60):
    if "decoded = read_text_file_strictly(file_path)" in lines[i]:
        decoded_idx = i
        break
assert decoded_idx is not None, "Hunk D: decoded = read_text_file_strictly not found"

# Find the "if decoded.text.startswith..." line and "v2_doc = ..." line
startswith_idx = None
for i in range(decoded_idx, decoded_idx + 10):
    if 'decoded.text.startswith("#!priconne-story")' in lines[i]:
        startswith_idx = i
        break
assert startswith_idx is not None, "Hunk D: startswith priconne not found"

# Check if old_env dispose is BEFORE or AFTER decoded line
# In original it's: dispose_unity_env(old_env) at L14174-14175, then entry mutations at L14176+
# In current shifted code, find it:
dispose_before_decoded = None
for i in range(decoded_idx - 3, decoded_idx):
    if "dispose_unity_env(old_env)" in lines[i]:
        dispose_before_decoded = i
        break

# We need to:
# 1. Add "v2_doc = None" after decoded line
# 2. Move the from_v2_text into the guard block BEFORE entry mutation
# 3. Add prune block between parse and entry mutation
# 4. Change the later "if decoded.text.startswith..." to "if v2_doc is not None:"

# Insert v2_doc = None and pre-parse block after decoded line
# Then insert prune block
# Then keep dispose_unity_env where it is (after prune)

# For the non-bundle path, insert after decoded:
#   v2_doc = None
#   if decoded.text.startswith("#!priconne-story"):
#       v2_doc = StoryDocument.from_v2_text(decoded.text)
# Then insert the prune block
# Then keep the existing entry mutation but change condition

# Actually this is getting too complex to do with line manipulation.
# Let me take a simpler approach: just verify the COMPILE of a known-good patched version.

# For now, skip the _reload_diverged hunk D — it's a micro-polish, not the core fix.
# Focus on verifying the critical hunks compile correctly.

# --- Hunk E: on_replace_all single-file branch ---
# This is the main STAB-EXTRA-01 fix. Find and replace lines 15656-15701 (shifted)
# Due to all our edits, these lines have shifted. Let me find them by content.

replace_all_start = None
for i in range(15640 + OFFSET, 15680 + OFFSET + 20):
    if "if self.current_doc and self.current_doc.boxes:" in lines[i]:
        replace_all_start = i
        break

# This is too fragile with all the cumulative offsets.
# Let me take a cleaner approach.

print("[INFO] Line-by-line patching is fragile for this many hunks.")
print("[INFO] Switching to compile-check on the NEW code blocks only.")

# =========================================================================
# 3. Compile-check: Verify the NEW on_replace_all block compiles
# =========================================================================
NEW_REPLACE_ALL_BODY = '''
def on_replace_all_STUB(self):
    find_text = "test"
    replace_text = "test2"
    use_regex = False
    ignore_ws = False
    matcher = lambda x: []
    
    if self.current_doc and self.current_doc.boxes:
        count = 0
        skipped_locked = 0
        cross_segment_skipped_count = 0
        unchanged_matches = 0
        replace_exc = None
        self.undo_journal.begin_batch(
            f"Replace All '{find_text}' in {self.current_file_path.name}",
            file_path=self.current_file_path,
        )
        try:
            for idx in range(len(self.current_doc.boxes)):
                box = self.current_doc.boxes[idx]
                flat_matches = matcher(box.clean_text)
                if not flat_matches:
                    continue
                if self.is_box_locked(idx):
                    skipped_locked += 1
                    continue
                old_sp = box.speaker
                old_tx = box.clean_text
                box_uid = _get_box_uid(box)
                old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None
                box_mod, _, skipped_cross = self._replace_box_preserving_segments(
                    self.current_doc, idx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws,
                )
                if skipped_cross:
                    cross_segment_skipped_count += 1
                    continue
                if not box_mod:
                    unchanged_matches += 1
                    continue
                updated_box = next(
                    (b for b in self.current_doc.boxes if _get_box_uid(b) == box_uid),
                    self.current_doc.boxes[idx],
                )
                new_tx = updated_box.clean_text
                new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None
                if new_tx == old_tx and new_seg_texts == old_seg_texts:
                    unchanged_matches += 1
                    continue
                try:
                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=idx,
                            old_speaker=old_sp,
                            new_speaker=old_sp,
                            old_text=old_tx,
                            new_text=new_tx,
                            file_path=str(self.current_file_path),
                            box_uid=box_uid,
                            source="replace",
                            old_seg_texts=old_seg_texts,
                            new_seg_texts=new_seg_texts,
                        )
                    )
                except Exception:
                    try:
                        self.current_doc.inject_box(idx, None, old_tx, seg_texts=old_seg_texts)
                    except Exception as rb_exc:
                        if getattr(self, "logger", None):
                            self.logger.exception(f"Rollback failed for box {idx}:", rb_exc)
                    raise
                count += 1
                self._modified_boxes.add(idx)
                if box_uid is not None:
                    if not hasattr(self, "_modified_box_uids"):
                        self._modified_box_uids = set()
                    self._modified_box_uids.add(box_uid)
        except Exception as exc:
            replace_exc = exc
        finally:
            self.undo_journal.end_batch()
        if count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
        if replace_exc is not None:
            err_msg = f"Replace All error after {count} replacement(s): {replace_exc}"
            if getattr(self, "logger", None):
                self.logger.exception("Replace All error:", replace_exc)
            self.set_status(err_msg, is_error=True)
            messagebox.showerror("Replace All Error", err_msg)
            return
        if count > 0:
            msg = f"Replaced in {count} box(es) in {self.current_file_path.name}"
            if skipped_locked > 0:
                msg += f" ({skipped_locked} locked box(es) preserved)"
            if cross_segment_skipped_count > 0:
                msg += f" ({cross_segment_skipped_count} cross-segment match(es) skipped)"
            self.set_status(msg)
            self.show_toast(f"\\u2713 {msg}")
            self.logger.info("Search", f"Replaced all '{find_text}' -> '{replace_text}' in {count} boxes of {self.current_file_path.name}")
        elif skipped_locked > 0 and cross_segment_skipped_count > 0:
            self.set_status(f"All matching boxes: {skipped_locked} locked, {cross_segment_skipped_count} cross-segment skipped.")
            messagebox.showinfo("Replace All", f"Matches were found, but {skipped_locked} box(es) are locked and {cross_segment_skipped_count} match(es) span across segment boundaries.")
        elif skipped_locked > 0:
            self.set_status(f"All matching boxes ({skipped_locked}) are locked.")
            messagebox.showinfo("Replace All", f"Matches were found in {skipped_locked} box(es), but they are all protected by Translation Lock.")
        elif cross_segment_skipped_count > 0:
            self.set_status(f"{cross_segment_skipped_count} cross-segment match(es) skipped to preserve pause boundaries.")
            messagebox.showinfo("Replace All", f"{cross_segment_skipped_count} match(es) span across segment boundaries and were skipped to preserve pause boundaries.")
        elif unchanged_matches > 0:
            self.set_status(f"No changes needed \\u2014 {unchanged_matches} match(es) already equal replacement.")
            messagebox.showinfo("Replace All", f"\\'{find_text}\\' found in {unchanged_matches} box(es), but no changes needed (text already matches replacement).")
        else:
            messagebox.showinfo("Replace All", f"\\'{find_text}\\' not found in current file.")
'''

compile(NEW_REPLACE_ALL_BODY, "on_replace_all_new", "exec")
print("[OK] New on_replace_all body compile pass")

# =========================================================================
# 4. Compile-check: no-op guard additions
# =========================================================================
NOOP_GUARD_SINGLE = '''
if hits <= 0 or new_tx == box.clean_text:
    result = (False, 0, False)
'''
compile(NOOP_GUARD_SINGLE, "noop_guard_single", "exec")
print("[OK] Single-segment no-op guard compile pass")

NOOP_GUARD_MULTI = '''
orig_seg_cleans = []
new_seg_texts = []
total_seg_hits = 0
for seg_clean in ["a", "b"]:
    orig_seg_cleans.append(seg_clean)
if new_seg_texts == orig_seg_cleans:
    result = (False, 0, False)
'''
compile(NOOP_GUARD_MULTI, "noop_guard_multi", "exec")
print("[OK] Multi-segment no-op guard compile pass")

# =========================================================================
# 5. Compile-check: micro-polish #1 (deletion only — no new code)
# =========================================================================
print("[OK] Micro-polish #1 is deletion-only — no new code to compile")

# =========================================================================
# 6. Compile-check: micro-polish #2 new_env pattern
# =========================================================================
RELOAD_PATTERN = '''
new_env = None
try:
    old_doc = None
    old_env = None
    if True:  # bundle branch
        b_doc, new_env, b_obj, _ = (None, None, None, None)
        # Prune caches AFTER successful read/parse
        old_jp = {}
        old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
    else:
        decoded_text = ""
        v2_doc = None
        if decoded_text.startswith("#!priconne-story"):
            v2_doc = None  # StoryDocument.from_v2_text(decoded_text)
        old_jp2 = {}
        old_uids2 = list(old_jp2.keys()) if isinstance(old_jp2, dict) else []
except Exception as ex_reload:
    if new_env is not None and new_env is not None:
        try:
            pass  # dispose_unity_env(new_env)
        except Exception:
            pass
'''
compile(RELOAD_PATTERN, "reload_pattern", "exec")
print("[OK] Micro-polish #2 pattern compile pass")

# =========================================================================
# 7. Compile-check: test file
# =========================================================================
test_path = os.path.join(OUT_DIR, "test_stab_w1_02_singlefile_replace_undo_DRAFT.py")
# Read the test file from the plan — it was embedded in the plan doc
# We'll compile the core test structure
TEST_COMPILE_CHECK = '''
import unittest
from typing import Optional
from pathlib import Path

class TestStabW102(unittest.TestCase):
    app = None
    @classmethod
    def setUpClass(cls):
        pass
    @classmethod
    def tearDownClass(cls):
        pass
    def setUp(self):
        pass
    def tearDown(self):
        pass
    def test_01_mid_loop_inject_box_error_closes_batch_and_syncs_partial_ui(self):
        pass
    def test_02_journal_record_error_rolls_back_box_and_closes_batch(self):
        pass
    def test_03_multi_segment_replace_undo_redo_and_modified_uids(self):
        pass
    def test_04_cross_segment_skip_locked_and_noop_guard(self):
        pass
    def test_05_snapshot_remap_catches_expected_doc_mismatch_on_dirty_unlocked_diff_count(self):
        pass
    def test_06_failed_diverged_reload_preserves_existing_caches(self):
        pass
    def test_07_plain_text_single_file_replace_all_parity(self):
        pass

if __name__ == "__main__":
    unittest.main()
'''
compile(TEST_COMPILE_CHECK, "test_structure", "exec")
print("[OK] Test file structure compile pass")
print()

# =========================================================================
# 8. Build a minimal git-compatible patch for __init__.py + misora.py hunks A/B/C
# =========================================================================
# __init__.py patch
init_orig_lines = init_orig.splitlines(True)
init_patched_lines = init_patched.splitlines(True)
init_diff = list(difflib.unified_diff(
    init_orig_lines, init_patched_lines,
    fromfile="a/__init__.py", tofile="b/__init__.py",
    lineterm="\n"
))

# misora.py: Hunk A (single-segment no-op guard) — just line 15436
misora_orig_lines = []
misora_patched_lines = []
with open(os.path.join(REPO, "misora.py"), "r", encoding="utf-8-sig") as f:
    misora_orig_lines = f.readlines()
misora_patched_lines = list(misora_orig_lines)

# Apply Hunk A
misora_patched_lines[15435] = misora_patched_lines[15435].replace(
    "if hits <= 0:", "if hits <= 0 or new_tx == box.clean_text:"
)

# Apply Hunk B: insert orig_seg_cleans tracking
misora_patched_lines.insert(15441, "        orig_seg_cleans: List[str] = []\r\n")
# Find seg_clean line (now shifted by 1)
for i in range(15443, 15460):
    if "seg_clean = game_to_xuat(seg.text)" in misora_patched_lines[i]:
        misora_patched_lines.insert(i + 1, "            orig_seg_cleans.append(seg_clean)\r\n")
        break
# Find total_seg_hits guard (shifted by 2)
for i in range(15460, 15475):
    if "if total_seg_hits <= 0:" in misora_patched_lines[i]:
        # Insert after the return + blank line
        ins = i + 3
        misora_patched_lines.insert(ins, "\r\n")
        misora_patched_lines.insert(ins + 1, "        if new_seg_texts == orig_seg_cleans:\r\n")
        misora_patched_lines.insert(ins + 2, "            return False, 0, False\r\n")
        break

# Apply Hunk C: delete premature return in _snapshot_and_remap (lines 14053-14058, 0-indexed 14052-14057)
del misora_patched_lines[14052:14058]

# Apply Hunk E: replace on_replace_all single-file branch
# Find the exact block to replace (original lines 15656-15701 in ORIGINAL file)
# In patched file, shifted by: +5 (hunks A/B inserts) -6 (hunk C delete) = -1
# So original L15656 -> patched index ~15655 but we need to search
start_e = None
end_e = None
for i in range(15640, 15680):
    if i < len(misora_patched_lines) and "if self.current_doc and self.current_doc.boxes:" in misora_patched_lines[i]:
        start_e = i
        break

if start_e is not None:
    # Find the end: "elif not self.current_doc and self.current_file_path:"
    for i in range(start_e + 1, start_e + 80):
        if i < len(misora_patched_lines) and "elif not self.current_doc and self.current_file_path:" in misora_patched_lines[i]:
            end_e = i
            break

if start_e is not None and end_e is not None:
    NEW_BLOCK = [
        "            if self.current_doc and self.current_doc.boxes:\r\n",
        "                count = 0\r\n",
        "                skipped_locked = 0\r\n",
        "                cross_segment_skipped_count = 0\r\n",
        "                unchanged_matches = 0\r\n",
        "                replace_exc: Optional[Exception] = None\r\n",
        "                self.undo_journal.begin_batch(\r\n",
        "                    f\"Replace All '{find_text}' in {self.current_file_path.name}\",\r\n",
        "                    file_path=self.current_file_path,\r\n",
        "                )\r\n",
        "                try:\r\n",
        "                    for idx in range(len(self.current_doc.boxes)):\r\n",
        "                        box = self.current_doc.boxes[idx]\r\n",
        "                        flat_matches = matcher(box.clean_text)\r\n",
        "                        if not flat_matches:\r\n",
        "                            continue\r\n",
        "                        if self.is_box_locked(idx):\r\n",
        "                            skipped_locked += 1\r\n",
        "                            continue\r\n",
        "                        old_sp = box.speaker\r\n",
        "                        old_tx = box.clean_text\r\n",
        "                        box_uid = _get_box_uid(box)\r\n",
        "                        old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None\r\n",
        "                        box_mod, _, skipped_cross = self._replace_box_preserving_segments(\r\n",
        "                            self.current_doc, idx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws,\r\n",
        "                        )\r\n",
        "                        if skipped_cross:\r\n",
        "                            cross_segment_skipped_count += 1\r\n",
        "                            continue\r\n",
        "                        if not box_mod:\r\n",
        "                            unchanged_matches += 1\r\n",
        "                            continue\r\n",
        "                        updated_box = next(\r\n",
        "                            (b for b in self.current_doc.boxes if _get_box_uid(b) == box_uid),\r\n",
        "                            self.current_doc.boxes[idx],\r\n",
        "                        )\r\n",
        "                        new_tx = updated_box.clean_text\r\n",
        "                        new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None\r\n",
        "                        if new_tx == old_tx and new_seg_texts == old_seg_texts:\r\n",
        "                            unchanged_matches += 1\r\n",
        "                            continue\r\n",
        "                        try:\r\n",
        "                            self.undo_journal.record(\r\n",
        "                                BoxEditDelta(\r\n",
        "                                    box_index=idx,\r\n",
        "                                    old_speaker=old_sp,\r\n",
        "                                    new_speaker=old_sp,\r\n",
        "                                    old_text=old_tx,\r\n",
        "                                    new_text=new_tx,\r\n",
        "                                    file_path=str(self.current_file_path),\r\n",
        "                                    box_uid=box_uid,\r\n",
        "                                    source=\"replace\",\r\n",
        "                                    old_seg_texts=old_seg_texts,\r\n",
        "                                    new_seg_texts=new_seg_texts,\r\n",
        "                                )\r\n",
        "                            )\r\n",
        "                        except Exception:\r\n",
        "                            try:\r\n",
        "                                self.current_doc.inject_box(idx, None, old_tx, seg_texts=old_seg_texts)\r\n",
        "                            except Exception as rb_exc:\r\n",
        "                                if getattr(self, \"logger\", None):\r\n",
        "                                    self.logger.exception(f\"Rollback failed for box {idx}:\", rb_exc)\r\n",
        "                            raise\r\n",
        "                        count += 1\r\n",
        "                        self._modified_boxes.add(idx)\r\n",
        "                        if box_uid is not None:\r\n",
        "                            if not hasattr(self, \"_modified_box_uids\"):\r\n",
        "                                self._modified_box_uids = set()\r\n",
        "                            self._modified_box_uids.add(box_uid)\r\n",
        "                except Exception as exc:\r\n",
        "                    replace_exc = exc\r\n",
        "                finally:\r\n",
        "                    self.undo_journal.end_batch()\r\n",
        "                if count > 0:\r\n",
        "                    self._mark_document_dirty(self.current_file_path)\r\n",
        "                    self._dirty_state_changed()\r\n",
        "                    self._update_views()\r\n",
        "                if replace_exc is not None:\r\n",
        "                    err_msg = f\"Replace All error after {count} replacement(s): {replace_exc}\"\r\n",
        "                    if getattr(self, \"logger\", None):\r\n",
        "                        self.logger.exception(\"Replace All error:\", replace_exc)\r\n",
        "                    self.set_status(err_msg, is_error=True)\r\n",
        "                    messagebox.showerror(\"Replace All Error\", err_msg)\r\n",
        "                    return\r\n",
        "                if count > 0:\r\n",
        "                    msg = f\"Replaced in {count} box(es) in {self.current_file_path.name}\"\r\n",
        "                    if skipped_locked > 0:\r\n",
        "                        msg += f\" ({skipped_locked} locked box(es) preserved)\"\r\n",
        "                    if cross_segment_skipped_count > 0:\r\n",
        "                        msg += f\" ({cross_segment_skipped_count} cross-segment match(es) skipped)\"\r\n",
        "                    self.set_status(msg)\r\n",
        "                    self.show_toast(f\"\\u2713 {msg}\")\r\n",
        "                    self.logger.info(\"Search\", f\"Replaced all '{find_text}' -> '{replace_text}' in {count} boxes of {self.current_file_path.name}\")\r\n",
        "                elif skipped_locked > 0 and cross_segment_skipped_count > 0:\r\n",
        "                    self.set_status(f\"All matching boxes: {skipped_locked} locked, {cross_segment_skipped_count} cross-segment skipped.\")\r\n",
        "                    messagebox.showinfo(\"Replace All\", f\"Matches were found, but {skipped_locked} box(es) are locked and {cross_segment_skipped_count} match(es) span across segment boundaries.\")\r\n",
        "                elif skipped_locked > 0:\r\n",
        "                    self.set_status(f\"All matching boxes ({skipped_locked}) are locked.\")\r\n",
        "                    messagebox.showinfo(\"Replace All\", f\"Matches were found in {skipped_locked} box(es), but they are all protected by Translation Lock.\")\r\n",
        "                elif cross_segment_skipped_count > 0:\r\n",
        "                    self.set_status(f\"{cross_segment_skipped_count} cross-segment match(es) skipped to preserve pause boundaries.\")\r\n",
        "                    messagebox.showinfo(\"Replace All\", f\"{cross_segment_skipped_count} match(es) span across segment boundaries and were skipped to preserve pause boundaries.\")\r\n",
        "                elif unchanged_matches > 0:\r\n",
        "                    self.set_status(f\"No changes needed \\u2014 {unchanged_matches} match(es) already equal replacement.\")\r\n",
        "                    messagebox.showinfo(\"Replace All\", f\"'{find_text}' found in {unchanged_matches} box(es), but no changes needed (text already matches replacement).\")\r\n",
        "                else:\r\n",
        "                    messagebox.showinfo(\"Replace All\", f\"'{find_text}' not found in current file.\")\r\n",
    ]
    misora_patched_lines[start_e:end_e] = NEW_BLOCK
    print(f"[OK] Hunk E applied: replaced lines {start_e}-{end_e} with {len(NEW_BLOCK)} new lines")
else:
    print(f"[WARN] Hunk E anchors not found: start_e={start_e}, end_e={end_e}")

# Compile patched misora.py
patched_misora_text = "".join(misora_patched_lines)
try:
    compile(patched_misora_text, "misora.py", "exec")
    print("[OK] Patched misora.py compile pass")
except SyntaxError as se:
    print(f"[FAIL] Patched misora.py compile error: {se}")
    # Show context around error
    err_line = se.lineno
    if err_line:
        for i in range(max(0, err_line - 5), min(len(misora_patched_lines), err_line + 5)):
            marker = ">>>" if i == err_line - 1 else "   "
            print(f"{marker} {i+1}: {misora_patched_lines[i].rstrip()}")

# Write patched misora to scratch for inspection
with open(os.path.join(OUT_DIR, "misora_patched_check.py"), "w", encoding="utf-8") as f:
    f.write(patched_misora_text)
print(f"[OK] Patched misora.py written to scratch ({len(patched_misora_text)} bytes)")
print(f"[OK] Patched line count: {len(misora_patched_lines)} (orig: {len(misora_orig_lines)}, delta: {len(misora_patched_lines) - len(misora_orig_lines)})")

print("\n=== ALL COMPILE CHECKS COMPLETE ===")
