-- Toggle Compass: H hides the compass and shows it again.
-- Idea: "Toggle Hide Compass" (Nexus 55). Its command wh_ui_showCompass is gone in game 1.5.6, so this moves
-- the compass clip of the HUD out of the picture. The game switches the clip's visibility itself (dialogues, menus):
-- a moved clip stays away through that, and the game's own logic is not touched.
-- Console: tc_toggle, tc_status. Every game start begins with the compass on. No timer.

ToggleCompass = ToggleCompass or {}
local M = ToggleCompass
local KEY = "h"            -- free: only the developers' debug menu ("haste") names it
local HUD, CLIP = "hud", "Compass"
local AWAY = -5000          -- y far above the picture
local TAG = "[ToggleCompass] "

local function log(s) System.LogAlways(TAG .. s) end

local function pos()
	local ok, p = pcall(UIAction.GetPos, HUD, -1, CLIP)
	if ok and type(p) == "table" and type(p.x) == "number" and type(p.y) == "number" then
		return { x = p.x, y = p.y, z = p.z or 0 }
	end
end

local function isAway(p) return p.y < AWAY / 2 end

-- true when the clip is where it should be afterwards
local function apply(hide)
	local p = pos()
	if not p then return false end
	if not isAway(p) then M.home = p end          -- also after the HUD was built anew
	if isAway(p) == hide then return true end
	if not M.home then return false end
	pcall(UIAction.SetPos, HUD, -1, CLIP, { x = M.home.x, y = hide and AWAY or M.home.y, z = M.home.z })
	local q = pos()
	return q ~= nil and isAway(q) == hide
end

function M.Set(hide)
	M.hidden = hide
	local ok = apply(hide)
	log((hide and "compass hidden" or "compass shown") .. (ok and "" or ": FAILED, HUD clip not reached"))
end

function M.Toggle() M.Set(not M.hidden) end

function M.Status()
	local p = pos()
	log("compass " .. (M.hidden and "hidden" or "shown"))
	log("  clip " .. (p and string.format("x %.0f y %.0f", p.x, p.y) or "not reached"))
end

local function bind() pcall(System.ExecuteCommand, "Bind " .. KEY .. " tc_toggle") end

-- a load can build the HUD anew: put the chosen state back
function M:OnGameplayStarted()
	bind()
	if M.hidden and not apply(true) then log("after the load: HUD clip not reached") end
end

System.AddCCommand("tc_toggle", "ToggleCompass.Toggle()", "Toggle Compass: hide / show the compass")
System.AddCCommand("tc_status", "ToggleCompass.Status()", "Toggle Compass: state")
pcall(UIAction.RegisterEventSystemListener, M, "System", "OnGameplayStarted", "OnGameplayStarted")
bind()
log("loaded: H hides / shows the compass")
