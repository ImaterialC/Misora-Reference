## Response:
gpt-6-t-mini

I’ll inspect the pinned commit rather than assume the repository still matches the summary. I’ll start with the architecture index, project guidance/state, generator, and test references, then trace the proposed extraction candidates and their import/monkeypatch dependencies before giving a staged recommendation.

The first important finding is that the symbol index is explicitly a navigation aid, not a dependency or reachability map. I’m treating it that way: the index helps locate candidate seams, but I’m checking the actual code and tests before calling any extraction “low risk.” I’m also checking whether the index fingerprints match the pinned source, since that affects how much confidence we can place in its line references.

I’ve confirmed the pin: `84da761` is the docs/index regeneration commit, whose parent `6a8db273` is the indexed source revision. So the index is intentionally fingerprinted against the last source-changing commit, not accidentally stale. The actual `misora.py` blob is about 1.20 MB; I’m using line slices plus the reference split index and test files rather than trying to ingest the monolith wholesale.

# DEF-10 Architecture Review - Misora: Story Editor

(Partial split recommended) (Full decomposition deferred) (Read-only review)

**My recommendation: split `misora.py` incrementally, but do not attempt the complete three-stage decomposition before T-08.**

I would approve a narrowly scoped first phase: extract pure UI utilities, geometry helpers, and one genuinely standalone dialog. Then pause, verify compatibility, and use the experience to decide whether the larger `MisoraApp` domains should be extracted.

The Strangler Fig approach is fundamentally sound. The part I would change is the assumption that a re-export facade automatically preserves compatibility. In this codebase, it does not preserve the existing monkeypatching behavior without additional work.

The biggest architectural opportunity is not simply moving 26,000 lines into different files. It is establishing boundaries that make future UI work easier to understand and safer to change.

---

## 1\. What I verified

I reviewed the repository at the requested commit, rather than assuming the latest version of `main` was identical to that snapshot.

| Item | Source-observed result |
|--------|--------|
| Commit | `84da761cd5133a89e82fb72224a1e01f6ea15b60` |
| Parent source revision | `6a8db273f80d85eda7e66b0da4b2aa0a71b8ee54` |
| Version | `1.4.15.17` |
| `misora.py` | Approximately 26,400 lines, 1.2 MB |
| AST index | 647 declarations in `misora.py` |
| Existing Python organization | `core/`, `assets/`, root `misora.py` |
| Existing UI package | None |
| Existing core separation | Already substantial |

The index is not accidentally stale. The pinned commit is the subsequent index-regeneration commit, and the source revision recorded in the index is its parent. The reference repository's split index also identifies the same source fingerprint.

Relevant references\:

