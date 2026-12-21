## Round 1: none

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T19:04:17Z
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Skipped: astra (incomplete: no final round verdict line)
- Lines: 18
- Digest: 6cc68ce7b6b40c51

1. **P1.** The generated subject exceeds Heliograph’s 120-byte limit. Path: publishing ImpossibleSDK #1 opens the PR, then `helio ask` refuses the 144-byte subject. Every retry builds the same subject, so the offer never wakes the SDK lane. Evidence: ran a Python byte count using the candidate’s `TITLE` and URL format. Even the shorter `Calc` fixture produces 135 bytes. Heliograph explicitly refuses subjects over 120 bytes, while the test double accepts them. Use a shorter title and exercise the actual limit in the publish test. [Subject construction](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:241) · [Heliograph limit](/home/derickpayne/impossible/Heliograph/engine/store.c:1061) · [Test double](/home/derickpayne/impossible/Brand/tests/test_offer_pulls.py:66)

2. **P1.** The lane check admits a project-wide broadcast address. Path: a receiving repository can commit `lane: all`. The pre-push check accepts it and the publisher addresses its request to `impossible/all`. Once the subject fits, that request can wake lanes across the project. The same check accepts 33-to-64-character lane names that Heliograph refuses after publication. It also ignores `project:`, so a config naming another project can pass as an Impossible destination. Evidence: traced the committed config through `lane()` into the `ask` destination. Heliograph limits each address component to 32 characters and reserves `all` for broadcasts. Validate the committed project and concrete lane before pushing, and cover these cases in `test_no_lane`. [Lane validation](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:230) · [Destination](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:240) · [Heliograph address rules](/home/derickpayne/impossible/Heliograph/engine/store.c:24)

3. **P2.** Changing the receiving lane creates a second request for the same PR. Path: a program moves to a new lane in `main` while its offer is open. A publish retry reads the new lane and resends the original URL key to a different recipient. Evidence: traced the retry through `lane(folder, base)`. Heliograph derives its deduplication identity from sender, **recipient**, and key. Its own test verifies that changing only the recipient returns a different ID. The README’s unconditional promise that a repeat opens nothing new therefore fails. Bind retries to the recipient used for the original offer, or detect the lane change and report it before sending. [Retry path](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:313) · [Heliograph contract test](/home/derickpayne/impossible/Heliograph/tests/test_helio.py:324) · [README](/home/derickpayne/impossible/Brand/README.md:105)

4. **P3.** The repeat-run assertion cannot detect extra sends using an existing key. Repeating either `ask` twice on the open-PR path still leaves exactly two distinct keys across the log. Compare the calls appended by that specific run with the expected two recipient/key pairs, and match each printed receipt to its PR. [Retry assertion](/home/derickpayne/impossible/Brand/tests/test_offer_pulls.py:187)

The fixture suite was not run in the read-only workspace.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: changes

## Round 2: none

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T19:08:30Z
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Skipped: astra (incomplete: no final round verdict line)
- Lines: 18
- Digest: a00c388cd93d1805

1. **P2.** Publish can report success for a lane the receiving checkout cannot use. **Path:** A consumer maintainer indents `lane: calculator` in `helio.conf`. **Evidence:** traced [tools/offer_pulls.py:231](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:231). Brand strips the field name and accepts the lane. Heliograph requires `lane:` at the start of the line and rejects the indented configuration. The publisher can still send the request from its temporary repository and print a receipt while the receiving run fails to load its identity. Add this case to the before-push refusal test. [Heliograph parser](/home/derickpayne/impossible/Heliograph/engine/place.c:200)

2. **P2.** The open-PR retry can notify a lane after the consumer has declined the offer. **Path:** A maintainer closes the PR while a repeat `--publish` is verifying its files. **Evidence:** traced [tools/offer_pulls.py:296](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:296) and [tools/offer_pulls.py:326](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:326). The retry sends from the earlier `OPEN` snapshot. If the original publish stopped before notification, this opens a fresh request to review and merge a closed PR. Recheck the PR state and head immediately before sending, as the creation path already does.

