import ctypes, gc, sys
S = ctypes.c_size_t
class PMC(ctypes.Structure):
    _fields_ = [("cb", ctypes.c_uint32), ("PageFaultCount", ctypes.c_uint32)] + [(n, S) for n in
                "PeakWorkingSetSize WorkingSetSize QuotaPeakPagedPoolUsage QuotaPagedPoolUsage QuotaPeakNonPagedPoolUsage QuotaNonPagedPoolUsage PagefileUsage PeakPagefileUsage".split()]
def rss():
    k32 = ctypes.windll.kernel32; ps = ctypes.windll.psapi
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    ps.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.POINTER(PMC), ctypes.c_uint32]
    m = PMC(); m.cb = ctypes.sizeof(m)
    ps.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(m), m.cb)
    return m.WorkingSetSize // 1048576
import render as R
step = int(sys.argv[1]) if len(sys.argv) > 1 else 30
for i in range(0, 966, step):
    try:
        R.quadro(i / 30)
    except MemoryError as ex:
        print("MemoryError em", i, flush=True); break
    if i % 120 == 0:
        print(i, round(i / 30, 1), "s", rss(), "MB", flush=True)
print("fim", rss(), "MB")
