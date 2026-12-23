# D04 T02 §4: icon and banners for Iodine

## Plan self-check:

1. Each check fails on a broken build: a changed symbol, icon source or fact without a new picture, a missing card, a missing file of the icon set, and an icon that is the one of Fonts. The tests plant each.
2. A missing font, symbol or renderer stops the run before a file is replaced. `publish` of `tools/identity.py` replaces each file whole and puts the old ones back after a failure, and the record is written last, so a stopped run reads as stale.
3. The pictures went to main before the tool. The correction of 2026-12-23 says so, and the test of equal pictures on a second run ties them to the tool.
4. `tools/program_banners.py`, `tools/identity.py` and `rsvg-convert` were read and run at 9ce2e10. The styles come from the class names of the SDK drawings.
5. The paths under `identity/programs/iodine/` exist at 56f9265. `docs/program-banners.md` names rizonesoft/Iodine 2229485 and Impossible SDK b0392d9d.
6. No path of a picture changes. The facts of the four other programs and their pictures stay as they are, which `--check` proves.
7. A name that is a path, an unknown style, a symbol without a file and an empty list are refused and tested.
8. One writer in the main checkout, checked with git status before staging.
9. The tool runs on Linux and WSL with fonts of this repository. GitHub checks the record, which needs no browser.
10. Only tracked regular files of this repository are read. The symbols are drawings checked for elements that load or run anything.
11. Every item other than Commit has one action, a path, a Done when and a Cheaper substitute.
12. A failed or stopped render is mended by running the same command again. A message that was not sent shows in `helio` and is sent again.
13. The threat model names platform, writers, file objects, the origin of the input, stopped runs and a full disk.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T00:10:15Z
- Candidate: 9157966c310092eb8bf1571572e2be8e30a89d0b
- Effort: medium
- Lenses: plan
- Lines: 22
- Digest: 3b00bc9876306c49

1. **P1.** A renderer that reuses the shipped pictures can pass §4 lines 166, 167 and 172. Path: a maintainer changes an Iodine symbol or fact, then regenerates. The section tests that `--check` detects the change *before* regeneration, but never requires the changed input to change the right pixels. Evidence: traced `tools/program_banners.py:102` and `:163`. The record hashes inputs and outputs separately, so recording fresh input hashes beside old pictures can make the next check pass. Require a render into an empty destination that reproduces the approved set, then change a visible input, rerender, verify the corresponding visual change and run `--check` again.

2. **P1.** Fifteen card boxes can pass with missing, duplicated or mislabeled glyphs (§4 lines 165–167). Path: a README visitor or someone viewing the GitHub social preview sees a card with the wrong symbol, name or code point. Evidence: traced `docs/program-banners.md:13`, which promises all three per card, `tools/identity.py:146`, which counts boxes, and `tools/program_banners.py:119`, which checks ink anywhere inside each box. A card background and label can pass both checks with no glyph. Verify the fifteen distinct symbol, style, name and code-point mappings against the pinned source. Exercise the rendered contents of both banners and the social preview, including a missing glyph inside an otherwise intact card.

3. **P1.** The icon export has no exact size or frame acceptance test (§4 lines 164, 166, 167 and 172). Path: an Iodine consumer copies the ICO or selects a PNG for a small icon. A repeatable export can drop frames or use the detailed master at small sizes. Evidence: ran `git ls-tree -r --name-only 9157966 identity/programs/iodine/png` and inspected the candidate ICO with Pillow. The PNG sizes are 16, 20, 24, 32, 48, 64, 128 and 256 px. The ICO also contains 40 and 96 px. The existing size test at `tests/test_identity.py:35` opens only the promotional pictures. Require those exact PNGs and ICO frames, decode each independently and compare its pixels with the intended SVG render, using the small master through 64 px.

4. **P1.** The drift and recovery proof does not cover every delivered file (§4 lines 166, 167 and 172). Path: publication stops after replacing an icon file, or a consumer-facing PNG or ICO is later removed or overwritten. Evidence: traced `tools/program_banners.py:95` and `:107`. The inherited record covers promotional outputs only, and line 167 tests changes to inputs. Require both SVG masters, all fifteen symbol sources, the facts and every generated output in the check. Exercise a changed and a missing icon output, interrupt publication after an icon replacement, and verify that the ordinary retry restores the complete set while preserving the other programs. Also exercise disk-full or replacement failure, including failure writing the record after picture publication at `tools/program_banners.py:165`.

5. **P2.** The plan leaves the shared facts and renderer contract unresolved (§4 lines 166–167). Path: the normal CLI loads Iodine alongside the four existing programs. Evidence: traced `tools/program_banners.py:42`, `:48` and `:132`. Validation and rendering resolve icons under `icons/apps/`, the strip accepts six to nine pieces, and `tests/test_identity.py:108` requires exactly four programs. Specify how the identity-local master and fifteen symbol cards reach both validation and rendering. Test the exact five-program set, keep the existing four programs’ strip rules, and exercise both `program_banners.py iodine` and the ordinary all-program invocation.

6. **P2.** The threat model omits a live external input used on every banner render (§4 line 152). Path: Chromium fetches the pinned Plus Jakarta Sans font while rendering Iodine on Linux, WSL or CI. Evidence: traced `tools/identity.py:76`, `:107` and `:128`. The bytes come from `fonts.gstatic.com`, outside the listed repository, GitHub API and family pages. Include the font host and the downloaded bytes in the model. Require an unavailable font or digest mismatch to fail before publication and retain the prior set.

7. **P2.** The two page digests are compared against the wrong representation (§4 line 168). Path: the canvas and progress page publish resized previews. Evidence: traced `docs/program-banners.md:3` and `docs/quality/program-banners.md:24`. The repository banners are 2560 × 720, while the recorded page copies are 1440 × 405. Specify the expected transformation for each uploaded asset and compare each page’s read-back with that derivative of the candidate. A correct resized preview would fail a comparison against the original PNG bytes.

8. **P2.** A sent message can satisfy the handoff without giving Iodine an actionable adoption request (§4 lines 162 and 169). Path: Iodine’s session is stopped when Brand finishes, or the named commit is still local. Evidence: traced `AGENTS.md:18` and the working precedent at `todo/04-consumers/TODO-02-repository-pages.md:79`. Require the artwork commit to be reachable on `origin/main`, send `helio ask` to `impossible/iodine` with that commit and the asset paths, and verify the outbound **request** and recipient.

9. **P3.** The documented generator status will be stale (§4 lines 165–167). `docs/program-banners.md:5` explicitly says Iodine is absent from the facts and its pictures require a future tool. Update that sentence when the generator ships and verify the documented invocation against the committed Iodine set.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: gap 1, a render into an empty folder reproduces the pictures and a changed symbol changes its own card in 84d7a63c62a2
- Planned: gap 2, the fifteen symbols have a list of name, style, code point and digest, and a card without its symbol stops the run in 84d7a63c62a2
- Planned: gap 3, every PNG and ICO frame is compared with the drawing for its size in 84d7a63c62a2
- Planned: gap 4, the record covers the icon files, and a stopped or failed run is mended in 84d7a63c62a2
- Planned: gap 5, own icon, fifteen cards, five programs and both invocations are named in 84d7a63c62a2
- Planned: gap 6, the font host and its digest are in the threat model, so the section is planned again in 84d7a63c62a2
- Planned: gap 7, the scale of each page is named in 84d7a63c62a2
- Planned: gap 8, the message is a request that names a commit of origin/main in 84d7a63c62a2
- Planned: gap 9, the sentence on the next version of the tool goes when the tool ships in 84d7a63c62a2