- [github.com](https://github.com/ImaterialC/Misora-Editor/commit/84da761cd5133a89e82fb72224a1e01f6ea15b60?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/docs/architecture/MISORA_SYMBOL_INDEX.md?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Reference/blob/main/misora_parts/00_INDEX_misora.md?utm_source=chatgpt.com)

### An important observation about the monolith

Misora is not a project where all functionality has been dumped into one file without any separation.

You already have useful boundaries in `core/`\:

- `core/story_ast.py`
- `core/script_codec.py`
- `core/bundle_io.py`
- `core/search_engine.py`
- `core/undo_journal.py`
- `core/workspace.py`
- `core/xuat_index.py`
- `core/xuat_cleanup.py`
- `core/mtl_engine.py`
- `core/xunity_sync.py`
- `core/text_encoding.py`

Likewise, `assets/` already separates icon handling, preview frames, and splash-screen behavior.

This changes my interpretation of DEF-10.

**The remaining architectural problem is primarily the UI and application-composition layer, not the entire business logic of Misora.**

That distinction matters. I would not introduce another broad set of services that duplicate responsibilities already properly placed in `core/`\.

### One baseline clarification

`PROJECT_STATE.md` distinguishes 638 discovered test cases from passing test cases. It records a targeted 12-suite gate of 88 passing tests, while also documenting fixture-related failures/skips and the Windows GDI allocation problem in the trailing UI suite.

I would retain those distinctions in the refactor acceptance criteria. A successful migration should not be described as a 638-test pass merely because 638 cases are discovered.

References: [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/PROJECT_STATE.md?utm_source=chatgpt.com)\.

---

# 2\. Should you split now, before T-08?

## My answer: yes, but only the low-risk part

There are compelling reasons to reduce the monolith's responsibility now.

### Benefits

**1\. Human and AI-assisted maintenance becomes more predictable.**

This is the strongest reason in your situation.

A 26,000-line file creates a context problem. Even when an AI assistant understands the application conceptually, it must repeatedly reconstruct the relevant region, determine which symbols belong together, and distinguish unrelated behavior.

A module such as\:

```text
ui/geometry.py
```

gives a future maintainer a much more useful starting point than\:

```text
misora.py
```

It also gives the symbol index more meaningful navigation boundaries.

**2\. T-08 can benefit from better UI ownership.**

The ribbon redesign is a UI concern. Separating reusable UI calculations and components first creates some of the infrastructure needed to make the redesign easier to maintain.

**3\. Smaller modules allow more focused testing.**

Pure color and geometry functions can be tested without constructing `MisoraApp`\. A reusable dialog can have a smaller integration-test surface than the entire application.

**4\. Future UI changes become less intimidating.**

A maintainer working on a dialog should not need to understand unrelated MTL, persistence, or All Script implementation details just to find the correct code.

### Costs and hidden traps

The largest cost is not Python import overhead. It is the migration of implicit dependencies.

`MisoraApp` contains substantial shared state, and many methods rely on module-level names. Moving a method changes where those names are resolved.

A second problem is regression attribution. A large extraction can introduce problems that look unrelated to the actual refactoring, especially in a Tk application with asynchronous work, widget destruction, timers, and shared interpreter state.

Finally, splitting everything immediately before a ribbon redesign risks creating two consecutive architectural changes\:

1. Move existing UI code.
2. Modify the moved UI code to implement the ribbon redesign.

That increases the surface area of both changes.

### Recommended sequencing

| Work | Recommendation |
|--------|--------|
| Extract pure utilities | Proceed first |
| Extract one standalone dialog | Proceed after utilities |
| Move ToolTip | After resolving its dependency seam |
| Begin T-08 redesign | Do not wait for complete DEF-10 |
| Extract All Script, Search, MTL | Evaluate after initial migration and T-08 design |
| Extract persistence workflows | Defer |

I would not make completion of the entire decomposition a prerequisite for T-08.

In fact, I would keep the first extraction behavior-preserving and independent of ribbon redesign. That gives you a clean baseline to compare against.

---

# 3\. Is Strangler Fig with a re-export facade the right architecture?

## The Strangler Fig approach is right; the facade is not sufficient by itself

Keeping `misora.py` as a compatibility entry point is sensible.

For example\:

```python
# misora.py

from ui.geometry import (
    _get_work_area,
    _parse_tk_geometry,
    sanitize_window_geometry,
)

from ui.theme_utils import (
    wcag_relative_luminance,
    wcag_contrast_ratio,
    best_contrast_fg,
)
```

Existing code can continue importing\:

```python
import misora

misora.sanitize_window_geometry(...)
```

That is useful.

However, it only preserves the import path. It does not preserve all the existing runtime lookup behavior.

## The monkeypatching problem

This is the most important technical issue I found.

Consider the current implementation\:

```python
# misora.py

def open_file(self, path):
    result = load_bundle_story(path)
```

The function looks up `load_bundle_story` in the global namespace belonging to `misora.py`\.

An existing test does this\:

```python
with patch("misora.load_bundle_story"):
    app.open_file(path)
```

That works because the function resolves the patched name in the same module.

Now move the implementation\:

```python
# ui/file_operations.py

def open_file(self, path):
    result = load_bundle_story(path)
```

And re-export it\:

```python
# misora.py

from ui.file_operations import open_file
```

The test still patches\:

```python
misora.load_bundle_story
```

But the moved method looks up\:

```python
ui.file_operations.load_bundle_story
```

The patch no longer intercepts the operation.

**Re-exporting a class or function does not change its `__globals__` namespace.**

This is a particularly dangerous failure because the test can continue running without producing an obvious import error. It may simply stop mocking the intended dependency.

### The concrete compatibility risks

| Existing test seam | Effect of a naive extraction |
|--------|--------|
| `misora.CONFIG_PATH = path` | A new module's independent `CONFIG_PATH` binding will not follow it |
| `patch("misora.load_bundle_story")` | A moved method may continue using the original implementation |
| `patch("misora.save_bundle_story")` | Same problem |
| `patch("misora.dispose_unity_env")` | Same problem |
| `patch.object(misora, "messagebox")` | The replacement is not automatically visible in another module |
| `patch.object(misora.ctypes, "WinDLL")` | Usually still works when both modules reference the same imported `ctypes` module object |
| `patch.object(misora.sys, "platform")` | Similarly, member mutation is visible through the shared `sys` module object |
| `patch.object(misora, "_get_work_area")` | A moved widget's own module-global lookup will not automatically see the replacement |

The distinction between rebinding a module attribute and modifying the object referenced by that attribute is crucial here.

I verified several of these patterns in the existing tests\:

- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_t08a_tooltip_clamping.py?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_stab_w2_02_t08a_geometry_win64.py?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_stab_w1_01_multifile_replace_safety.py?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_s8a_dialog_grab_safety.py?utm_source=chatgpt.com)

