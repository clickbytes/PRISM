"""Synthetic fixture only; see PLAN.md. No empirical covariance or physical claim."""
import json, sys
import numpy as np
import scipy
from scipy.optimize import root

A,B,K,R=0.04654,0.03046,0.93299,27.33
J4=np.array([[A,B,0,-1,0],[.5-A,-B,0,0,0],[-A,-B,1+K,0,-K],[0,0,0,0,1.]],dtype=np.float64)
J5=np.vstack([J4,[.5/(1+R)-A,.5*R/(1+R)-B,0,0,0]])
def obs(t):
    x,s,d,e,z=t
    n=np.exp(A*x+B*s)
    p=np.exp(x/2)
    electron=np.exp(e)
    split=(1+K)*np.exp(d)-K*np.exp(z)
    kaon=np.sqrt((np.exp(x)+R*np.exp(s))/(1+R))
    return np.log([n/electron,p/n,split/n,np.exp(z),kaon/n])
def svd(j):
    _,sig,vt=np.linalg.svd(j,full_matrices=True)
    tol=1e-10*sig[0]
    rank=int(np.count_nonzero(sig>tol))
    return {"singular_values":sig.tolist(),"tolerance":float(tol),"rank":rank,"null_basis":vt[rank:].tolist()}
f4,f5,dup=svd(J4),svd(J5),svd(np.vstack([J4,J4[0]]))
assert (f4['rank'],f5['rank'],dup['rank'])==(4,5,4)
v=np.array(f4['null_basis'][0]);v/=v[1]
res=float(np.max(np.abs(J4@v)));assert res<1e-10
fd=[]
for h in [1e-3,1e-4,1e-5,1e-6]:
    j=np.column_stack([(obs(h*e)-obs(-h*e))/(2*h) for e in np.eye(5)])
    np.testing.assert_allclose(j,J5,rtol=1e-6,atol=1e-8)
    fd.append({"step":h,"max_absolute_error":float(np.max(np.abs(j-J5)))})
scans=[]
for delta in [-.05,-.01,.01,.05]:
    linear=delta*v
    def theta(q): return np.insert(q,1,delta)
    result=root(lambda q: obs(theta(q))[:4],np.delete(linear,1),tol=1e-11)
    nonlinear=theta(result.x); y=obs(nonlinear)
    err=float(np.max(np.abs(y[:4])))
    assert result.success or err<1e-12
    assert err<1e-9
    scans.append({"strange_log_offset":delta,"linear_max_log_residual":float(np.max(np.abs(obs(linear)[:4]))),"solved_theta":nonlinear.tolist(),"solved_log_observables":y.tolist(),"solved_max_log_residual":err,"kaon_percent":float(100*np.expm1(y[4])),"root_success":bool(result.success)})
print(json.dumps({"status":"PASS_SYNTHETIC_PREFLIGHT","environment":{"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__,"precision":"float64 CPU"},"fixture":{"a":A,"b":B,"k":K,"r":R,"covariance":None},"J4":J4.tolist(),"J5":J5.tolist(),"svd4":f4,"svd5":f5,"duplicate_control":dup,"null_strange_normalized":v.tolist(),"null_residual_inf":res,"finite_differences":fd,"scans":scans,"R00_R01_closed":False},indent=2,allow_nan=False))
