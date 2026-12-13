## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:12:00Z
- Candidate: 5d1a66df499c9f2921c1ade7181d100b20c3bd6f
- Effort: medium
- Lenses: plan
- Lines: 10
- Digest: 5eb6d3e7392fdf8a

1. **P2, §1 lines 80 and 90.** The new refusal rule and the required test suite demand opposite results for the same command. **Path:** An author runs a light render against an unmarked folder containing a copied light inventory and matching PNGs. **Evidence:** traced. `tests/test_render.py:663` requires success. Lines 582, 605, 619 and 644 also require ordinary renders to accept unmarked legacy previews. Change those first calls to require a nonzero exit, a diagnostic naming `--adopt-preview`, and unchanged files, ownership mark and cache. Then pass the flag explicitly for the upgrade cases and verify the conversion count and the next ordinary run. Otherwise a correct refusal fails the checkpoint.
2. **P2, §1 lines 67, 76 and 84.** The prescribed system palette call can read a different contract from the one the renderer validated. **Path:** A contract pull changes theme tokens while an author renders system icons. **Evidence:** traced. `tools/render.py:151` loads the pinned contract and `tools/render.py:177` passes its tokens to `palette.transform`. The prescribed `palette.resolve` at `tools/palette.py:378` has no tokens parameter, so token resolution reads `contract/os.json` again at `tools/palette.py:308`. Specify one palette API that takes the loaded tokens for the whole render. Test a token change during conversion and require either output from one consistent pin or refusal with the previous output intact.
3. **P2, §1 lines 76 and 84.** Dark is a supported theme with no successful dark-render acceptance test. **Path:** An author runs `python3 tools/render.py --theme dark --out build/dark`. **Evidence:** traced. `tests/test_render.py:136` renders contrast. Its change to a dark token at line 143 exercises contrast fallback. The dark invocation at line 167 tests refusal at the canonical destination. Add a successful dark preview with distinct light and dark values, assert the actual dark pixels, and verify the canonical light output stays unchanged. Mapping dark to light would pass the stated checks.
4. **P2, §1 lines 80 and 82.** The refusal and adoption workflow has contradictory user instructions. **Path:** An author follows the README to restore a missing PNG in an old preview. **Evidence:** traced. `README.md:63` says an ordinary render can verify an unmarked preview and restore missing exports. Line 80 now requires that command to refuse before writing. Explicitly replace that instruction and distinguish the two recovery choices in the diagnostic: adopt the author’s verified legacy preview, or choose a fresh destination for a comparison.
5. **P3, §1 line 90.** The canonical checkpoint misses extra untracked output. **Evidence:** traced. `git diff --exit-code icons/color` ignores newly created untracked files. The exact file-set comparison at `tests/test_render.py:56` uses `--out empty`, so it cannot catch a cache or ownership sidecar written only to the default pack. Compare the canonical directory’s complete file set and bytes before and after the default invocation.

LENS plan: findings  
HIGHEST: P2  
PLAN: gaps  
OVERALL: needs-attention

- Planned: verify refusals and explicit one-time adoption in c9b729f
- Planned: pass loaded tokens throughout and test concurrent changes in c9b729f
- Planned: verify dark pixels in isolation in c9b729f
- Planned: document both recovery paths in c9b729f
- Planned: compare canonical file set and bytes in c9b729f

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:19:05Z
- Candidate: 256c8e0ae0996a49b6b7ad45e14b3640e58b717a
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 34
- Digest: 5ee6508d4f185872

## Adversarial: needs-attention

1. **P2** `tools/render.py:420` allows an ordinary render to overwrite a preview after its ownership mark has been removed. **Path:** A restore or another process removes the mark while a managed preview is rendering. **Evidence:** traced. Ownership is checked once at line 297. The publication check compares a snapshot that omits the output directory itself and all extended attributes (`tools/render.py:196`). To reproduce, remove `PREVIEW_MARK` from the live directory after the first conversion. The snapshots still match, so line 426 exchanges the directories and installs a newly marked preview without explicit adoption.

## Integration: needs-attention

2. **P2** `tools/render.py:57` accepts preview destinations that the contract loader recursively deletes. **Path:** An author selects `--out contract.tmp`, or a directory beneath it, for a comparison. **Evidence:** ran `render.destination('contract.tmp', 'dark')` against the candidate and observed that it returned `contract.tmp`. Traced the destructive operation: `render_locked()` calls `inventory()` before inspecting preview ownership (`tools/render.py:291`), and its `contract.load()` calls recovery, which removes `contract.tmp`, `contract.prev` and `contract.old` (`tools/contract.py:92`). An existing unmarked comparison in one of these directories can therefore be deleted before the promised refusal. Even with a fresh destination, post-publication verification calls recovery again and removes the newly published preview.

## Source-defect: needs-attention

