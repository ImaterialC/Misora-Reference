# PA-05b Production Defect Fix Report

- **Workspace:** `D:\Misora-Editor` (branch `feat/pa-05b-offline-mtl-plugins`, left uncommitted)
- **Command run:** `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_pa05b_headless_contract`
- **New `.pyc` files:** `0` (`-B` used; `core/mtl_plugins` has 0 `.pyc` files)

## Production Fixes Applied

1. **`core/mtl_plugins/atlas_plugin.py` (`translate`, lines 106–112)**
   - **Defect:** Non-alphabetic span skipping (`not _has_translatable_letters(core)`) ran before `_normalize_cp932_input()`, allowing emoji (e.g. `"😀"`) and other non-CP932 characters without letters to return unchanged instead of raising a `ValueError`.
   - **Fix:** Run `_normalize_cp932_input(tok)` (NUL check, CP932 compatibility mapping for `\u301c`/`\u2014`/`\u2212`, and strict `cp932` encode check) on every non-placeholder span before checking `_has_translatable_letters(norm_core)` and skipping punctuation/whitespace/digit-only spans from `TranslatePair`.

2. **`core/mtl_plugins/sugoi_plugin.py` (`translate`, lines 51–104)**
   - **Defect:** 2xx JSON error payloads (e.g. `{"error": "bad request"}`) were returned verbatim in the Sugoi branch (and returned `""` in the LibreTranslate branch). Non-translation JSON objects, lists, numbers, booleans, `null`, and malformed `{`/`[` payloads also fell through to returning raw text.
   - **Fix:**
     - LibreTranslate branch: reject `"error"` payloads and missing/non-string `"translatedText"`.
     - Sugoi branch: when the response parses as JSON, accept only `str` or a `dict` without an error payload containing a string `"translation"`, `"result"`, or `"translatedText"`; fail closed on `"error"` dicts, non-translation dicts, lists, numbers, booleans, `null`, and malformed JSON starting with `{` or `[`; preserve legitimate non-JSON plain-text Sugoi responses.

3. **`core/mtl_plugins/http_transport.py` (`_RejectRedirectHandler`, `validate_offline_loopback_url`, lines 44–133)**
   - **Defects exposed by `tests.test_pa05b_headless_contract`:**
     - `_RejectRedirectHandler` only overrode `redirect_request`, so a 3xx redirect without a `Location` header fell through to `HTTPDefaultErrorHandler` and raised `"Offline HTTP error 302"` instead of refusing redirects explicitly.
     - `validate_offline_loopback_url` called `urllib.parse.urlsplit()` before rejecting userinfo (`@`), IPv6 zone IDs (`%`), port `0`, DNS hostnames (`localhost`, `x.localhost`), and non-loopback IPs (`8.8.8.8`, `0.0.0.0`), violating DEC-25 ("validate loopback IP literals before parsing or I/O").
   - **Fix:**
     - Overrode `http_error_302` (aliased for `301`/`303`/`307`/`308`) in `_RejectRedirectHandler` to fail closed with the redirect refusal `ValueError`.
     - Validated scheme, authority, userinfo, `%`/zone IDs, bracketed IPv6/IPv4 host syntax, numeric port (rejecting port `0` and out-of-range/non-numeric ports), numeric IP literal, and loopback membership directly on the raw string before any `urlsplit` call.

4. **`misora.py` (imports, line 41)**
   - **Defect exposed by `tests.test_pa05b_headless_contract`:** `MisoraApp._migrate_legacy_localhost_url` called `urllib.parse.urlsplit` / `urlunsplit`, but `urllib.parse` was never imported in `misora.py`, causing `NameError` to be silently caught and returning the unmigrated `localhost` URL.
   - **Fix:** Added `import urllib.parse` to top-level imports in `misora.py`.

## Remaining Failures Inside `tests/test_pa05b_headless_contract.py` (Untouched)

Per boundary rules (`tests/*`, `docs/*`, `.github/*` not edited), 2 test-side failures remain for Chores Agent:

1. **`tests.test_pa05b_headless_contract.TestAtlasSupervisorAndAdapter.test_tier1_queued_cancel_does_not_kill_but_tier2_kills_generation`** (line 291):
   - Test calls `sup._cond.notify_all()` without acquiring `sup._cond` (`with sup._cond:`), raising `RuntimeError: cannot notify on un-acquired lock`.
2. **`tests.test_pa05b_headless_contract.TestGovernanceLocks.test_version_decision_spec_feature_and_ci_locks`** (line 403):
   - Test asserts `self.assertIn("single `tk.Tk()` root", spec)`, whereas `docs/specs/TECHNICAL_SPEC.md` line 9 states `Exactly one `tk.Tk()` root`.
