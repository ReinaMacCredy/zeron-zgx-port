import ctypes, json, sys, subprocess
class R(ctypes.Structure):
    _fields_ = [("uuid", ctypes.c_ubyte * 16)] + [(n, ctypes.c_uint64) for n in (
        "user","system","pkg_idle_wkups","interrupt_wkups","pageins","wired","resident","phys_footprint",
        "start_abs","exit_abs","child_user","child_system","child_idle","child_int","child_pageins","child_elapsed",
        "read","written","q_default","q_maint","q_bg","q_util","q_legacy","q_ui","q_inter",
        "billed_sys","serviced_sys","logical_writes","lifetime_max_fp","instructions","cycles","billed_energy",
        "serviced_energy","interval_max_fp","runnable_time")]
lib = ctypes.CDLL("/usr/lib/libSystem.dylib")
def take(pid):
    r = R()
    if lib.proc_pid_rusage(pid, 4, ctypes.byref(r)) != 0:
        raise OSError(ctypes.get_errno(), f"proc_pid_rusage {pid}")
    out = {n: getattr(r, n) for n, _ in R._fields_[1:]}
    ps = subprocess.run(["ps","-o","rss=,cputime=","-p",str(pid)],capture_output=True,text=True).stdout.split()
    out["ps_rss_kb"] = int(ps[0]); out["ps_cputime"] = ps[1]
    return out
if __name__ == "__main__":
    print(json.dumps(take(int(sys.argv[1]))))
