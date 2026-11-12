-- U7 spike: the whole window wrapped, Zeron's shell untouched.
ui.theme.strict("warn")
local ds = require("@ds")
ds.setup()
require("@app/screens/language")

if ui.shared("window", "onboarding"):peek() == "main" then
	require("@app/screens/plugins")
	local shell = require("@app/screens/shell")
	local rail = require("@app/screens/shell/rail")
	local node = shell()
	rail.commands()
	return rail.Wrap(node)
end

local onboarding = require("@app/screens/onboarding")
local state = require("@app/screens/onboarding/state")
local actions = require("@app/screens/onboarding/actions")
actions.appearance(state.appearance:peek())
return onboarding()
