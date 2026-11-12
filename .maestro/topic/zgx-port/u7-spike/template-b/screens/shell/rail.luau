-- U7 spike: an app rail beside the whole shell, an MRU switcher, and probes
-- of what a preview may do. Throwaway.
local ds = require("@ds")
local route = require("@app/screens/shell/route")
local sessions = require("@account/sessions")
local motion = require("@ds/motion")
local SessionRow = require("@ds/session_row")

local M = {}

M.W = 46

local probes = ui.state("u7_probes", {} :: { [string]: string })
local reach = ui.state("u7_reach", {} :: { [string]: any })
local keys = ui.state("u7_keys", {} :: { string })
local wheel = ui.state("u7_wheel", {} :: { number })
local mods = ui.state("u7_mods", {} :: { string })
local persisted = ui.persist("u7_persisted", "never-written")

local function note(name: string, value: any)
	local t = table.clone(probes:peek())
	t[name] = tostring(value)
	probes:set(t)
end

local function log(list: any, value: any)
	local t = table.clone(list:peek())
	table.insert(t, value)
	while #t > 24 do
		table.remove(t, 1)
	end
	list:set(t)
end

local function try_call(name: string, arg: any)
	local ok, p = pcall(function()
		return ui.call(name, arg)
	end)
	if not ok then
		note(name, `threw: {p}`)
		return
	end
	if p == nil or type(p) ~= "table" and type(p) ~= "userdata" then
		note(name, `returned: {p}`)
		return
	end
	p:after(function(v)
		note(name, `ok: {v}`)
	end, function(e)
		note(name, `rejected: {e}`)
	end)
end

local function try_invoke(name: string, arg: any)
	local ok, e = pcall(function()
		return ui.invoke(name, arg)
	end)
	note(`invoke {name}`, if ok then "no error" else `threw: {e}`)
end

local function chat_of(id: string?): any
	for _, c in sessions.now:get().chats do
		if c.id == id then
			return c
		end
	end
	return nil
end

