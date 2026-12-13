## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T00:37:41Z
- Candidate: d2fa798642055f907bcc49207d1275f9fe8cfaac
- Effort: medium
- Lenses: plan
- Lines: 13
- Digest: 32a1c7a16b368287

1. **P1. §4 lines 175, 178 and 183 test only light resolution.** A resolver that always selects `light` passes every stated reversal check and gives high-contrast users the wrong colours. **Path:** resolving the 16 px File Explorer drawing for contrast. **Evidence:** traced `icons/src/file_explorer.16.svg:6` to `palette.json:4`. Its `accent.amber` paint must change from `#FFE79A` to `#FFFFFF`. Require exact output for all three theme selections, using a fixture with distinct values to exercise dark selection as well. Check stdout and `--out`, and require an unsupported theme to fail.
2. **P1. §4 lines 172, 174 and 183 do not prove the migrated paints name the correct roles.** The grep accepts any replacement without a six-digit hex, and the round trip accepts any encoding that the paired resolver can undo. Both pass if the tools use a private marker instead of `palette:<entry>`. **Path:** the migration writes all 267 source files that pack tools will read. **Evidence:** traced `tools/palette.py:106` and `tools/palette.py:127`. The pinned SVG attributes and the unique light values already provide an independent expected role for each paint. Compare each stored attribute with that exact role at the corresponding baseline element. Include `none`, `url(#id)` and a hex-looking comment or ID in the fixture so the test also detects changes outside paint attributes.
3. **P1. §4 lines 174, 175 and 181 leave failed writes unproved.** Refusing an unknown name before replacement does not protect an existing file if a direct write truncates it and then fails. The checkpoint also never exercises the unknown-name refusal through `resolve`. **Path:** an artist migrates an SVG in place or resolves over an existing `--out` file when the disk fills. **Evidence:** traced the two write paths at `todo/01-pack/TODO-01-contract-and-pack.md:174` and `:175`. The repository already stages output beside its destination before replacement at `tools/shortcut_quality.py:91`. Require that behavior for both commands. Test an unknown paint, an unknown role after a valid role, and a failed write. Assert nonzero status, a diagnostic identifying the input, unchanged destination bytes and no partial SVG on stdout.
4. **P1. §4 line 181 omits the staged palette from the commit-hook contract.** Resolving a staged SVG against the working-tree palette can approve a role whose definition will be absent from the commit. A palette-only commit can also change the meaning of an untouched drawing. **Path:** an artist stages a drawing and leaves its new palette role unstaged, or stages removal of a role still in use. **Evidence:** traced `.githooks/pre-commit:7` to `tools/check_icons.py:515`, where the checker reads SVGs from the index and discovers changes under the icon directory. Require the staged check to resolve against the indexed `palette.json` and recheck affected drawings on a staged palette change. Test both cases with the index and working tree deliberately different.
5. **P2. §4 line 181 requires fingerprint regeneration before its owning tool exists.** **Path:** the first migration changes 263 system SVG digests, so the family checker rejects the stored fingerprints before comparing rendered pixels. **Evidence:** traced `tools/icon_quality.py:76` and `AGENTS.md:14`. The latter requires regeneration with the renders. The writer is assigned to the later `todo/02-engine/TODO-01-icon-engine.md:55`, whose renderer already depends on §4’s resolver at line 63. Give the resolver, render verification and fingerprint write a buildable order. Verify the digests of the stored named sources and compare the committed PNG and ICO **bytes** with the pin. The pixel comparison at `tools/icon_quality.py:85` also accepts re-encoded PNGs.
6. **P2. §4 lines 181 and 183 allow the identity checks to pass without exercising the wordmarks or rebuilding shortcuts.** **Path:** opening either wordmark HTML loads `../logo.svg` directly, and rebuilding a shortcut passes its SVG to `rsvg-convert`. **Evidence:** traced `identity/src/wordmark-light-bg.html:3`, `identity/src/wordmark-dark-bg.html:3` and `tools/shortcut_quality.py:83`. Browser-to-PNG comparison runs in `tools/os_identity_quality.py:275`, while shortcut source and badge replay is conditional on `--render` at `tools/shortcut_quality.py:185`. Require both actual HTML files to render to their baseline pixels, rebuild the ICos from migrated sources and compare their bytes, and exercise the pinned badge comparison. Refresh source-digest records from the stored named files.
7. **P2. §4 line 181 leaves the documented authoring path pointing at a renderer that cannot consume the migrated sources.** **Path:** an artist follows “Adding or changing an icon” after the migration. **Evidence:** traced `docs/icons.md:256`, which sends the edited SVG to the OS conversion workflow, and `AGENTS.md:14`, which says that converter writes only the OS tree. Update the authoring instructions with the supported input, theme, output and verification commands. Exercise that documented path on a migrated drawing.
8. **P3. §4 line 176 assigns wallpaper migration to a generator that no longer owns the shipped files.** The governing design at `docs/specs/2026-11-25-brand-split-design.md:96` records that the seeded Silk SVGs were removed. Delete the wallpaper-generator instruction and keep the direct-migration refusal and named deferral for `icons/src/recycle_bin_full.svg`. Test the refusal against that real file and verify its bytes remain unchanged.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: verify every theme, output path and unsupported theme in 5eaef1d
- Planned: independently check exact named paints and unrelated XML in 5eaef1d
- Planned: exercise atomic replacement and failed writes in 5eaef1d
- Planned: resolve from the staged palette including palette-only edits in 5eaef1d
- Planned: regenerate raw source hashes after pixel verification and check unchanged exports in 5eaef1d
- Planned: replay the wordmarks, badges and shortcut rebuilds in 5eaef1d
- Planned: document and exercise the supported authoring path in 5eaef1d
- Planned: remove the retired wallpaper instruction and preserve the generator boundary in 5eaef1d

