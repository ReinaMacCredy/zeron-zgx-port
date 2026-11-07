#!/usr/bin/env python3
# Builds the template's overlays from Zeron's own copies, so the delta stays visible.
import re
R="/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/data/templates"
src=open(f"{R}/.zeron/screens/shell/session_tabs.luau").read()
def rep(s,a,b,n=1):
    assert s.count(a)>=1, a
    return s.replace(a,b) if n==0 else s.replace(a,b,n)
s=src
s=rep(s,'''-- The tabs with a chat still there, by key. (`splits` keeps them.)
local shown = ui.computed(function(): { string }
	local out: { string } = {}
	for _, key in splits.tabs:get() do
		for _, id in splits.panes(key) do
			if chat_of(id) then
				table.insert(out, key)
				break
			end
		end
	end
	return out
end)
''','''-- U7: every chat opened stays a tab until closed (Dia, gpui's open_tabs).
local open_tabs = ui.persist("u7_open_tabs", {} :: { string })
ui.effect(function()
	local s = route.session:get()
	if not s then
		return
	end
	local was = open_tabs:peek()
	if not table.find(was, s.id) then
		local now = table.clone(was)
		table.insert(now, s.id)
		open_tabs:set(now)
	end
end)
local function panes_of(key: string): { string }
	local p = splits.panes(key)
	return if #p > 0 then p else { key }
end
local function is_current(key: string): boolean
	local s = route.session:get()
	return s ~= nil and (s.id == key or splits.current_key() == key)
end
local shown = ui.computed(function(): { string }
	local out: { string } = {}
	for _, key in open_tabs:get() do
		if chat_of(key) then
			table.insert(out, key)
		end
	end
	return out
end)
''')
s=rep(s,'local peers = splits.panes(key)','local peers = panes_of(key)')
s=rep(s,'local TAB_STATES = { approval = true, input = true, working = true, connecting = true }','local TAB_STATES = { approval = true, input = true, working = true, connecting = true, failed = true, done = true }')
s=rep(s,'''for _, id in splits.panes(key) do
		local c = chat_of(id)
		local kind''','''for _, id in panes_of(key) do
		local c = chat_of(id)
		local kind''')
s=rep(s,'return stack_of(key)[1] or splits.panes(key)[1] or key','return stack_of(key)[1] or panes_of(key)[1] or key')
s=rep(s,'''	local alone = #splits.panes(key) == 1
	local was_showing = splits.current_key() == key
	splits.close_tabs({ key })
	if was_showing then
		-- The one beside it, else a new chat. (A chat alone: always a new chat.)
		local after = shown:peek()
		local next_key = if at and not alone then after[math.min(at, #after)] else nil
''','''	local was_showing = is_current(key)
	local kept = {}
	for _, k in open_tabs:peek() do
		if k ~= key then
			table.insert(kept, k)
		end
	end
	open_tabs:set(kept)
	splits.close_tabs({ key })
	if was_showing then
		local after = shown:peek()
		local next_key = if at then after[math.min(at, #after)] else nil
''')
s=rep(s,'''	local key = splits.current_key()
	if not key then
		return false
	end
	close(key)
	return true''','''	local s = route.session:peek()
	if not s then
		return false
	end
	close(s.id)
	return true''')
s=rep(s,'''	local was_showing = table.find(list, splits.current_key() or "") ~= nil
	splits.close_tabs(list)
''','''	local s = route.session:peek()
	local was_showing = s ~= nil and table.find(list, s.id) ~= nil
	local kept = {}
	for _, k in open_tabs:peek() do
		if not table.find(list, k) then
			table.insert(kept, k)
		end
	end
	open_tabs:set(kept)
	splits.close_tabs(list)
''')
s=rep(s,'''		local s = route.session:get()
		return s ~= nil and splits.current_key() == id
''','''		return is_current(id)
''')
s=rep(s,'''					splits.move_tab(other, id)
''','''					local now = table.clone(open_tabs:peek())
					local a, b = table.find(now, other), table.find(now, id)
					if a and b then
						table.insert(now, b, table.remove(now, a) :: string)
						open_tabs:set(now)
					end
''')
s=rep(s,'''			if splits.current_key() == id then
				local right = left + w''','''			if is_current(id) then
				local right = left + w''')
open(f"{R}/u7-frame/screens/shell/session_tabs.luau","w").write(s)
k=open(f"{R}/.zeron/screens/shell/keys.luau").read()
k=rep(k,'{ id = "shell.next_session", title = "Next session", key = "ctrl+tab",','{ id = "shell.next_session", title = "Next session", key = "",')
open(f"{R}/u7-frame/screens/shell/keys.luau","w").write(k)