---

## My preferred solution: a compatibility adapter followed by explicit dependencies

I would use two mechanisms, with different purposes.

### A. Transitional compatibility adapter

For the first migration waves, create something like\:

```text
ui/
    compat.py
```

It should hold a live reference to a narrowly defined set of legacy dependencies.

The facade registers its namespace during bootstrap\:

```python
# misora.py

from ui.compat import bind_legacy_namespace

bind_legacy_namespace(globals())
```

The compatibility module reads the registered namespace when a dependency is needed.

Conceptually\:

```python
# ui/compat.py

_legacy_namespace = None

def bind_legacy_namespace(namespace):
    global _legacy_namespace
    _legacy_namespace = namespace

def legacy_get(name):
    if _legacy_namespace is None:
        raise RuntimeError("Legacy namespace has not been initialized")

    return _legacy_namespace[name]
```

A moved implementation could then resolve a compatibility-sensitive dependency through this adapter\:

```python
load_bundle_story = legacy_get("load_bundle_story")
```

The important property is that the adapter reads the current facade namespace rather than copying the original value during import.

That preserves direct reassignment and monkeypatches without requiring extracted modules to import `misora.py`\.

**However, I would treat this as a temporary migration mechanism, not the final architecture.**

Use an explicit allowlist of supported dependencies. Do not turn it into a general-purpose global service locator.

### B. Move toward injected application dependencies

For new controllers and application services, introduce an explicit dependency container\:

```python
@dataclass
class AppServices:
    load_bundle_story: Callable
    save_bundle_story: Callable
    dispose_unity_env: Callable
    write_atomic_utf8: Callable
    config_path: Path
```

The actual implementation would need appropriately typed signatures and any additional dependencies required by the service.

Tests would inject fakes or mocks into the relevant service rather than patching unrelated module globals.

The resulting migration path is\:

1. Preserve existing tests through the compatibility adapter.
2. Extract modules without breaking their current patch points.
3. Introduce explicit dependencies for newly separated controllers and services.
4. Migrate tests gradually to inject those dependencies.
5. Retire the compatibility adapter when its remaining users disappear.

I would not rewrite all 638 test cases just to accomplish the first extraction.

---

# 4\. The architecture I would aim for

I would keep the first version deliberately small.

```text
Misora-Editor/
│
├── misora.py
│   ├── application bootstrap
│   ├── MisoraApp
│   ├── compatibility facade
│   └── legacy public exports
│
├── core/
│   ├── story_ast.py
│   ├── script_codec.py
│   ├── bundle_io.py
│   ├── search_engine.py
│   ├── undo_journal.py
│   ├── workspace.py
│   ├── mtl_engine.py
│   └── ...
│
├── assets/
│   ├── icon.py
│   ├── preview_frames.py
│   └── splash.py
│
└── ui/
    ├── __init__.py
    ├── compat.py
    ├── geometry.py
    ├── theme_utils.py
    ├── widgets.py
    │
    └── dialogs/
        ├── __init__.py
        ├── common.py
        └── project_diff.py
```