## Writer note: reversal and fingerprints

The interim migration used the existing icon quality renderer and the pinned light inputs. For all 263 changed system files the resolved digest matched the previous source fingerprint. All 880 renders passed before saving the regenerated raw source hashes. The inspection CSVs retain the resolved input digests. The operating system receives ordinary SVG. The standalone HTML embeds that same light drawing and its template is compared with the pinned OS HTML. Replace the two data URIs with the original relative reference when reversing the migration. Keep all PNG and ICO files. The generated main Recycle Bin stays byte-identical until D02 T01 §2.

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T00:47:52Z
- Candidate: 39fc5f3aace3738e623c47dbf0f74093271696ed
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 33
- Digest: cdeb1f584752ee27

### adversarial: needs-attention

1. **P1** `tools/palette.py:332` allows a malformed role name to corrupt an SVG during in-place migration. `migrate` inserts the name directly into an XML attribute without applying the role-name validation at `tools/palette.py:141`. **Path:** An artist edits `palette.json`, then runs the documented in-place migration. **Evidence:** ran `migrate(b'<svg fill="#FFFFFF"/>', roles)` after renaming `paper.white` to `paper"&.white` in memory. It returned `b'<svg fill="palette:paper"&.white"/>'`. The CLI passes those malformed bytes to `save` at `tools/palette.py:389`, replacing the valid source.

### integration: needs-attention

2. **P1** `tools/check_icons.py:600` misses identity drawings when checking a staged palette change. **Path:** An artist removes or renames `boot.tcg.fill` in `palette.json` while the committed shortcut still uses it at `identity/shortcuts/boot-tcg.svg:19`. The pre-commit hook checks the system icon directory and accepts the broken reference. **Evidence:** ran the resolver with `boot.tcg.fill` removed in memory. All 264 system drawings resolved, then the real `boot-tcg.svg` failed with `unknown paint palette:boot.tcg.fill`. The staged scan at `tools/check_icons.py:598` never visits `identity/shortcuts`.
3. **P1** `tools/os_identity_quality.py:277` omits the palette from the portable identity check. **Path:** A palette-only edit changes a logo light colour. The logo’s rendered pixels change while its raw SVG, the embedded wordmarks and the stored PNGs retain their old hashes. **Evidence:** traced `python3 tools/os_identity_quality.py --check` through `tools/os_identity_quality.py:372` and `:380`. It hashes the raw files and measures the stored PNGs. Only `--render` reaches the resolved logo comparison at `:299`. The ordinary check therefore accepts stale identity assets.

### source-defect: needs-attention

4. **P1** `tools/palette.py:302` lets an unmapped literal paint pass through `resolve`, despite the explicit refusal requirement at `todo/01-pack/TODO-01-contract-and-pack.md:181`. **Path:** An artist leaves a literal fallback in a hand-authored drawing and exports the contrast theme. The fallback keeps its original colour and the command reports success. **Evidence:** ran `resolve(b'<svg fill="url(#x) #012345"/>', "contrast", roles)` with the committed palette. It returned the input unchanged. A direct `fill="#012345"` also passed. The generated Recycle Bin exception does not require accepting unknown paints in every drawing.

### consistency: needs-attention

5. **P2** `tools/check_icons.py:616` breaks package invocation by importing `palette` as a top-level module. **Path:** A developer runs the checker from the repository root using Python’s module entry point. **Evidence:** ran `python3 -B -m tools.check_icons`. It exited with `ModuleNotFoundError: No module named 'palette'` on the first named drawing. The same import occurs in `render` at `tools/check_icons.py:536`. The sibling helper at `tools/os_identity_quality.py:93` handles both invocation forms.