3. **P2** `tools/render.py:305` misses mid-render token edits when the edited value does not affect the selected theme. **Path:** A contract update changes the dark `accent` token during a light render. Section 1 explicitly requires refusal on a mid-render token edit at `todo/02-engine/TODO-01-icon-engine.md:82`. **Evidence:** ran `inventory('light')` twice against the candidate drawings with an in-memory contract, changing `tokens.values.accent.dark` between calls. The two inventories compared equal across all 128 families. That equality is the publication guard, so this edit passes. The regression at `tests/test_render.py:411` changes the active light value and misses this case.

## Consistency: needs-attention

4. **P2** `tools/render.py:291` can write to a fresh checkout before refusing an unmarked inventory, contrary to the no-write rule at `todo/02-engine/TODO-01-icon-engine.md:80`. **Path:** An author copies an old preview into a fresh clone and tries an ordinary render before any contract command has run. **Evidence:** traced. `inventory()` loads the contract at `tools/render.py:151`. Its lock acquisition creates `build/` and opens `build/contract.lock` with `a+` at `tools/contract.py:66`. The preview refusal comes later at `tools/render.py:297`. Reproduce with a valid pin, an unmarked preview and no `build/` directory. The command exits nonzero but leaves the lock file behind. The test fixture pre-creates that exact file at `tests/test_render.py:89`.

## Quality: needs-attention

5. **P3** `tests/test_render.py:125` checks how many families a shared palette edit rebuilds but does not establish which families they were. The converter log records only sizes at line 100, and the pixel assertion checks only `a`. A regression that rebuilds `a` and unrelated `c` while leaving `b` stale produces the expected counter and passes the pixel check. Compare the bytes or pixels of both dependent families and the unaffected family immediately after the shared edit.

## Optimization: needs-attention

6. **P3** `tools/render.py:111` reads the entire converter a second time to inspect its four-byte ELF signature. This runs even on a warm no-op. On this checkout, `/usr/bin/rsvg-convert` measured 6,317,336 bytes, all of which line 109 had just read for the required digest. Checking the prefix of the already-read bytes removes one full executable read and allocation per invocation while preserving the same cache key.

The review used read-only probes and source tracing. The pytest suite was not run because it writes fixture files.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: findings  
HIGHEST: P2  
OVERALL: needs-attention

## Writer note: round 1

All six findings accepted. Seven failing cases reproduced changes to the inactive token, ownership removal, four reserved destinations and lock creation before refusal. The executable read counter also failed before the fix. The focused rerun passed all twelve cases including nested previews and incremental rebuilds. Directory snapshots now include ownership marks across publication. The destination check shares the contract module’s path definitions, and ownership is verified before loading the contract. Input validation compares the entire token object without adding unused tokens to family cache keys. The incremental test checks both changed families and the unchanged third family at all sizes. The converter hash and signature use a single read.

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:23:54Z
- Candidate: 36de1f31df7702e6864886f9cd7bc63f51e1fa74
- Effort: low
- Lenses: plan-delivery, record
- Lines: 28
- Digest: 137266219d4212a1

## Part 1. Completeness

1. `present` Nine-size rendering, native overrides and byte-exact reproduction. `tests/test_render.py:40` exercises the historical seed and current inventory from an empty destination, compares every PNG and the fingerprint list, and checks all canonical file names and bytes around the default command.
2. `present` CLI defaults, output containment and diagnostics. `tools/render.py:53` enforces destination restrictions. `tools/render.py:465` defines the commands, light default and missing-converter installation guidance. `tests/test_render.py:162` exercises refusal paths. The section declares `Surface: no`.
3. `present` Palette resolution and theme isolation. `tools/render.py:175` selects the native drawing and applies the loaded tokens and paint rules. `tests/test_render.py:140` checks actual dark and contrast pixels and preservation of the light pack. `tests/test_render.py:406` covers token edits during conversion.
4. `present` Incremental builds and repair for managed outputs. `tests/test_render.py:115` checks converter calls, both families affected by a shared palette edit, the unaffected family, native-source edits and damaged exports. `tests/test_render.py:196` covers recovery and pruning.
5. `present` Ownership, explicit adoption and subsequent managed updates. `tools/render.py:231` refuses unmarked inventories on ordinary runs and verifies surviving exports on adoption. `tests/test_render.py:613`, `:702`, `:721` and `:736` cover ownership, copied comparisons, reused paths and hand edits.
6. `missing-in-scope` **P2. An intact preview from the original renderer rebuilds every family on adoption.** Path: an author adopts a preview and cache produced by `e3d28d5` using the documented, dynamically linked `rsvg-convert`, with unchanged sources and converter. Evidence: traced. `e3d28d5:tools/render.py:158` hashed only the executable. The candidate also hashes linked libraries at `tools/render.py:110`. The resulting family key differs at `tools/render.py:325`, triggering nine conversions per family at `tools/render.py:330`. This misses the explicit warm-upgrade condition at `todo/02-engine/TODO-01-icon-engine.md:80`.
7. `present` Staging, failure recovery, process lifetime and cache persistence. `tools/render.py:409` stages and verifies outputs around publication and rolls back on verification failure. `tools/render.py:352` saves the disposable cache last. `tests/test_render.py:214`, `:295`, `:334` and `:448` cover timeout, late failure, cancellation and publication races.
8. `present` Authoring instructions and section boundaries. `README.md:57`, `docs/icons.md:258` and `AGENTS.md:14` document the renderer and its ownership. The open commit and implementation-order boxes are reserved for stamping.
9. `missing-in-scope` **P2. The warm-upgrade test does not exercise the historical cache format.** Path: a maintainer relies on the green migration test to mark intact upgrades warm. Evidence: traced. `tests/test_render.py:616` builds the cache with the candidate, and `tests/test_render.py:618` removes only the ownership mark. The converter fixture at `tests/test_render.py:94` is also a script, so it skips the ELF library-hashing branch at `tools/render.py:116`. The zero-call assertion therefore passes while the original producer’s cache takes the cold path. The supplied 55-test result was not rerun in this read-only review.