Later, if justified\:

```text
ui/
    controllers/
        all_script_controller.py
        search_controller.py
        mtl_drawer_controller.py

    views/
        all_script_view.py
        ribbon_view.py

application/
    services/
        document_service.py
        persistence_service.py
        translation_service.py
```

The direction of dependencies should be\:

```text
        misora.py
     Bootstrap / Wiring
             |
             v
     Application Services
             |
             v
            Core

        UI Views
             |
             v
      UI Controllers
             |
             v
     Application Services
```

The exact placement of controllers can be adjusted, but the important rules are\:

- `core` must not import Tkinter or `MisoraApp`\.
- `ui` must not import `misora.py` to access application globals.
- Application services should not own Tk widgets.
- Views should not become responsible for bundle serialization or transactional file safety.
- `MisoraApp` should gradually become the composition root and coordinator, not the home of every UI implementation.

One additional concern: the existing bootstrap uses two import routes, `misora.core` and `core`, with a fallback, and also adjusts `sys.path`\. Be careful not to make the new package importable under two names in the same process. Duplicate module identities can create confusing class, cache, and singleton behavior. I would establish one canonical import convention for the new package and test both supported launch modes.

---

# 5\. Exact first extraction candidates

Here is the order I would choose based on the inspected source, not simply the largest blocks in the index.

## Priority 1 - Pure utilities

(Very low risk)

### `ui/theme_utils.py`

Move\:

| Symbol | Original location |
|--------|--------|
| `wcag_relative_luminance` | 642 |
| `wcag_contrast_ratio` | 657 |
| `best_contrast_fg` | 665 |
| `_ensure_wcag_fg` | 678 |
| `_wcag_muted_fg` | 692 |
| `HEX_COLOR_RE` | Near the top-level configuration |

These functions are a particularly good first extraction because they are essentially deterministic calculations.

They do not need `MisoraApp`, a Tk root, or document state.

One boundary decision: do not move all theme-related constants into this module.

Keep these separate for now\:

- `THEME_PRESETS`
- `DEFAULT_PREFS`
- `PRICONNE_SWATCHES`
- `NGUI_GLOSSARY_ITEMS`

They represent application configuration and presentation data, not pure color calculations.

### `ui/geometry.py`

Move\:

| Symbol | Original location |
|--------|--------|
| `_get_work_area` | 206 |
| `_parse_tk_geometry` | 738 |
| `sanitize_window_geometry` | 791 |

This is another good boundary.

`sanitize_window_geometry` already accepts explicit work-area parameters and has very little application coupling.

`_parse_tk_geometry` is also a suitable standalone function.

`_get_work_area` is slightly more complicated because it uses Win32 APIs, `ctypes`, and `sys.platform`\. Nevertheless, its responsibilities are sufficiently isolated.

Keep these two elsewhere initially\:

- `init_process_dpi_awareness`\: application startup responsibility, not a general-purpose geometry utility.
- `_resolve_persistable_window_geometry`\: reads and updates application window state. It is better kept near `MisoraApp` until there is a deliberate window-state abstraction.

**Important\:** Keep the geometry functions re-exported from `misora.py`\. Existing tests directly access `_get_work_area` and `sanitize_window_geometry`\.

Relevant tests\:

- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_t08a_tooltip_clamping.py?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_stab_w2_02_t08a_geometry_win64.py?utm_source=chatgpt.com)
- [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tests/test_stab_w2_03_t08b1_narrow_reachability.py?utm_source=chatgpt.com)

## Priority 2 - Shared dialog utility

(Very low risk)

### `ui/dialogs/common.py`

Move\:

```python
safe_grab_release(dialog)
```

Original location: line 1453.

This is an excellent candidate because it has a narrow responsibility: safely release a modal grab before destroying a dialog.

It is already independently tested.

Keep the old import path\:

```python
from ui.dialogs.common import safe_grab_release
```

and re-export it from `misora.py`\.

Do not turn this module into a large collection of generic Tk helpers prematurely. Add functionality only when another actual dialog needs it.

