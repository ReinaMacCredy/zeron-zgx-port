import pathlib, shutil, sys
repo = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); chat = sys.argv[3]
for name in ("ui", "plugins-builtin"):
    dst = out / name
    if dst.exists():
        dst.rename(out / f"{name}.old")
    shutil.copytree(repo / "apps/zgx" / name, dst)
app = out / "ui/app.luau"
s = app.read_text()
needle = '\tlocal shell = require("@app/screens/shell")\n'
assert needle in s
s = s.replace(needle, needle + f'''\tlocal bench_route = require("@app/screens/shell/route")
\tfor _, at in {{ 3000, 6000, 10000 }} do
\t\tui.after(at, function() bench_route.open_session("{chat}") end)
\tend
''')
app.write_text(s)
t = out / "ui/ds/transcript.luau"
s = t.read_text()
i = s.index("\tlocal count = ui.computed(function(): number")
j = s.index("\n\tend)\n", i) + len("\n\tend)\n")
inject = '''\tif not props.name then
\t\tlocal bench_t0, bench_phase, bench_home, bench_dir, bench_ticks = ui.now(), 0, 0, -1, 0
\t\tui.every(16, function()
\t\t\tif count:peek() < 5 then
\t\t\t\tbench_t0 = ui.now()
\t\t\t\treturn
\t\t\tend
\t\t\tlocal phase = math.floor((ui.now() - bench_t0) / 15000) % 2
\t\t\tif phase ~= bench_phase then
\t\t\t\tbench_phase = phase
\t\t\t\tif phase == 0 then
\t\t\t\t\tto_end(list, offset, count:peek())
\t\t\t\telse
\t\t\t\t\tbench_home, bench_dir = offset:peek(), -1
\t\t\t\tend
\t\t\tend
\t\t\tif phase == 1 then
\t\t\t\tbench_ticks += 1
\t\t\t\tlocal to = offset:peek() + 9 * bench_dir
\t\t\t\tif to < bench_home - 2600 then bench_dir = 1 end
\t\t\t\tif to > bench_home then bench_dir = -1 end
\t\t\t\toffset:set(math.max(0, to))
\t\t\tend
\t\tend)
\t\tui.every(5000, function()
\t\t\tprint(`BENCH now={ui.now()} rows={count:peek()} offset={offset:peek()} ticks={bench_ticks} phase={bench_phase}`)
\t\tend)
\tend
'''
s = s[:j] + inject + s[j:]
t.write_text(s)
