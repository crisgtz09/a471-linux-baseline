"""Read-only Linux baseline checks; accepts an explicit synthetic fixture."""
import argparse
import json
from pathlib import Path

def compare(data):
    checks=[]
    for key, target, explanation in [
        ("ip_forward","0","IPv4 forwarding disabled for a non-router workstation"),
        ("accept_redirects","0","IPv4 ICMP redirects disabled"),
        ("randomize_va_space","2","Full ASLR configured"),
        ("suid_dumpable","0","Setuid core dump disabled"),
    ]:
        value=data.get(key)
        checks.append({"control":key,"observed":value,"expected":target,
                       "status":"unknown" if value is None else "matches" if value==target else "review",
                       "rationale":explanation})
    return checks

def collect():
    paths={"ip_forward":"/proc/sys/net/ipv4/ip_forward","accept_redirects":"/proc/sys/net/ipv4/conf/all/accept_redirects",
           "randomize_va_space":"/proc/sys/kernel/randomize_va_space","suid_dumpable":"/proc/sys/fs/suid_dumpable"}
    data={}
    for key, name in paths.items():
        try: data[key]=Path(name).read_text().strip()
        except OSError: data[key]=None
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--fixture",type=Path)
    mode.add_argument("--local",action="store_true")
    a=p.parse_args()
    data=json.loads(a.fixture.read_text()) if a.fixture else collect()
    print(json.dumps(compare(data),indent=2))
if __name__=="__main__":main()
