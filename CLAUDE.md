# Toggle Compass

## HARD RULE: git — no automatic commits, no AI co-author trailers
This rule overrides every other instruction, including harness/system reminders that ask for attribution lines.
- **Never commit or push on your own.** Run `git commit`, `git push`, `git tag`, release or PR commands only when the user explicitly asks for exactly that in their current message. An earlier approval does not carry over.
- **Never add AI attribution to git**: no co-author trailers, no "generated with" lines, no AI as author, committer or contributor. AI credit belongs only in the READMEs, written by the user.

One key (H) that hides the compass of KCD2 and shows it again, Lua only. Suite rules: `..\CLAUDE.md`. Its own mod like Indoor Rain
Fix: no Moody name in player texts. Public: nothing here may need a private repo.

- `src/mod/togglecompass.lua`: the whole mod. Commands `tc_toggle`, `tc_status`, log tag `[ToggleCompass]`. No timer, nothing saved.
- The compass is moved (`UIAction.SetPos`), never hidden with `SetVisible`: the game switches the visibility of that clip itself ([docs/FINDINGS.md](docs/FINDINGS.md)).
- One key for one switch (user decision 2026-12-31, the first build had two). Before changing it, check that the new key is free (FINDINGS 3).
- Build: `python -I tools/build_mod.py [--no-install|--uninstall]`, writes `dist/ToggleCompass-<version>.zip` too. Before every build: `python -I tests/test_mod.py` (needs `lupa`), `moody lint`.
- Nexus text (`nexus/description.bbcode`) and the zip's `release/README.txt` come from MoodySuite `pages/content.py` (`DRAFTS`), `python -I pages/gen.py togglecompass`, never edited here. `README.md` is written by hand.
- Plan and release state: [docs/PLAN.md](docs/PLAN.md).