3. **P3.** The repeat-run test still discards the printed receipts. If the open-PR path calls Heliograph correctly but prints a missing or swapped ID, the test passes. The first publish matches IDs to PR lines, but the repeat checks only the count of `open` and the appended recipient/key pairs. Capture the repeat output and match each PR to its original receipt. [tests/test_offer_pulls.py:193](/home/derickpayne/impossible/Brand/tests/test_offer_pulls.py:193)

4. **P3.** The Heliograph double derives its receipt from the key alone. After a lane move it would return the old receipt for the new recipient. Heliograph includes both sender and recipient in the key reservation. The double also reads the entire previous log into an unused `rows` variable. [tests/test_offer_pulls.py:73](/home/derickpayne/impossible/Brand/tests/test_offer_pulls.py:73) · [Heliograph key reservation](/home/derickpayne/impossible/Heliograph/engine/store.c:732)

The shortened subject, address-word limit, broadcast exclusion and single-project check hold by inspection. I attempted the focused pytest suite, but the read-only environment had no writable temporary directory.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: clean  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P2  
OVERALL: changes

## Round 3: none

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T19:16:55Z
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Skipped: astra (incomplete: no final round verdict line)
- Lines: 15
- Digest: ee6953ba5b8df0ad

1. **P2.** A lane change creates a second request for the same PR. [tools/offer_pulls.py:324](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:324). **Path:** A consumer changes its committed `lane:` while its PR is open, then Brand reruns `--publish`. **Evidence:** Traced `tools/offer_pulls.py:324`, `:333` and `:251`. The retry selects the new recipient, and Heliograph keys the request by recipient as well as key. The README at line 105 explicitly promises the second request. That conflicts with the stated goal of exactly one request per opened PR. The repeat test keeps the lane fixed.

2. **P2.** Brand still accepts a lane that Heliograph rejects. [tools/offer_pulls.py:233](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:233). **Path:** A consumer maintainer uses a tab after `lane:` in `helio.conf`. **Evidence:** Ran `lane(None, None)` with `source` supplying `b"project: impossible\nlane:\tcalculator\n"` and observed `calculator`. Heliograph’s `engine/place.c:6` skips only ASCII spaces, so its parser at line 200 reads the tab into the lane, which `engine/store.c:26` rejects. Brand can therefore publish and report a receipt even though the receiving checkout cannot use that configuration. The round 2 test covers indentation before the field name only.

3. **P3.** The retry test accepts changed request content. [tests/test_offer_pulls.py:199](/home/derickpayne/impossible/Brand/tests/test_offer_pulls.py:199). A regression that changes the retry body while preserving the recipient and key passes both the comparison and receipt check. Real Heliograph compares the subject and body on keyed retries (`engine/store.c:757`, `:1091`) and can refuse that send. Comparing the full logged requests would cover this with the existing fixture.

The round 2 PR-state reread checks the URL, open state and verified head before retrying. The receipt assertions now match each output line to its PR, and preview is checked both before publication and with open offers. I traced these tests without running the fixture suite in the read-only workspace.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: clean  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P2

## Round 4: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T19:34:04Z
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 18
- Digest: 10e30b2f5856a280