-- The most recent first (Ctrl+Tab's order), for this run.
local mru = ui.state("u7_mru", {} :: { string })
ui.effect(function()
	local s = route.session:get()
	if not s then
		return
	end
	local was = mru:peek()
	if was[1] == s.id then
		return
	end
	local now = { s.id }
	for _, id in was do
		if id ~= s.id then
			table.insert(now, id)
		end
	end
	mru:set(now)
end)
local switcher = ui.state("u7_switcher", 0)

local function commit()
	local at = switcher:peek()
	if at <= 0 then
		return
	end
	switcher:set(0)
	local id = mru:peek()[at]
	if id then
		route.open_session(id)
	end
end

function M.commands()
	ui.command {
		id = "u7.next_session",
		title = "Next session (u7 MRU)",
		menu = "Go",
		key = "ctrl+tab",
		reserved = true,
		run = function()
			log(keys, "cmd:u7.next_session")
			local n = #mru:peek()
			if n == 0 then
				return
			end
			local at = switcher:peek()
			switcher:set(if at == 0 then math.min(2, n) else at % n + 1)
		end,
	}
	ui.command {
		id = "u7.commit",
		title = "u7 commit",
		menu = "View",
		run = commit,
	}
	ui.command {
		id = "u7.probe.blocked",
		title = "u7 probe blocked",
		menu = "View",
		run = function()
			try_call("terminal.start", { id = "u7" })
			try_call("chat.send", { session = "u7-nonexistent", text = "u7" })
			try_call("chat.configure", { session = "u7-nonexistent" })
			try_call("sessions.delete", "u7-nonexistent")
			try_call("projects.delete", "u7-nonexistent")
			try_call("templates.use", "zeron-does-not-exist")
			try_call("files.write", { path = "/nonexistent/u7", text = "x" })
			try_call("agents.sign_out", "acp.u7")
			try_call("plugins.set_off", { id = "u7-none", off = true })
			try_call("plugin.git.run", {})
			try_invoke("github.disconnect", nil)
			try_invoke("home.run_action", { id = "u7" })
		end,
	}
	ui.command {
		id = "u7.probe.allowed",
		title = "u7 probe allowed",
		menu = "View",
		run = function()
			try_invoke("sessions.seen", "u7-nonexistent")
			try_call("files.read", { path = "/nonexistent/u7" })
			try_call("sessions.rename", { id = "u7-nonexistent", title = "x" })
			try_call("sessions.archive", "u7-nonexistent")
			try_call("sessions.link", "u7-nonexistent")
		end,
	}
	ui.command {
		id = "u7.probe.guard",
		title = "u7 probe guard",
		menu = "View",
		run = function()
			ui.fetch("http://127.0.0.1:9/u7"):after(function(r)
				note("ui.fetch", `ok {r.status}`)
			end, function(e)
				note("ui.fetch", `rejected: {e}`)
			end)
			local ok, e = pcall(function()
				return ui.term("u7-term", { command = "/usr/bin/true" })
			end)
			note("ui.term", if ok then "ok" else `threw: {e}`)
			ok, e = pcall(function()
				return ui.web("u7-web"):load("about:blank")
			end)
			note("ui.web", if ok then "ok" else `threw: {e}`)
		end,
	}
	ui.command {
		id = "u7.probe.link",
		title = "u7 probe link",
		menu = "View",
		run = function()
			local ok, e = pcall(function()
				return ui.open_link("https://example.com/u7")
			end)
			note("ui.open_link", if ok then "ok" else `threw: {e}`)
		end,
	}
	ui.command {
		id = "u7.probe.persist",
		title = "u7 probe persist",
		menu = "View",
		run = function()
			note("persist.before", persisted:peek())
			persisted:set("written-" .. tostring(os.time()))
			note("persist.after", persisted:peek())
		end,
	}
	ui.command {
		id = "u7.probe.wrap",
		title = "u7 probe wrap",
		menu = "View",
		run = function()
			for _, path in { "@app/../.zeron/screens/shell/view", "../../../.zeron/screens/shell/view", "@app/.zeron/screens/shell/view" } do
				local ok, m = pcall(function()
					return (require :: any)(path)
				end)
				note(`require {path}`, if ok then `ok {type(m)}` else `threw: {string.sub(tostring(m), 1, 110)}`)
			end
		end,
	}
	ui.command {
		id = "u7.probe.reach",
		title = "u7 probe reach",
		menu = "View",
		run = function()
			local now = sessions.now:peek()
			local fields: { string } = {}
			local first = now.chats[1]
			if first then
				for k in first :: any do
					table.insert(fields, k)
				end
			end
			table.sort(fields)
			local statuses: { [string]: string } = {}
			for _, c in now.chats do
				statuses[c.title] = tostring(c.status)
			end
			local sidebar = require("@app/screens/shell/sidebar") :: any
			local splits = require("@app/screens/shell/split") :: any
			local fit = require("@app/screens/shell/fit") :: any
			local c = route.current:peek()
			reach:set({
				chats = #now.chats,
				projects = #now.projects,
				devices = #now.devices,
				fields = table.concat(fields, ","),
				statuses = statuses,
				route = { name = c.name, session = c.session, page = c.page },
				can_back = route.can_back(),
				sidebar_order = sidebar.order:peek(),
				split_tabs = splits.tabs:peek(),
				viewport = fit.viewport:peek(),
				window = ui.shared("window", ""):peek(),
			})
		end,
	}
end

local function rail_button(props: { id: string, label: string, icon: string, lit: (() -> boolean)?, on_click: () -> (), badge: (() -> number)? }): Node
	return ui.div {
		relative = true,
		shrink = 0,
		ds.IconButton {
			id = props.id,
			label = props.label,
			tooltip_side = "right",
			w = 34,
			h = 34,
			lit = props.lit,
			on_click = props.on_click,
			ds.Icon { name = props.icon, size = 16 },
		},
		if props.badge
			then ui.show(function(): boolean
				return (props.badge :: any)() > 0
			end, ui.row {
				id = `{props.id}-badge`,
				absolute = true,
				right = -2,
				top = -2,
				h = 13,
				min_w = 13,
				px = ui.raw(3, "spike"),
				items = "center",
				justify = "center",
				rounded = "$radius.full",
				bg = "$accent",
				pointer_events = "none",
				ui.text {
					function(): string
						return tostring((props.badge :: any)())
					end,
					text_size = "$font.size.xs",
					color = "$background",
				},
			})
			else nil,
	}
end

function M.Rail(): Node
	local function needs(): number
		local n = 0
		for _, c in sessions.now:get().chats do
			if c.status == "approval" or c.status == "input" or c.status == "failed" then
				n += 1
			end
		end
		return n
	end
	local function working(): number
		local n = 0
		for _, c in sessions.now:get().chats do
			if c.status == "working" or c.status == "connecting" then
				n += 1
			end
		end
		return n
	end
	return ui.column {
		id = "app-rail",
		role = "toolbar",
		label = "App rail",
		w = M.W,
		h_full = true,
		shrink = 0,
		pt = ui.raw(42, "under the title bar's line"),
		pb = ui.raw(8, "spike"),
		gap = ui.raw(4, "spike"),
		items = "center",
		-- (Over the window's glass, drag it as the bar does.)
		window_drag = true,
		rail_button {
			id = "rail-new-chat",
			label = "New chat",
			icon = "plus",
			lit = function(): boolean
				return route.current:get().name == "home"
			end,
			on_click = function()
				route.new_chat()
			end,
		},
		rail_button {
			id = "rail-working",
			label = "Working chats",
			icon = "side-chat",
			badge = working,
			on_click = function()
				for _, c in sessions.now:peek().chats do
					if c.status == "working" then
						route.open_session(c.id)
						return
					end
				end
			end,
		},
		rail_button {
			id = "rail-needs",
			label = "Needs you",
			icon = "close",
			badge = needs,
			on_click = function() end,
		},
		ui.column {
			id = "rail-chats",
			gap = ui.raw(2, "spike"),
			items = "center",
			ui.each(ui.computed(function(): { string }
				local out: { string } = {}
				for _, c in sessions.now:get().chats do
					table.insert(out, c.id)
				end
				return out
			end), function(id: string): Node
				return ui.div {
					id = `rail-chat-{id}`,
					role = "button",
					label = function(): string
						local c = chat_of(id)
						return if c then `{c.title} {c.status or "idle"}` else id
					end,
					w = 24,
					h = 24,
					items = "center",
					justify = "center",
					rounded = "$radius.md",
					bg = function(): string
						local s = route.session:get()
						return if s and s.id == id then "$zeron.selected.flat.bg" else "#00000000"
					end,
					on_click = function()
						route.open_session(id)
					end,
					ui.div {
						w = 8,
						h = 8,
						rounded = "$radius.full",
						bg = function(): string
							local c = chat_of(id)
							local s = c and c.status
							if s == "working" or s == "connecting" then
								return "$zeron.status.working"
							end
							return "$text.tertiary"
						end,
					},
				}
			end, {
				key = function(id: string): string
					return id
				end,
				gap = ui.raw(2, "spike"),
				items = "center",
			}),
		},
		ui.div { grow = 1 },
		rail_button {
			id = "rail-settings",
			label = "Settings",
			icon = "settings",
			lit = function(): boolean
				return route.current:get().name == "settings"
			end,
			on_click = function()
				if route.current:peek().name == "settings" then
					route.leave_settings()
				else
					route.settings()
				end
			end,
		},
	}
end

local function Switcher(): Node
	return ui.show(function(): boolean
		return switcher:get() > 0
	end, ui.column {
		id = "u7-switcher",
		absolute = true,
		left = 200,
		top = 120,
		w = 300,
		p = "$space.3",
		gap = "$space.1",
		rounded = "$radius.lg",
		bg = "$zeron.menu.solid",
		shadow = "$shadow.sm",
		ui.each(mru, function(id: string, i: any): Node
			return ui.row {
				id = `u7-switcher-{id}`,
				px = "$space.2",
				h = 28,
				items = "center",
				rounded = "$radius.md",
				bg = function(): string
					return if switcher:get() == (if type(i) == "number" then i else i:get()) then "$zeron.selected.flat.bg" else "#00000000"
				end,
				ui.text { function(): string
					local c = chat_of(id)
					return if c then `{c.title} · {c.status or "idle"}` else id
				end },
			}
		end, {
			key = function(id: string): string
				return id
			end,
			gap = "$space.1",
		}),
	})
end

function M.Wrap(shell: Node): Node
	-- Control let go commits the switcher (zgx's held modifiers, as the
	-- sidebar's hints read them).
	local held = false
	ui.effect(function()
		local now = ui.modifiers.control:get() == true
		if now ~= held then
			log(mods, if now then "ctrl-down" else "ctrl-up")
			held = now
			if not now then
				commit()
			end
		end
	end)
	return ui.row {
		id = "u7-frame",
		w_full = true,
		h_full = true,
		relative = true,
		on_key_up = function(key: string)
			log(keys, `up:{key}`)
		end,
		on_wheel = function(e: any): boolean
			if e.dx ~= 0 then
				log(wheel, e.dx)
			end
			return false
		end,
		M.Rail(),
		ui.div {
			id = "u7-shell-room",
			grow = 1,
			min_w = 0,
			h_full = true,
			relative = true,
			shell,
		},
		Switcher(),
	}
end

return M
