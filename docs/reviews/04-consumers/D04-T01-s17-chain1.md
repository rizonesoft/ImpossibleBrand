# D04 T01 §17: probe of the pull rule without a copy of every prompt

## Plan self-check:

1. Each refusal has a planted text of its own, and each acceptance an unrelated edit. A probe that always says yes fails the refusals, one with new digests fails the edits.
2. The probe writes nothing. A missing file, one over 1 MiB, one that is not UTF-8 and a git call that ends late each give the reason and exit code 1, as now.
3. The rule must equal the reviewed text, as now; only the comparison of everything else changes. tools/offer_pulls.py reads its own edit back through the same function.
4. The prompts of 40 programs and of Impossible SDK were read at origin/main on 2026-12-24: 8 different texts, each with the rule word for word, and one other sentence about pull requests, in that of Impossible SDK.
5. pull_rule() is at tools/os_probe.py:716, sdk_pulls() at 758, takes_brand_pulls() at 799, PROMPT_CONTEXTS at 418; the callers outside are tools/offer_pulls.py:161 to 178.
6. The forms with and without impossible-brand/ and with the old and the new way to bring main in stay recognised, so an offer that is still open is judged as before.
7. A doubled, quoted, fenced and commented rule, bad UTF-8 and a deeply nested generator are refused.
8. Nothing is written and no lock is needed; the committed tree is read by its commit.
9. Linux and WSL alone, as every tool here; lines are split by splitlines(), so CRLF changes nothing.
10. Only git objects are read, never a path of a checkout, so no link is followed.
11. Every item but Commit has one action, a path or a symbol, a Done when and a Cheaper substitute.
12. Each refusal names its sentence or its fault. A later run asks again; the probe keeps no state.
13. The threat model names the platform, the writer, the origin of the texts and what is out of scope.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-24T02:43:20Z
- Candidate: cbf62223aa6b662b6c0b668a815667f288f0ce30
- Effort: medium
- Lenses: plan
- Lines: 16
- Digest: 8b4bd2487451b7c7

1. **P1.** The threat model understates what happens when a consumer withdraws permission. §17 line 562 says the consequence is one open pull request, but the probe also certifies readiness for §10 and §11. Path: a consumer keeps the standard rule and adds “Disable the preceding rule until further notice.” Evidence: traced `tests/test_offer_pulls.py:665` and `:673`, which already require refusal for that sentence, and `todo/04-consumers/TODO-01-programs-and-sdk.md:145` and `:151`, which require respect for reverted decisions. Include explicit revocations that refer back to the rule. Test that the probe reports the consumer as unready and the offer command makes no write. Building lines 570 and 578 literally would require both accepting and refusing this fixture.

2. **P1.** A function that writes `PULLS` does not prove that new programs receive the rule. §17 line 572 accepts a write in an unused function, a write to the wrong file, or a correct write followed by an overwrite. It also misses a withdrawal contributed by another fragment of the generated prompt. Path: an SDK maintainer edits the scaffold or one of its prompt fragments. Evidence: traced `../SDK/tools/new_app.py:165` at SDK `origin/main`, where `kits()` combines the existing prompt and eight fragments, and `:286`, where the generator calls it. `tests/test_offer_pulls.py:615` already exercises a later overwrite through both public commands. Require static verification of the reachable write to `docs/unattended-prompt.md` and the effective final rule. Use a committed generator fixture and refuse when the result cannot be established without execution.

3. **P1.** The withdrawal test confuses a restriction on artwork with a restriction on pull requests, and misses withdrawals that contain no prohibition word. §17 line 571 would reject “Only the icons are supplied by Impossible Brand” and can accept “Pull requests from Impossible Brand belong in the closed queue.” Path: a consumer edits an artwork credit or its handling instructions. Evidence: traced `tests/test_offer_pulls.py:649`, which requires the exact credit to pass unchanged, and `tools/os_probe.py:815`, where the decision controls readiness. Require the restriction to apply to the offer, branch or rule itself. Test both sentences through the probe, including a withdrawal naming the `impossible-os/` branch, which line 562 covers but line 571 omits.

4. **P2.** The plan leaves the valid OS-only state ambiguous. §17 lines 570 and 573 describe one reviewed text and a successful read-back, but the offer command must distinguish an eligible OS-only rule from an invalid rule before it can produce that read-back. Path: a new program starts with the original invitation and needs its first Brand offer. Evidence: traced `tools/os_probe.py:750`, which recognizes two reviewed wordings in both states, and `tools/offer_pulls.py:161` through `:178`, which relies on the returned line and opt-in flag. Specify all three outcomes: eligible for an offer, already opted in, and unverifiable. Preserve tests that the first changes only the intended text, the second stays byte-identical and the third produces no offer.

5. **P2.** The error contract asks for a refusing sentence even when there is none. §17 lines 562, 574 and 578 need distinct, tested outcomes for an absent file, an oversized blob, non-text input, a Git read failure and an invalid SDK generator. Path: a consumer removes a prompt, commits a bad generator, or its checkout becomes unreadable. Evidence: traced `tools/os_probe.py:792` through `:824`. A failed size lookup and an oversized blob both become “has no” prompt, while decoding and generator errors can become a generic rule failure. Require a nonzero exit, repository, affected path and accurate reason for both probes. Test a mixed fleet so one bad file cannot hide the other results.

6. **P2.** The live checkpoint permits false refusals across the entire fleet. §17 lines 566, 575 and 578 allow the implementation to pass the two prompt fixtures and reject every other valid consumer, provided it quotes a sentence for each. Path: a parser change misclassifies wording shared by programs outside the fixture pair, reproducing the failure recorded at line 557. Evidence: traced `tools/os_probe.py:832` through `:839`, where every refusal is collected and printed regardless of whether it is correct. Require both commands to return zero against the known-good fleet revisions, record those revisions, and use a separate negative run with an expected repository, reason and nonzero exit. Measure the eight-second limit on the fleet run.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention
