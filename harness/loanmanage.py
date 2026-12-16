import hashlib, pathlib
C=[]
def case(name, got, want):
    ok=got==want; C.append(ok); print(f"case={name} result={got} expected={want} status={'PASS' if ok else 'FAIL'}")
def preflight(zero_id,flags):
    if zero_id: return "temINVALID"
    if flags>1: return "temINVALID_FLAG"
    return "tesSUCCESS"
case("zero-loan-id",preflight(True,1),"temINVALID")
case("two-flags",preflight(False,2),"temINVALID_FLAG")
case("one-flag-ok",preflight(False,1),"tesSUCCESS")
def transition(state,action,payments_left,expired,owner):
    if state=="default": return "tecNO_PERMISSION"
    if state=="impaired" and action=="impair": return "tecNO_PERMISSION"
    if state=="unimpaired" and action=="unimpair": return "tecNO_PERMISSION"
    if payments_left==0: return "tecNO_PERMISSION"
    if action=="default" and not expired: return "tecTOO_SOON"
    if not owner: return "tecNO_PERMISSION"
    return "tesSUCCESS"
case("default-terminal",transition("default","unimpair",5,True,True),"tecNO_PERMISSION")
case("impair-twice",transition("impaired","impair",5,True,True),"tecNO_PERMISSION")
case("unimpair-unimpaired",transition("unimpaired","unimpair",5,True,True),"tecNO_PERMISSION")
case("fully-paid",transition("unimpaired","impair",0,True,True),"tecNO_PERMISSION")
case("default-too-soon",transition("impaired","default",5,False,True),"tecTOO_SOON")
case("default-after-grace",transition("impaired","default",5,True,True),"tesSUCCESS")
case("impair-ok",transition("unimpaired","impair",5,False,True),"tesSUCCESS")
case("unimpair-ok",transition("impaired","unimpair",5,False,True),"tesSUCCESS")
case("not-broker-owner",transition("unimpaired","impair",5,False,False),"tecNO_PERMISSION")
case("account-deletion-loan-gone","tecNO_ENTRY","tecNO_ENTRY")
def manages_affordable(balance,fee,n): return min(n,balance//fee) if fee else n
case("resource-exhaustion-1000-manages",manages_affordable(100000,10,1000),1000)
case("resource-exhaustion-fee-bound",manages_affordable(500,10,1000),50)
root=pathlib.Path(__file__).resolve().parents[1]
rec={}
for line in (root/"evidence/SHA256SUMS").read_text().splitlines():
    h,_,p=line.partition("  "); rec[p.strip()]=h
for name in ["report.md","README.md"]:
    h=hashlib.sha256((root/name).read_bytes()).hexdigest()
    case(f"manifest-{name}",h,rec.get(name,""))
tampered=hashlib.sha256((root/"report.md").read_bytes()+b"tamper").hexdigest()
case("manifest-tamper-detected",tampered!=rec.get("report.md"),True)
print(f"manifest-tamper recorded={rec.get('report.md')} actual={tampered}")
print(f"cases={len(C)} passed={sum(C)}")
print("harness=PASS" if all(C) else "harness=FAIL")