## Priority 3 - First standalone dialog

(Low risk)

### `ui/dialogs/project_diff.py`

Move\:

```python
class ProjectDiffDialog(tk.Toplevel):
```

Original location: line 1463.

This is the first dialog I would extract.

Why?

- It already receives its parent explicitly.
- It receives the project difference entries explicitly.
- It is a `Toplevel`, not a second Tk application.
- It manages its modal result.
- It does not appear to require a runtime import of the `MisoraApp` class.
- Its use of theme and icon helpers can be handled through explicit imports.

The parent can be typed with a narrow `Protocol` or an appropriate Tk type rather than depending on the concrete `MisoraApp` class.

Preserve the old public name\:

```python
from ui.dialogs.project_diff import ProjectDiffDialog
```

This is a good example of a real architectural boundary rather than merely moving arbitrary lines.

---

## Priority 4 - ToolTip, after fixing its dependency boundary

(Low-to-medium risk)

### `ui/widgets.py`

Move\:

- `ToolTip` - line 267
- `create_tooltip` - line 391

The class is fairly self-contained. Its delayed display, widget binding, timer cancellation, and destruction handling are clearly a reusable widget responsibility.

However, it calls `_get_work_area` through its module's global namespace.

Your existing T-08a tests deliberately patch\:

```python
misora._get_work_area
```

If ToolTip moves to `ui.widgets`, that patch will no longer automatically control the function it calls.

I would solve this using dependency injection\:

```python
class ToolTip:
    def __init__(
        self,
        widget,
        text,
        delay_ms=350,
        work_area_provider=None,
    ):
        ...
```

The facade can retain a compatibility wrapper that supplies a provider using the current `misora._get_work_area`\.

This preserves the important test contract while allowing the widget implementation to become independent.

I would not move ToolTip before that seam is covered by a regression test.

---

# 6\. Which larger application domains should eventually move?

This is where I disagree most with a straightforward `ui/mixins/` implementation.

Some of your proposed domains are cohesive, but they are not equally suitable for mixins.

## A. All Script - highest-value future extraction

(High architectural value)

The All Script view is one of the strongest candidates for eventual separation.

The symbol index identifies a concentrated group around\:

`misora.py:12306-12941`

Including\:

- `_get_as_viewport_size`
- `_compute_as_card_metrics`
- `_ensure_as_pool_capacity`
- `_recompute_as_pool_for_height`
- `_rebuild_as_slots`
- `_ensure_as_box0_card`
- `_bind_as_box0_card`
- `_apply_as_card_visual_state`
- `_populate_as_card_body`
- `_layout_as_visible_cards`
- `_sync_as_active_highlight`
- `_set_as_active_card`
- All Script card selection and navigation handlers

This is a sufficiently coherent responsibility to justify its own module.

However, its selection, locking, Box 0, active-card highlighting, and model-projection behavior are interconnected.

Your recent T-03 stabilization work makes that especially important. The All Script view is not just a collection of card widgets.

My eventual preference\:

```text
ui/
    views/
        all_script_view.py

    controllers/
        all_script_controller.py
```

The controller receives access to the relevant document and application operations through explicit interfaces. The view handles card creation, rendering, scrolling, and visual state.

I would avoid moving all of these methods into an AllScriptMixin as the final design.

A mixin is acceptable as a temporary mechanical extraction, but it does not eliminate shared-state coupling.

## B. Search and Replace - separate the UI workflow from the existing engine

(Medium risk)

You already have\:

```text
core/search_engine.py
```

That is good. Do not duplicate its search logic in a new UI module.

The UI-oriented methods include\:

- `_build_search_bar` - 5343
- `on_start_search` - 15545
- `_run_background_search` - 15715
- `_process_search_queue` - 15807
- `_render_search_results` - 15919
- `on_cancel_search` - 15703
- `on_replace_next` - 16467
- `on_replace_all` - 16584

The important distinction is between\:

1. Searching files and producing results.
2. Managing worker lifecycle and displaying results.
3. Mutating documents and preserving undo behavior.

The first is already in `core`\.

The second belongs in a Search controller.