### quality: needs-attention

6. **P2** `tests/test_migrate.py:114` makes the one-time migration proof a permanent freeze on editable artwork. **Path:** An artist follows `docs/icons.md:256` and changes a path in a system icon, or the scheduled generator step updates the full Recycle Bin. Both changes break the documented test command even when resolution and rendering are correct. **Evidence:** traced the test reading today’s working file at `:114`, requiring the generated source to equal the old seed at `:117`, and requiring every resolved hand-authored drawing to equal that seed at `:132`. The same issue affects regenerated exports at `:197`. The historical proof needs a pinned migration candidate so subsequent edits can be tested against their own sources.

### optimization: needs-attention

7. **P3** `tools/icon_quality.py:87` rereads and reparses the 185,552-byte palette for each measured size. The family loop at `tools/icon_quality.py:384` and `:389` can reuse one role map throughout the command. **Evidence:** timed 100 resolutions of the committed `terminal.16.svg`. Default palette loading took 0.170 seconds, compared with 0.017 seconds when passing the already-loaded roles. This measures resolution alone.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: findings  
HIGHEST: P1  
OVERALL: needs-attention

## Writer note: round repairs

Confirmed the seven findings. The migration and resolver validate role names before XML output. Only a generator-marked input can use the seed literals, which must be mapped. The staged checker now covers identity assets, and the portable logo record includes the light rendering input. Both script and package entry points load the same palette code. The one-time byte comparison uses the named sources and exports at 39fc5f3 against 15ee410. A separate working-tree test resolves all three themes and checks light reversibility against current drawings. The system quality command shares a single loaded palette across sizes.

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T00:52:54Z
- Candidate: 77d7fd2813eed4cbddf9e49cae8502f29dd8e781
- Effort: low
- Lenses: plan-delivery, record
- Lines: 27
- Digest: 1ebd86a77194f994

## Part 1. Completeness

1. **present**. All 267 hand-authored drawings have a reversal proof. `tests/test_migrate.py:114` independently compares each stored paint with the role selected by its baseline light value, checks the paths and compares the resolved bytes. I also resolved all 268 candidate SVGs, including the generated Recycle Bin, in all three themes. Every light result matched `15ee410` byte for byte.
2. **present**. The generated Recycle Bin remains unchanged and direct migration is refused. `tests/test_migrate.py:57` exercises the real generated input, and `tests/test_migrate.py:124` checks its pinned bytes. D02 T01 §2 owns its conversion.
3. **present**. The CLI supports stdout and file output, rejects unsupported themes and preserves unrelated XML, including opacity. `tests/test_migrate.py:15` supplies the fixture and `tests/test_migrate.py:30` checks exact output bytes.
4. **present**. Both file-writing commands use same-directory temporary output and atomic replacement. Invalid-input tests check diagnostics, empty stdout and preservation of existing files. `tools/palette.py:357`, `tools/palette.py:397`, `tests/test_migrate.py:61`.
5. **present**. Staged palette checks cover system and identity references. Raw source fingerprints and pinned exports have regression coverage. `tests/test_migrate.py:145`, `tests/test_migrate.py:199`. My baseline-to-candidate Git comparison found no changed PNG or ICO, and all three shortcut ICOs rebuilt byte-identically in memory.
6. **present**. The authoring commands are documented at `docs/icons.md:256`. The candidate commit records 17 migration tests, 880 system renders and 62 identity views. `docs/reviews/01-pack/D01-T01-s4.md:36` records the order of render verification and fingerprint regeneration.
7. **missing-in-scope, P2**. Dark selection lacks a discriminating test through the CLI. **Path:** An author exports a dark SVG after assigning a distinct dark value to a role. **Evidence:** ran a comparison of all 315 committed roles and found zero light/dark differences. `tests/test_migrate.py:37` therefore expects the same bytes for both CLI selections. The distinct dark fixture at line 46 calls `pal.resolve` directly. Changing the CLI dispatch at `tools/palette.py:399` to select light for a dark request would pass both checks.
8. **missing-in-scope, P2**. The failed-write test stops short of the two command boundaries required by the corrected plan. **Path:** An artist migrates in place or exports over an existing file when the destination cannot be replaced. **Evidence:** traced `tests/test_migrate.py:77`. It calls `pal.save` directly and expects an exception. The CLI tests at line 61 fail during input validation, before saving. Neither test detects a command bypassing the atomic writer or losing its failure diagnostic. The implementation currently uses the shared writer.

## Part 2. Excellence

The strongest reproducibility alternative here is the pinned literal-SVG pack at `15ee410`. It provides exact light artwork and a direct byte-comparison oracle. The candidate meets that baseline and adds named theme selection. Two proof gaps remain under the requested delivery and record lenses.