## Part 2. Excellence

The direct alternative for this migration is rerunning the original Brand renderer against its own intact preview. Its persisted key matches on unchanged inputs, so `e3d28d5:tools/render.py:168` skips conversion.

1. `in-scope` **P2. Adoption loses the alternative’s zero-conversion behavior on an unchanged original preview.** Target: one explicit adoption command, zero converter calls for an intact preview, and exactly nine calls per affected family for a partial preview. Preserve the candidate’s ownership verification and linked-library invalidation. Path and traced evidence are in Part 1, item 6.

## Gap list

1. `missing-in-scope` P2. Adopting an intact preview from `e3d28d5` with the standard ELF converter invalidates every family’s cache key.
2. `missing-in-scope` P2. The migration fixture generates a current cache with a script converter, leaving the historical warm-upgrade claim unverified.
3. `in-scope` P2. Match the original renderer’s zero converter calls on an intact upgrade and limit partial repairs to affected families.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
COMPLETION: gaps

## Writer note: renderer verification

Reproduction with the original e3d28d5 producer and the installed ELF converter rendered 27 PNGs on both intact and partial adoption. The fix accepts the historical executable-only key solely during explicit verified adoption with matching complete output hashes and exports newer than the current linked libraries. The old format has no dependency hashes, so older or ambiguous timestamps cost a conservative family rebuild. Subsequent runs require the full library fingerprint. The real migration tests now measure 0, 9 and 27 conversions for intact, partial and pre-library exports respectively, with zero on every warm repeat. Reversing this compatibility path costs one cold upgrade.

- Implemented: migrate intact original ELF caches in 5999644
- Implemented: exercise the historical producer with the real converter in 5999644
- Implemented: retain warm families and rebuild incomplete or older exports in 5999644

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:27:47Z
- Candidate: 9c1f7176260b03a2e86eae6f7ea33890a318bf5f
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 14
- Digest: 8e62cd0532820423

1. **Open, P2.** An intact preview can still rebuild every family with identical renderer inputs. **Path:** A package reinstall replaces a linked library with byte-identical contents after the preview was rendered. **Evidence:** Traced. `tools/render.py:124` uses the library’s change time, which advances on replacement. `tools/render.py:339` requires every PNG to be newer, and `tools/render.py:341` rebuilds the family otherwise. The writer records this fallback at `docs/reviews/02-engine/D02-T01-s1.md:118` and claims implementation at `docs/reviews/02-engine/D02-T01-s1.md:120`. The unchanged contract at `todo/02-engine/TODO-01-icon-engine.md:80` still requires intact upgrades to stay warm.
2. **Closed.** `tests/test_render.py:815` checks that the installed converter is ELF. `tests/test_render.py:820` runs the historical producer to create the preview and cache. `tests/test_render.py:830` then exercises explicit adoption, checks the conversion count and output bytes, and verifies a warm ordinary repeat. This supports the implementation record at `docs/reviews/02-engine/D02-T01-s1.md:121`.
3. **Open, P2.** The repair meets the zero- and nine-conversion targets for freshly generated previews, but it can accept stale PNGs as current. **Path:** An author restores a legacy preview and its cache after a rendering-library update using a copy that gives the PNGs fresh modification times. **Evidence:** Traced. The snapshot records each copy’s modification time at `tools/render.py:221`. Its bytes still match the historical cache at `tools/render.py:339`, and its fresh timestamp passes `tools/render.py:340`. `tools/render.py:350` then records those old bytes under the **current** library fingerprint, so ordinary runs continue to skip them. This leaves the linked-library invalidation obligation at `docs/reviews/02-engine/D02-T01-s1.md:103` open despite the implementation line at `docs/reviews/02-engine/D02-T01-s1.md:122`.

**New finding, P2.** Adoption can exit with an unhandled `KeyError` during a concurrent restore. **Path:** A sync process restores a missing listed PNG after the initial snapshot but before the family hashes are read. **Evidence:** Traced. `tools/render.py:307` takes the snapshot while the path is absent. `tools/render.py:333` can then see a complete family matching the historical cache. `tools/render.py:340` indexes the missing snapshot entry directly, so adoption aborts before it can issue the concurrent-change diagnostic.

The section text is identical at both candidates. The 58-test pass is the supplied gate result. I did not rerun the file-writing suite during this read-only review.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
RECONCILIATION: gaps
