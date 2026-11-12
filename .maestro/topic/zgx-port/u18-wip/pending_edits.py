import sys
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        if s.count(a)<1:
            print('MISS',p,a[:60].replace('\n',' ')); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
edit('lanes_fixture.luau',[('stub_store.interrupt = function(id: string)','''stub_store.configure = function(id: string, patch: any)
	local keys = {}
	for k, v in patch do
		table.insert(keys, `{k}={tostring(v)}`)
	end
	table.sort(keys)
	note(`configure:{id}:{table.concat(keys, ";")}`)
end
stub_store.interrupt = function(id: string)''')])
edit('ds/model_picker.luau',[('''		trail = ui.row { shrink = 0, gap = "$zeron.space.tight", items = "center", chip_fast, usage_ring() },
''','''		trail = ui.show(function(): boolean
			if fast and fast:get() and has_fast() then
				return true
			end
			local a = in_use()
			return a ~= nil and a.used ~= nil
		end, ui.row { shrink = 0, gap = "$zeron.space.tight", items = "center", chip_fast, usage_ring() }),
'''),
('''		open_with = props.open_with,
		showing = props.showing,
		head = ui.column {''','''		open_with = props.open_with,
		close_with = props.close_with,
		showing = props.showing,
		head = ui.column {'''),
('''	open_with: State<number>?,
	-- Set to whether it is open (Dropdown's `showing`).
	showing: State<boolean>?,''','''	open_with: State<number>?,
	close_with: State<number>?,
	-- Set to whether it is open (Dropdown's `showing`).
	showing: State<boolean>?,'''),
])
edit('ds/dropdown.luau',[('''	open_with: State<number>?,
''','''	open_with: State<number>?,
	-- Bumped, the panel closes (a pick answered in a dialog).
	close_with: State<number>?,
'''),
('''	if props.showing then
		local showing = props.showing''','''	if props.close_with then
		local asked = props.close_with
		local seen = asked:peek()
		ui.effect(function()
			local n = asked:get()
			if n ~= seen then
				seen = n
				open:set(false)
			end
		end)
	end
	if props.showing then
		local showing = props.showing''')])
edit('ds/composer.luau',[('''	model_retry: (() -> ())?,
''','''	model_retry: (() -> ())?,
	model_close: State<number>?,
'''),('''			open_with = props.open_model,
			showing = picker_open,''','''			open_with = props.open_model,
			close_with = props.model_close,
			showing = picker_open,''')])
edit('screens/chat/composer.luau',[('''			landing = ask
			model:set(value)
		end,
	})''','''			landing = ask
			model:set(value)
			close_picker:set(close_picker:peek() + 1)
		end,
	})'''),('''	local take_model, switch_dialog = model_switch.use("page", {''','''	local close_picker = ui.state("chat_model_close", 0)
	local take_model, switch_dialog = model_switch.use("page", {'''),('''			model_retry = store.load_catalog,
''','''			model_retry = store.load_catalog,
			model_close = close_picker,
''')])
edit('screens/chat/lane_tab.luau',[('''			landing = ask
			model:set(value)
		end,
	})''','''			landing = ask
			model:set(value)
			close_picker:set(close_picker:peek() + 1)
		end,
	})'''),('''	local take_model, switch_dialog = model_switch.use(chat, {''','''	local close_picker = ui.state(`chat_lane_model_close_{chat}`, 0)
	local take_model, switch_dialog = model_switch.use(chat, {'''),('''		model_retry = store.load_catalog,
''','''		model_retry = store.load_catalog,
		model_close = close_picker,
''')])
edit('tests/model_picker_in_place.test.luau',[('''	app:set_state("ds/model_picker.luau::model_picker_compact", false)
	app:click('role:button "Model"')
	settle(app)
	-- The panel: its node and its box, as the tree has it.''','''	app:set_state("ds/model_picker.luau::model_picker_compact", false)
	-- (On a chat: the tabs only browse.)
	app:set_state("test_picker_committed", true)
	app:click('role:button "Model"')
	settle(app)
	-- The panel: its node and its box, as the tree has it.''')])
edit('tests/model_picker_keys.test.luau',[('''	app:key("cmd-shift-f")''','''	app:key("cmd+shift+f")'''),('''	app:key("cmd-3")''','''	app:key("cmd+3")''')])