1. **in-scope, P2**. Give dark export the same exact-byte evidence as light export at the user-facing command. Target one role with three distinct values and exact stdout and `--out` bytes for each selection.
2. **in-scope, P2**. Verify recovery where an author observes it. Target one forced replacement failure through each command, checking nonzero exit, an input-identifying diagnostic, empty stdout, unchanged destination bytes and no temporary file left behind.

## Consolidated gaps

1. `missing-in-scope` / `in-scope`, **P2**. Dark CLI dispatch can select light and still pass the recorded checks. Target exact three-theme CLI output using a distinct dark fixture. `tests/test_migrate.py:37`.
2. `missing-in-scope` / `in-scope`, **P2**. Failed replacement is verified only at the shared writer. Target both commands and their observable failure results. `tests/test_migrate.py:77`.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
COMPLETION: gaps

- Implemented: exercise distinct light, dark and contrast bytes through the actual CLI on stdout and file paths in 0d320f5
- Implemented: force replacement failure at both command boundaries and verify diagnostics, zero stdout, original files and temporary cleanup in 0d320f5

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T00:54:27Z
- Candidate: 0d320f545b32a356fdba522334b24ac8f0d5ea94
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 11
- Digest: 1a080e9fbd0f1020

1. **open, P2**. The CLI test now catches a dark request dispatched as light, but the completion review expressly required one role with three distinct values at `docs/reviews/01-pack/D01-T01-s4.md:111`. **Path:** An author exports a role whose contrast value differs from its light and dark values. **Evidence:** Traced `tests/test_migrate.py:38` and `tests/test_migrate.py:39`. `paper.white` shares its light and contrast value, and `terminal.prompt` shares its light and dark value. The three complete SVGs differ, so the writer’s claim at `docs/reviews/01-pack/D01-T01-s4.md:124` is accurate. However, a resolver that always uses light for `paper.white` in contrast mode still passes both output checks at `tests/test_migrate.py:60` and `tests/test_migrate.py:62`. Give `paper.white` a third distinct value and assert it in the contrast bytes.
2. **closed**. The writer’s entry at `docs/reviews/01-pack/D01-T01-s4.md:125` matches the repair. Both `migrate` in place and `resolve --out` reach the command entry point with replacement forced to fail at `tests/test_migrate.py:106` and `tests/test_migrate.py:121`. The assertions at `tests/test_migrate.py:124` verify the input-identifying failure, empty stdout, unchanged file bytes and absence of temporary files. The string passed to `sys.exit` at `tools/palette.py:409` supplies the diagnostic and nonzero process status.

The repair leaves the section contract unchanged. I found no new regression or weakened test. I traced the candidate against the supplied gate results without rerunning file-writing tests.

LENS adversarial: clean  
LENS integration: clean  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

- Implemented: give each role three distinct values and compare complete outputs on both CLI paths in 2e12779

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T00:55:59Z
- Candidate: 2e12779e5b441a3704d62f755961083c563c4bc1
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 11
- Digest: 324023ce873a7c9f

1. **closed**. The three-theme CLI test now catches the exact regression the earlier reconciliation identified. `paper.white` resolves to `#FFFFFF` for light, `#123456` for dark and `#FEDCBA` for contrast. Selecting light for that role in contrast mode fails the complete-byte comparison on both stdout and `--out`. The fixture and assertions are at `tests/test_migrate.py:38`, `tests/test_migrate.py:54`, `tests/test_migrate.py:64` and `tests/test_migrate.py:66`. The writer recorded the original repair at `docs/reviews/01-pack/D01-T01-s4.md:124` and the latest correction in the working findings file at `docs/reviews/01-pack/D01-T01-s4.md:149`.
2. **closed**. The failed-replacement test exercises both in-place `migrate` and `resolve --out` through the command entry point. It forces `os.replace` to fail, checks the failure exit and input-identifying diagnostic, verifies empty stdout, and compares every remaining filename and its bytes with the pre-command snapshot. This detects destination damage and leaked temporary files. `tests/test_migrate.py:109`, `tests/test_migrate.py:124`, `tests/test_migrate.py:127`, `tests/test_migrate.py:130`, `tests/test_migrate.py:131`. The writer’s implementation record is at `docs/reviews/01-pack/D01-T01-s4.md:125`.

The full repair leaves the section contract at `todo/01-pack/TODO-01-contract-and-pack.md:183` unchanged. I found no new defect or weakened assertion. The supplied candidate gate reports 19 passing tests. I verified the diff and traced the assertions without rerunning the file-writing tests.

LENS adversarial: clean  
LENS integration: clean  
LENS plan-delivery: clean  
LENS record: clean  
HIGHEST: none  
RECONCILIATION: complete
