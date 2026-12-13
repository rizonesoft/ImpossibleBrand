# Icon and cursor release verification

The five commits in `3219659..31f4683` change 26 icon families and 31 cursor exports. The verification code at `8ee69c6` uses the same art. Compare `git diff 3219659 31f4683 -- pack/manifest.json`. Only SHA-256 values change, including variant hashes. All 348 entries retain their paths, names, themes, sizes and other metadata. The OS contract, aliases and defaults stay fixed.

## Reproduce the comparisons

Run the D06 T02 §14 checkpoint from a clean checkout. The guest replay needs make, cc and OS commit `35688c5f15258083c4db3c31109294e7f51b884b` in the checkout reported by `python3 tools/os_probe.py locate`. Set `paths.impossible_os` in the local Conclave config if discovery needs help. Use `--release` on each icon family to fail on unresolved repairs even when the inspection correctly describes the failure. The camera 20 px regression preserves the ordinary inspection result and rejects that same pending record for release.

Compare the two revisions side by side on #F3F3F3 and #202020. Extract the baseline with `git archive 3219659 icons cursors` into scratch. Use the basenames from `git diff --name-only 3219659 31f4683 -- icons/color/32` for the main drawings. The 32 px comparison shows how the edits read at the smallest main size. The family records below cover the remaining sizes through 256 px. At 16 and 24 px compare the five changed small exports and render their 24 px sources at 20 px with `icon_quality.measure`.

- [Applications](apps.md). Browser keeps its grid inside the rim at all three drawing sizes. Character Map joins both legs to the crossbar and File Recovery in the [system set](system-main.md) keeps the arrow continuous. These joins can be hard to distinguish at 32 px. Check the single paths at source as well.
- Chess and Sound Recorder sit centrally. Compare and Magnifier keep their highlights clear of the front page and plus. Mail follows the flap, Photos and Stillframe fill their lower corners, Rename keeps its stem within both bars and Solitaire opens the ace.
- Computer, Network and Network Computer contain their highlights. Settings System and Personalization follow the lower corners. Device Manager separates the pins and foot. File Image and Gallery stop the hills at their frames. Installer and File Package stop the seam at the carton. File PDF centres the lettering. Settings Network raises Wi-Fi, Settings Update joins the arrowheads and Voice Access curves its highlight. File Package, File PDF, Settings Network and Settings Update also change at [16](system-16.md), [20 and 24](system-24.md). At 20 px the arrow joins and Wi-Fi spacing are easier to see than the small seam adjustment.

## Cursor playback and placement

Decode the Xcursor image chunks in table order at 24, 32, 48, 64 and 96 px. Compare the changed stills to the same baseline on both grounds. The [Windows](windows-11.md) grip shares the closed-hand anchor and the fingertip meets the click point, the shortcut and menu clear the border and the prohibition slash meets the ring. The [Mac](mac.md) badge rims stay visible against dark grey and the two text notches align. Both sets keep Help's dot separate. Windows has ten changed still exports and three animated exports. Mac has thirteen and three respectively.

The archive test compares every exported frame to its numbered drawing. `test_loop_order_and_canvas` independently compares the rotating group with frame zero in 15 degree steps through the wrap and renders the sources with an extra four grid units on each side. Every progress frame requires at least 128 alpha at the decoded click point in both the padded source and the export. Moving the parent transform of all 24 Windows pointers together failed this check. Wait uses a centre anchor and rotation check, allowing its centre to be transparent. The progress arrow stays fixed while the badge rotates. Wait turns around the centre. Each loop takes 720 ms, with 24 steps instead of 12. Scratch changes to Windows progress frame 01 (move the tip from M1 1 to M2 2 or substitute frame 12) and a radius-two circle at (32,10) on alias each failed the test. All 710 padded drawings across the two themes fit. Each theme also passed 710 native views across both grounds.

The [Adwaita replay](linux.md) checks all 59 paths and 1,520 views. The two vertical hotspot edits affect copy and no-drop. Neither belongs to the eleven installed guest selections. The pinned guest still omits COPYING, tracked as 1797116345912989-447b6a.

## Archive recovery and consumer scope

Use a separate empty directory for each extraction. Never overlay a previous release onto the candidate. That leaves 48 extra animation sources beside the restored 12-frame schedules. Extract `git archive REF defaults.json design/wallpapers.json wallpapers cursors pack/manifest.json LICENSE icons identity contract pack/identity.json design/apps.json design/system-icons.json` for each revision below in turn. After each extraction build a dictionary from source path to manifest sha256 for cursor and wallpaper entries. Require 187 paths and compare each file's SHA-256 with its entry. Hash `json.dumps(mapping, sort_keys=True).encode()` with SHA-256.

1. Previous release `brand-2026.12.13.7` at `b2eefa4be9e224c2787146bf223f05e8518b89e3` gave `37ab8dd48f4cbc5f2d94f282a21846407874b53917fbd5f0049731ff1fa827d1`.
2. Candidate artwork `31f4683a828edcae759c7ed33604473de85a46be` gave `0454f4f240de60abfba6df3d2835fd38e88c1cc52b7ea8cc038d874097894b6a`. Exactly 31 hashes changed.
3. Extracting the previous release afresh restored the first digest and all 187 path and hash pairs.

Repeat the same dictionary comparison with all regular files, using relative POSIX paths and lowercase hex SHA-256 values. The first and restored archives matched exactly at 1,879 files and `50bb82afbaea0ece124ed8283b51d2ec53e3f013e41d4fa1aae6c1609145a519`. The candidate had 1,927 files and `afc2ad0f687a7105dd4de48a6726f5211bde0ba87061495a80e39c0c48a2359c`.

OS main `7d1f1aaeae8f55632ce612f8f8376cd51c97d32b` still plans the Brand importer in D08 T01 §12. No previous OS Brand pin was available. Icons are pack assets outside the archive test's cursor and wallpaper selection. The guest reads one image with a 512 KiB limit. The first 96 px frame starts at byte 772912. Consumer finding 1797186027353634-7ca172 covers chunk reads and animation. No OS installation or playback is claimed.

After the stamp reaches main, follow the [release procedure](../../README.md#how-do-i-release-a-pack). Keep the previous tag immutable. If delivery fails, repeat only the release command with identical arguments. Confirm the remote tag and notice ID before closing the claim. For a first OS import retain local assets until verified. For a later rollback restore the consumer's last successfully imported pin.

## Checkpoint after the pointer regression

Clean commit `422769547b06b4eb62cf444c672c78d8197de34a` passed the entire §14 command chain with a matching index. Pack verification covered 384 drawings and 128 icons. Each drawn cursor theme passed 710 views, Adwaita passed 1,520 views and the guest matched eleven selections. The four icon families passed 400, 88, 176 and 616 views per ground with zero pending repairs. The four test files returned `185 passed in 87.35s`. The final reconciliation includes its own candidate checkpoint.
