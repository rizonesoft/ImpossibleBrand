# D04 T01 §17: probe of the pull rule without a copy of every prompt

The first chain is `D04-T01-s17-chain1.md`: one plan review with six gaps, all taken into the section.

## Plan self-check:

1. Each refusal has a planted text of its own, and each acceptance an unrelated edit. A probe that always says yes fails the refusals; one that always says no fails the live run, which must exit 0 for the whole fleet.
2. The probe writes nothing. An absent file, one over 1 MiB, one that is not UTF-8, a failing or late git and a generator that does not parse each give their own reason and exit code 1, and the other repositories are still judged.
3. The rule must equal a reviewed wording, as now. A doubt is a no with its reason, since a wrong yes opens two sections and a pull request.
4. The prompts of 40 programs and of Impossible SDK were read at origin/main on 2026-12-24: 8 different texts, each with the rule word for word. A trial of the sentence rules over all of them found one sentence about pull requests, that of Impossible SDK. The generator was read too: every part that kits() adds is a module literal or a sum of them.
5. pull_rule() is at tools/os_probe.py:716, sdk_pulls() at 758, takes_brand_pulls() at 799, PROMPT_CONTEXTS at 418; the callers outside are tools/offer_pulls.py:161 to 178.
6. The two reviewed wordings, for a program and for Impossible SDK, stay recognised with and without impossible-brand/, so an offer that is still open is judged as before.
7. A doubled, quoted, fenced and commented rule, bad UTF-8, a deeply nested generator and a part that cannot be folded are refused.
8. Nothing is written and no lock is needed; the committed tree is read by its commit.
9. Linux and WSL alone, as every tool here; lines are split by splitlines(), so CRLF changes nothing.
10. Only git objects are read, never a path of a checkout, so no link is followed.
11. Every item but Commit has one action, a path or a symbol, a Done when and a Cheaper substitute.
12. Each refusal names its sentence or its fault. A later run asks again; the probe keeps no state.
13. The threat model names the platform, the writer, the origin of the texts, the cost of a wrong yes and what is out of scope.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-24T02:50:35Z
- Candidate: 290fa0c523ec43ee97cb7cf1a4cf445663079b7e
- Effort: medium
- Lenses: plan
- Lines: 14
- Digest: 56440001ed407cb9

1. **P1.** The SDK check cannot establish the full prompt from the generator alone (§17 lines 568, 573, 579, 585). Path: a maintainer changes the unattended kit’s base prompt while the SDK’s appended literals stay the same. Evidence: traced `../SDK/tools/new_app.py:157` at `origin/main`, where `forge.py init` installs the kit, and `:165`, where `kits()` reads the installed prompt and appends its literals. A duplicate rule or withdrawal in the base survives into every new program. Require a verifiable committed source for the exact base, judge the assembled text, and test a withdrawal planted only in the base. When the base cannot be established, require refusal even if that prevents the live SDK checkpoint from turning green.

2. **P1.** Finding the expected write does not prove the generator performs it (§17 lines 568, 579). Path: an SDK maintainer changes the `--kits` condition, the destination root, or the shared `write()` helper. Evidence: traced `../SDK/tools/new_app.py:285` for the conditional call, `:164` for the destination and `:183` for the helper that actually writes the bytes. The stated examples can all pass while a generator with an inverted `--kits` condition or a helper that skips existing files receives approval. Require proof of the supported invocation through the actual write, and refuse unrecognised changes on that path. A deliberately misleading external generator must receive the same fail-closed treatment.

3. **P1.** The withdrawal examples miss instructions whose effect depends on Markdown structure (§17 lines 576–578). Path: a program maintainer places the unchanged top-level rule under a heading such as `## Retired instructions`. Evidence: traced `tools/os_probe.py:746` and §17 lines 576–578. The item still has the required list depth and wording. The heading names neither a branch nor Brand and need not contain a backward reference. It nevertheless changes the status of the rule beneath it. Require the check to establish that the enclosing section is operative, and plant this case in both command tests.

4. **P2.** The shared SDK fixture contradicts the new reachability requirement (§17 lines 579, 582, 585). Path: the normal probe, offer and consumer tests build their SDK checkout with `sdk_generator()`. Evidence: traced `tests/gitfixtures.py:95`, `tests/test_os_probe.py:180`, `tests/test_offer_pulls.py:108` and `tests/test_consumers.py:79`. The fixture defines `kits(prompt)` with no `main()` call and no construction of the required destination. A correct implementation rejects this positive fixture. Replace it at its shared source, retain the disconnected function as a negative case, and include the affected consumer tests in the checkpoint.

5. **P2.** Multiple slow repositories have no defined result within the fleet deadline (§17 lines 580, 585). Path: a slow or locked WSL checkout delays Git in several repositories during one probe. Evidence: traced `tools/os_probe.py:54` for the 3-second call limit and 8-second watchdog, `:833` for sequential traversal, and `:1037` for enforcement. Three stalled calls can exhaust the fleet budget before later repositories are judged. Define the deadline result for unfinished repositories, retain completed diagnoses, and test multiple stalls with a healthy repository later in the fleet. The current single-withdrawal checkpoint cannot catch lost or misleading results on that path.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention
