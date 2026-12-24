## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-24T06:31:38Z
- Candidate: d20dbc83ef336a09fca59a8ff9ad4da363097112
- Effort: medium
- Lenses: plan
- Lines: 16
- Digest: 324b719622cc5722

1. **P1.** The folder copy cannot preserve the SDK identity guide as specified (§11 lines 410, 414, 416, 419). **Path:** The SDK’s scheduled family workflow compares `identity/sdk/` with `brand/`. **Evidence:** Ran `git -C ../SDK ls-tree -r --name-only origin/main brand` at SDK `cc977be4`. It lists 22 pictures **and** `brand/README.md`. The proposed Brand tree contains the pictures and a `LICENSE` instead. SDK `tools/family_sync.py:293` compares whole-tree IDs, and its copy routine at line 648 removes destination-only files when applying a full copy. Editing the SDK README in the PR cannot make those trees equal. Define which repository owns the guide and notice, map the files accordingly, and exercise the actual sync twice. Verify all 22 images, the guide and the notice survive, and the second sync changes nothing.

2. **P1.** The SDK pin and its reverse path have no owner (§11 lines 401, 419). **Path:** An SDK maintainer adopting or rolling back Brand needs to select a known revision. **Evidence:** Traced `docs/specs/2026-11-25-brand-split-design.md:65`, `:70` and `:136`, which require pinned resolution, the SDK’s `brand.json`, and a renderer reading its pinned pack. The TODO’s Goal at line 12 still requires the SDK pin. Its reverse pointer leads to §10, withdrawn at line 395. SDK `tools/family_sync.py:157` looks up current `main`. Reconcile the governing design and Goal with the selected ownership model. Specify and test how the SDK adopts a known revision and restores the preceding artwork without the next scheduled sync undoing the recovery.

3. **P1.** The pack inventory rejects the required licence (§11 line 416). **Path:** Every pack build after copying `identity/sdk/LICENSE` inventories that file alongside the pictures. **Evidence:** Traced Brand `tools/pack.py:137` through `:144`. It requires a status for every file under `identity/` and emits each as an identity asset. The checklist supplies statuses for the pictures only. Define how the pack carries the MIT notice as licence metadata, regenerate the committed manifest, and verify that consumers receive the exact upstream notice and 22 image entries. Also correct line 406 to permit reading the pinned SDK root `LICENSE`, which its literal `brand/` boundary currently refuses.

4. **P1.** The threat model leaves the new renderer’s write destination and partial failures unchecked (§11 lines 406, 418, 419). **Path:** A maintainer passes the wrong `--brand` checkout, encounters a linked output directory, or runs out of space during regeneration. **Evidence:** Traced SDK `tools/brand.py:152` through `:172`. It writes PNGs and the ICO successively, then runs Chromium, ImageMagick and the comparison step. A later failure can leave a mixture of old and new canonical outputs. Extend the model to the renderer’s read and write paths. Test a valid invocation, a wrong or escaping destination, and a failure after one render. Verify the previous complete family is recoverable, the SDK artwork copy stays intact, and the comparison still goes to the SDK. Allow the PR to include the SDK tests needed to prove this.

5. **P1.** The offer can pass for the wrong SDK change (§11 lines 411, 412, 419, 422). **Path:** SDK `main` advances during the handoff, or a retry finds an existing PR on the named branch. **Evidence:** Traced line 422’s `gh pr view` query. It reads only `state`, so an open or historical merged PR with different contents satisfies the checkpoint. SDK `tools/family_sync.py:157` and `:178` also resolve main-branch data even when invoked from a PR worktree. Bind the proof to the published Brand commit, source SDK tree, intended base and tested PR head. Recheck the SDK artwork before offering, preserve a changed branch or closed refusal, and verify the exact rows against the candidate in isolation. Require a separate read-back of the adopted tree before claiming migration is complete.

6. **P2.** The provenance test can certify an incorrect import and can block the first legitimate redraw (§11 lines 414, 415, 418, 419). **Path:** The importer records its own erroneous output, or the maintainer later uses the new renderer to update a canonical image. **Evidence:** Traced line 415’s acceptance criterion, which counts files and commits, and line 418’s mutations, which only establish that bytes or membership changed. Neither requires checking the recorded path, Git mode and digest against an independent read of the named SDK commit. Conversely, a permanent equality check on current artwork conflicts with line 419’s writable identity. Verify the import against immutable source and import revisions, test refusal of a symlink or non-file Git entry, and separately verify the current artwork against its current pack manifest.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: gap 1, two folders and eight single files are taken, and the guide and the notice stay with each side in f074109
- Planned: gap 2, the row follows main and a look is taken back by a revert here, as the design and the goal say now in f074109
- Planned: gap 3, the notice is no picture of the pack and the website names it at each picture in f074109
- Planned: gap 4, the tool of the SDK draws all before it replaces one and refuses a wrong checkout in f074109
- Planned: gap 5, the offer names both commits and its checkpoint compares the head in f074109
- Planned: gap 6, the import was compared by blob and a redraw makes a new record in f074109
