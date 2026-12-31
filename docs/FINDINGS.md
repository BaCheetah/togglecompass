# Findings

Game 1.5.6 (`release_1_5`), 2026-12-31.

## 1. The old console command is gone
`wh_ui_showCompass` stands neither in `WHGame.dll` nor in a list of all console variables; `wh_ui_ShowHud` (the whole HUD) is still there. Mods
built on it do nothing in this version. `bind` lines in a `user.cfg` would also need the launch option `+exec user.cfg`.

## 2. The compass is a part of the HUD that Lua can reach
- `Libs/UI/UIElements/HUD.xml` (element `hud`) names the parts of the HUD as movie clips, `Compass` is one of them. `UIAction.GetPos` / `SetPos("hud", -1, "Compass", ...)` reach it.
- **Moved, not hidden**: a comment in that file says the code switches the visibility of these clips itself, so a clip hidden with `SetVisible` may come back by itself (not tried). Its place is not touched by that: the mod moves it far above the picture
  and back to where it was.
- The clip as a whole has to go: besides the strip and the two layers of markers it has parts without a name (frame, pointer).
- Crime, wanted and trespassing signs are clips of their own and stay.
- In the game (user, 18:41 and 18:53): off and on again with every press, one log line per press although the key is bound twice (at the start of the mod and when a save is loaded).
- Hidden, then a save loaded (19:02:56 and 19:03:32): it stays hidden. Hidden, loaded, H (19:08:13, 19:08:20, 19:08:33): it is back in its place. A talk does not bring it back.
- Offline (`tests/test_mod.py`): also stays away when the game switches the visibility and when a load builds the HUD anew.

## 3. Free keys
- Not in the key menu (`keybindSuperactions.xml`) and not used outside debug maps in `defaultProfile.xml`: H, U, Y (only a debug menu of the developers names them), F2 to F12, comma, period, Page Up, Page Down, End, Insert.
- `System.ExecuteCommand("Bind h tc_toggle")` works without `-devmode` and is gone after a restart of the game: the mod binds its key at every start.
- A player's own keys are in `profiles/default/attributes.xml`, attribute `keybinds_settings`. A key bound there and in the console does both.
