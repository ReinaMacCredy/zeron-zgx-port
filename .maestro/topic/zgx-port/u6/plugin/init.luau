--!strict
local zeron = require("./zeron")("zeron-wallpaper")
local wallpaper = require("@ds/wallpaper")
local material = require("@ds/material")

-- Not kept: zgx draws a plugin's file only from its folder or this run's dialog, and a refused path withdraws the plugin.
local pool = ui.state("pool", {} :: { string })
local current = ui.state("current", "")
local recent: { string } = {}

local KINDS = { "png", "jpg", "jpeg", "gif", "webp", "bmp", "tif", "tiff" }
local HISTORY_LIMIT = 8
local HERO_SHARE, HERO_MOST = 0.72, 760
local FROSTED_OPACITY = 0.84
local CROSSFADE = 180

local function remember(path: string)
	local out = { path }
	for _, p in recent do
		if p ~= path and #out < HISTORY_LIMIT then
			table.insert(out, p)
		end
	end
	recent = out
end

local function size_of(path: string): (number?, number?)
	local ok, w, h = pcall(ui.image_size, path)
	if ok then
		return w, h
	end
	return nil, nil
end

local function choose(files: { string }): string?
	local cooldown = math.clamp(#files - 2, 1, HISTORY_LIMIT)
	local held: { [string]: number } = {}
	for i = 1, math.min(cooldown, #recent) do
		held[recent[i]] = cooldown - i + 1
	end
	local ranked: { { path: string, recency: number, rank: number } } = {}
	for _, path in files do
		table.insert(ranked, { path = path, recency = held[path] or 0, rank = math.random() })
	end
	table.sort(ranked, function(a, b): boolean
		if a.recency ~= b.recency then
			return a.recency < b.recency
		end
		return a.rank < b.rank
	end)
	for _, r in ranked do
		if size_of(r.path) then
			return r.path
		end
	end
	return nil
end

local function shuffle()
	local was = current:peek()
	if was ~= "" then
		remember(was)
	end
	local path = choose(pool:peek())
	if not path then
		zeron.toast(zeron.s("problem.no_images"))
		return
	end
	remember(path)
	current:set(path)
end

local function pick()
	ui.open_files({
		title = zeron.s("dialog.title"),
		filters = { { zeron.s("dialog.images"), KINDS } },
		multiple = true,
	}):after(function(files: { any })
		if #files == 0 then
			return
		end
		local paths: { string } = {}
		for _, f in files do
			table.insert(paths, f.path)
		end
		pool:set(paths)
		shuffle()
	end)
end

ui.command {
	id = "choose",
	title = zeron.s("command.choose"),
	menu = "View",
	run = pick,
}

ui.command {
	id = "shuffle",
	title = zeron.s("command.shuffle"),
	menu = "View",
	key = "cmd+u",
	run = function()
		if #pool:peek() == 0 then
			pick()
		else
			shuffle()
		end
	end,
}

zeron.place {
	at = "#new-chat-background",
	fill = true,
	replace = function(): Node
		local box = ui.ref()
		local function hero(): number
			return math.min((box.height or 0) * HERO_SHARE, HERO_MOST)
		end
		return ui.div {
			ref = box,
			w_full = true,
			h_full = true,
			relative = true,
			ui.div {
				absolute = true,
				left = 0,
				right = 0,
				top = 0,
				h = hero,
				overflow = "hidden",
				opacity = function(): number
					return if material.see_through() then FROSTED_OPACITY else 1
				end,
				fade = function()
					return { 0, hero() }
				end,
				ui.presence(function(): string
					return current:get()
				end, function(path: string): Node
					local w, h = size_of(path)
					if path == "" or not w or not h then
						return ui.div {}
					end
					return wallpaper.Picture { src = path, w = w, h = h }
				end, {
					absolute = true,
					left = 0,
					right = 0,
					top = 0,
					bottom = 0,
					enter = { opacity = { 0, 1 }, duration = CROSSFADE, ease = "out(3)" },
					exit = { opacity = 0, duration = CROSSFADE, ease = "out(3)" },
				}),
			},
		}
	end,
}
