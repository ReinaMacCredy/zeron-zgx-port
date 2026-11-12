import json,subprocess,sys
Z="/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/z"; W="/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev61/wallpapers"
def z(*a):
    return subprocess.run([Z,*a],capture_output=True,text=True).stdout
def s(n,v): z("set",json.dumps({"name":n,"value":v}))
def sleep(ms): z("sleep",json.dumps({"ms":ms}))
def builtin():
    s("shell_wallpaper_effect","dither"); s("shell_wallpaper_image",{"path":W+"/w1.jpg","name":"w1.jpg","w":3840,"h":3840,"x":.5,"y":.5,"zoom":1}); s("shell_wallpaper","image"); s("shell_wallpaper_plugin","")
def plugin():
    s("shell_wallpaper_plugin_effect","dither"); s("current","art/w1.jpg"); s("shell_wallpaper_plugin","zeron-wallpaper")
def parallax():
    s("shell_wallpaper_plugin_effect","dither"); s("shell_wallpaper_plugin","parallax-scenes")
def none():
    s("shell_wallpaper_plugin",""); s("shell_wallpaper","none")
for run in (1,2,3):
  for name,f in (("none",none),("builtin",builtin),("plugin",plugin),("parallax",parallax)):
    f(); sleep(1200)
    z("mark",json.dumps({"name":f"h{run}{name}a"}))
    for i in range(20):
        z("hover",json.dumps({"node":f"{290+i*22},{60+i*18}"}))
    sleep(600)
    z("mark",json.dumps({"name":f"h{run}{name}b"}))
    d=json.loads(z("frames",json.dumps({"since":f"h{run}{name}a","until":f"h{run}{name}b","summary":True,"json":True})))
    print(run,name,d.get("frames"),d.get("work_ms",{}).get("p50"),d.get("work_ms",{}).get("p95"),d.get("interval_ms"),d.get("late"),flush=True)