The third should remain with the application/document mutation boundary until it has a clean service interface.

I would not extract the entire feature into one SearchReplaceMixin.

## C. MTL Drawer - defer

(Higher risk)

The MTL Drawer is cohesive from a user perspective, but it has considerably more internal coupling.

Relevant methods cover approximately\:

`misora.py:19236-20519`

The functionality includes\:

- Drawer construction.
- Engine selection.
- Per-box translation.
- All Script translation.
- Worker dispatch.
- Queue polling.
- Pending-operation state.
- Batch cancellation.
- Cache management.
- Scratchpad persistence.
- UI result application.

This is particularly sensitive because Tkinter widget updates must remain on the UI thread.

I would eventually create an `MtlDrawerController`, but only after the underlying worker/job lifecycle has a well-defined interface.

Do not split it merely because the method names have an `mtl_` prefix.

## D. File and Persistence - do not extract into a UI mixin

(High risk)

This domain is where I would be most conservative.

The relevant methods include\:

| Symbol | Location |
|--------|--------|
| `_load_user_prefs` | 3075 |
| `_save_user_prefs` | 3228 |
| `open_file` | 9834 |
| `_reload_diverged_entry_from_disk` | 14848 |
| `_check_external_bundle_conflict_before_save` | 15034 |
| `_handle_stale_disk_diverged_before_save` | 15095 |
| `on_save` | 15135 |
| `_save_document_entry` | 15405 |
| `on_reload` | 15538 |
| `close_file` | 18186 |
| `save_project` | 18362 |
| `open_project` | 18432 |

This is not just file I/O.

It coordinates\:

- Document lifecycle.
- Dirty-state handling.
- External modification detection.
- Bundle fingerprints.
- Undo state.
- Environment disposal.
- User confirmation.
- Atomic save and restore.
- Workspace transitions.

You already have `core/bundle_io.py` and `core/workspace.py`\.

I would preserve those boundaries and leave the application-level transaction coordinator in `MisoraApp` for now.

When the time comes, extract an application-level document/persistence service with explicit dependencies.

A `FilePersistenceMixin` would make the source smaller, but the actual coupling would remain almost unchanged.

---

# 7\. What I would not do

There are a few tempting approaches that I would actively avoid.

**Do not extract everything by contiguous line ranges.**

The Reference split index is excellent for navigating the monolith, but its 19 slices are reading aids, not architectural boundaries. All Script, Search, MTL, and persistence methods frequently depend on helpers and state outside their apparent line ranges.

**Do not turn every group into a mixin.**

A mixin shares the same `self` and generally relies on undocumented attributes and methods being present. It can reduce file size without reducing dependencies.

If a temporary mixin is used, document its required application interface with a `Protocol` and keep the inheritance hierarchy simple.

**Do not make `ui` import `misora`\.**

That creates a circular dependency waiting to happen\:

```text
misora.py
   |
   v
ui.widgets
   |
   v
misora.py
```

The facade must be the consumer and composition point, not a dependency of the extracted implementation.

**Do not create multiple Tk roots.**

Your current rules are correct: one `tk.Tk()`, with dialogs and splash screens using `Toplevel(parent=...)`\.

A module split must not accidentally introduce a second root or create Tk-dependent resources at import time.

**Do not expect the GDI ceiling to disappear because the code is split.**

Splitting Python modules will not inherently release bitmap handles, reduce the number of widgets, or change Tk interpreter lifetime.

Keep the current lifecycle and GDI test-hygiene work separate from DEF-10. It deserves its own verification path.

---

# 8\. One overlooked task: update the symbol index generator

This is not optional.

The existing [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/tools/generate_symbol_index.py?utm_source=chatgpt.com) currently indexes\:

```python
INDEXED_PATHSPECS = (
    "__init__.py",
    "misora.py",
    ":(glob)core/*.py",
    ":(glob)assets/*.py",
)
```

Its filesystem enumeration also explicitly visits only\:

```python
__init__.py
misora.py
core/*.py
assets/*.py
```

It does not recursively enumerate an arbitrary `ui/` hierarchy.

Consequently, creating `ui/dialogs/` and `ui/widgets.py` without updating the generator would undermine one of the main motivations for this work: making the source discoverable to humans and AI tools.

