"""Linux-only experiment. Changes only this process's comm and restores it."""
import ctypes, json, os, platform
from pathlib import Path

def run():
    libc = ctypes.CDLL(None, use_errno=True)
    PR_SET_NAME, PR_GET_NAME = 15, 16
    original = ctypes.create_string_buffer(16)
    if libc.prctl(PR_GET_NAME, ctypes.byref(original), 0, 0, 0): raise OSError(ctypes.get_errno())
    results=[]
    try:
        for name in ['plain','two words','right)paren','left(paren','both() ends','line\nbreak','end)','a) b) c','1234567890123456789']:
            if libc.prctl(PR_SET_NAME, ctypes.c_char_p(name.encode()), 0, 0, 0): raise OSError(ctypes.get_errno())
            raw=Path('/proc/self/stat').read_text()
            left=raw.index('('); right=raw.rindex(')'); tail=raw[right+1:].split()
            expected=Path('/proc/self/comm').read_text().removesuffix('\n')
            split=raw.split()
            naive=split[1][1:-1] == expected and split[21] == tail[19]
            results.append(dict(requested=name,observed=expected,naive=naive,delimiter=(raw[left+1:right]==expected and len(tail)>=20 and tail[19].isdigit())))
    finally: libc.prctl(PR_SET_NAME, ctypes.byref(original), 0, 0, 0)
    return {'experiment':'Procstat Delimiter Trial 01','kernel':platform.release(),'architecture':platform.machine(),'cases':results}
if __name__=='__main__': print(json.dumps(run(),indent=2))