1. **P2.** Rebasing an open offer can send a second request. Path: A maintainer changes `helio.conf` on main, then rebases the offer branch onto main while its PR remains open. Evidence: traced. If the offered prompt edit is unchanged, [tools/offer_pulls.py:195](tools/offer_pulls.py#L195) accepts the rebased commit. [tools/offer_pulls.py:327](tools/offer_pulls.py#L327) then takes the lane from the *new* parent. Heliograph includes the recipient in its [key reservation](/home/derickpayne/impossible/Heliograph/engine/store.c:732), so the same URL opens a second request. The new test covers main moving while the offer head stays fixed.

2. **P2.** A valid repository name can leave a published PR permanently without a request. Path: A newly registered program has a 53-character repository name. Evidence: traced through [tools/offer_pulls.py:247](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:247) and [tools/offer_pulls.py:368](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:368). For PR 1, the generated subject is 124 bytes and the key is 102 bytes. The subject exceeds the publisher’s 120-byte limit after PR creation, and shortening the subject alone still exceeds [Heliograph’s 100-byte key limit](/home/derickpayne/impossible/Heliograph/engine/store.c:729). Every retry reconstructs the same rejected request.

3. **P2.** The publisher can read a recipient from inside a Heliograph comment. Path: A receiving repository supplies a `helio.conf` with a vertical tab inside a comment followed by `lane: wrong` on the same physical line. Evidence: ran `PYTHONPATH=tools python3 -B -c "import offer_pulls as o; o.source=lambda *a:b'project: impossible\n# previous lane:\x0blane: wrong\n'; print(o.lane(None,None))"` and observed `wrong`. [tools/offer_pulls.py:230](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:230) uses Python’s `splitlines()`. [Heliograph’s parser](/home/derickpayne/impossible/Heliograph/engine/place.c:21) advances only at LF, so it reads the entire second line as a comment. Publication can therefore wake a lane the receiving configuration never named.

4. **P3.** The README promises a stronger close check than the publisher provides. [README.md:105](/home/derickpayne/impossible/Brand/README.md:105) says a closed offer receives nothing. A maintainer can close the PR after the final GitHub read at [tools/offer_pulls.py:331](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:331) and before `ask()` at line 336. Describe the guarantee as checking that the PR is open immediately before sending.

The tab-after-`lane:` fix and the retry comparison cover the reported cases. Both cancellation tests now give startup and collection 60 seconds while the child sleeps for 600 seconds. I verified those changes by inspection. The read-only environment prevented running the filesystem-backed fixtures.

LENS adversarial: findings
LENS integration: findings
LENS source-defect: findings
LENS consistency: clean
LENS quality: findings
LENS optimization: clean
HIGHEST: P2
OVERALL: needs-attention

## Round 5: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T19:39:55Z
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 14
- Digest: f0792abbab649a28

1. **P2.** A freshly published offer can send a merge request after the receiver closes the PR. Path: The receiver closes the PR without deleting its branch while the publisher is waiting for `git ls-remote`. Evidence: traced [tools/offer_pulls.py:365](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:365). The publisher reads the PR as `OPEN`, performs a separate network round trip to check refs, then calls `ask()`. Closing the PR changes neither ref, so the check passes. Put the ref check before the final PR read, as the README promises. The existing closure test exercises only the retry path.

2. **P2.** The publisher accepts a `helio.conf` that prevents the receiving lane from reading its request. Path: A consumer commits `silent: 0` while retaining valid `project:` and `lane:` lines. Evidence: traced [tools/offer_pulls.py:233](/home/derickpayne/impossible/Brand/tools/offer_pulls.py:233). The publisher ignores `silent:` and sends from its scratch repository. Heliograph in the receiving checkout rejects that same file because `silent:` requires a positive number, so the publisher can print a successful receipt while the receiver’s CLI fails at startup. [Heliograph parser](/home/derickpayne/impossible/Heliograph/engine/place.c:203) · [CLI startup](/home/derickpayne/impossible/Heliograph/engine/helio.c:377)

The 90-character repository test passed. Static inspection confirmed LF-only splitting, the documented offer-parent lane decision, and 600-second sleeps under 60-second bounds in both cancellation tests. The filesystem fixtures could not run in this read-only session because Python found no writable temporary directory.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: clean  
LENS quality: clean  
LENS optimization: clean  
HIGHEST: P2  
OVERALL: needs-attention

## Round 5 resolution (bounded: fixed in the same cycle, not re-reviewed)

- P2 published offer closed during the ref check: the publish path now checks refs first and reads the pull request last, just before the request; `test_published_then_closed` fails on the old order.
- P2 `silent: 0` accepted: the third Brand/Heliograph `helio.conf` parse mismatch in a row (rounds 2, 3, 4), so the mechanism changed instead of the case: `lane()` no longer parses the file and asks Heliograph itself (`helio --json setup --check`, read-only) for the identity it would load. The test double simulates that call, and `test_real_heliograph_reads_the_lane` holds the double to the installed Heliograph (skipped where none is installed, as in CI).
- Recorded decision (round 4, finding 1): the lane is fixed for the life of the offer commit; a receiver that rebases the offer itself has chosen the new lane. Reversing it would cost a stored lane per offer.