I would update the generator as part of the first extraction\:

1. Add the new `ui/` paths to the Git source checks.
2. Recursively enumerate Python files under `ui/`\.
3. Include nested packages such as `ui/dialogs/`\.
4. Update the heuristic domain classification to recognize the new UI modules.
5. Regenerate the symbol index.
6. Verify that `--check` passes.
7. Add a small regression test proving that newly created UI modules appear in the generated index.

The generated index should remain a navigation aid, not become an unreliable approximation of module dependencies.

---

# 9\. My proposed implementation boundaries and stop conditions

I would organize the actual work like this\:

| Phase | Scope | Exit condition |
|--------|--------|--------|
| A | `ui/theme_utils.py`, `ui/geometry.py` | Existing imports and geometry tests remain compatible |
| B | `ui/dialogs/common.py`, `ui/dialogs/project_diff.py` | Modal behavior, grabs, and facade imports remain compatible |
| C | `ui/widgets.py`, ToolTip dependency injection | T-08a tests and tooltip lifecycle behavior remain intact |
| D | Evaluate All Script and Search controller boundaries | Explicit dependencies, no circular imports |
| E | Consider MTL controller and persistence service | Only when the domain interfaces are sufficiently stable |

I would not commit to Phase D or E in the original DEF-10 charter.

They should be separately evaluated after the first migrations.

### Acceptance checks for each extraction

Every extraction should meet these conditions\:

- No intended behavior change.
- Existing `misora.*` public imports still work.
- Every legacy monkeypatch seam either remains functional or has an explicitly approved test migration.
- No new circular imports.
- Both supported application import/launch routes work.
- No Tk root is constructed at module import.
- No worker thread calls Tk.
- The symbol index includes the extracted module.
- Relevant focused tests pass.
- The existing targeted regression gate remains unchanged.
- Windows UI lifecycle testing is not weakened to obtain a green result.

I would also add one specific test: a compatibility-contract test that deliberately patches `misora.CONFIG_PATH`, `misora.load_bundle_story`, and `misora._get_work_area`, then verifies that the corresponding extracted code observes those replacements.

That test protects against the most subtle migration regression.

---

# 10\. Final architectural decision

## Recommended decision: Partial Strangler Fig

**Proceed with a limited DEF-10 Phase A/B, subject to the required architecture charter and Project Lead authorization.**

Extract pure utilities and one standalone dialog. Keep `MisoraApp`, its persistence workflows, and most domain-heavy dialogs in the monolith for now.

Preserve the facade, but introduce an explicit compatibility strategy rather than assuming re-exports preserve monkeypatch semantics.

Revisit controller extraction after the first migration and T-08 design work.

---

**Do not make a complete decomposition a prerequisite for T-08.**

My preferred long-term design is\:

- `core/` owns the story model, serialization, bundle I/O, search engine, and other application-independent operations.
- `ui/` owns Tk widgets, views, and UI controllers.
- Application services coordinate document and persistence workflows.
- `MisoraApp` gradually becomes the composition root rather than the implementation location for every feature.
- `misora.py` remains a compatibility facade for as long as existing consumers need it.

One final project-management point: the current [github.com](https://github.com/ImaterialC/Misora-Editor/blob/84da761cd5133a89e82fb72224a1e01f6ea15b60/docs/project/DECISIONS.md?utm_source=chatgpt.com) explicitly leaves DEF-10 deferred and requires a new architecture charter. This review provides a recommended design direction, but it does not replace that authorization.

### Review limitations

I inspected the pinned repository metadata, project guidance, architecture index, generator, reference split index, relevant source slices, and selected regression tests. I did not load all 26,000 lines into the review, exhaustively trace every cross-module reference, or execute the Windows test suite. Consequently, the candidate cuts above are architectural recommendations, not a claim that every dependency of every proposed extraction has already been verified.

**My strongest recommendation\:** make the first extraction small enough that it can be reviewed as a pure structural change. The most important deliverable should not be the number of lines removed from `misora.py`; it should be a repeatable method for separating code without losing the behavior and testing contracts that made the stabilization campaign successful.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)