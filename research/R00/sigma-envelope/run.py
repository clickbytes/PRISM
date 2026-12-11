import json,sys
import numpy as np
import sympy as sp
M=938.27208943+1.29333251/2
ac,bc=43.7/M,28.6/M
ab=( (43.7-2*3.6)/M,(43.7+2*3.6)/M )
bb=( (28.6-2*9.3)/M,(28.6+2*9.3)/M )
rb,kb=(25.,30.),(.5,1.5)
def matrices(a,b,r,k):
    a,b,r,k=np.broadcast_arrays(a,b,r,k)
    j=np.zeros(a.shape+(5,5));j[...,0,0]=a;j[...,0,1]=b;j[...,0,3]=-1
    j[...,1,0]=.5-a;j[...,1,1]=-b
    j[...,2,0]=-a;j[...,2,1]=-b;j[...,2,2]=1+k;j[...,2,4]=-k
    j[...,3,4]=1;j[...,4,0]=.5/(1+r)-a;j[...,4,1]=.5*r/(1+r)-b
    return j
def calculate(a,b,r,k):
    j=matrices(a,b,r,k); x=b/(.5-a)
    v=np.stack([x,np.ones_like(x),x/(2*(1+k)),x/2,np.zeros_like(x)],axis=-1)
    response=r*(1-x)/(2*(1+r))
    det=r*(1+k)*(1-2*(a+b))/(4*(1+r))
    y=np.einsum('...ij,...j->...i',j,v)
    np.testing.assert_allclose(y[...,:4],0,atol=1e-10,rtol=0)
    np.testing.assert_allclose(y[...,4],response,atol=1e-10,rtol=0)
    np.testing.assert_allclose(np.linalg.det(j),det,atol=1e-10,rtol=0)
    s4=np.linalg.svd(j[...,:4,:],compute_uv=False);s5=np.linalg.svd(j,compute_uv=False)
    assert np.all((s4>1e-10*s4[...,0,None]).sum(axis=-1)==4)
    assert np.all((s5>1e-10*s5[...,0,None]).sum(axis=-1)==5)
    S=.01; X=x*S; E=X/2; D=np.log((np.exp(E)+k)/(1+k));Z=np.zeros_like(X)
    n=np.exp(a*X+b*S); p=np.exp(X/2); e=np.exp(E); split=(1+k)*np.exp(D)-k;kaon=np.sqrt((np.exp(X)+r*np.exp(S))/(1+r))
    residual=np.max(np.abs(np.stack([np.log(n/e),np.log(p/n),np.log(split/n),Z],axis=-1)))
    assert residual<1e-9
    shift=100*(kaon/n-1)
    expected=100*(np.sqrt((1+r*np.exp(S-X))/(1+r))-1)
    np.testing.assert_allclose(shift,expected,rtol=0,atol=1e-10)
    return response,det,s5[...,-1],shift,float(residual),float(np.max(np.abs(y[...,:4])))
A,B,R,K=np.meshgrid(*(np.linspace(*bounds,21) for bounds in (ab,bb,rb,kb)),indexing='ij')
res=calculate(A,B,R,K)
cen=calculate(ac,bc,27.33,.93299)
# Monotonicity gives exact box extrema for the response and finite shift.
lo=calculate(ab[1],bb[1],rb[0],kb[0]);hi=calculate(ab[0],bb[0],rb[1],kb[0]);
for i in [0,3]:
    np.testing.assert_allclose([np.min(res[i]),np.max(res[i])],[lo[i],hi[i]],atol=1e-10,rtol=0)
neg=matrices(.2,.3,27.33,.93299);s=np.linalg.svd(neg,compute_uv=False);assert np.count_nonzero(s>s[0]*1e-10)==4
pos=calculate(.04654,.03046,27.33,.93299)
# Exact symbolic determinant (not just numerical grid check).
a,b,r,k=sp.symbols('a b r k');j=sp.Matrix([[a,b,0,-1,0],[sp.Rational(1,2)-a,-b,0,0,0],[-a,-b,1+k,0,-k],[0,0,0,0,1],[1/(2*(1+r))-a,r/(2*(1+r))-b,0,0,0]])
assert sp.simplify(j.det()-r*(1+k)*(1-2*(a+b))/(4*(r+1)))==0
out={'status':'PASS_SOURCE_ANCHORED_SCENARIO_NOT_EMPIRICAL','environment':{'python':sys.version.split()[0],'numpy':np.__version__,'sympy':sp.__version__},'grid_points':int(A.size),'mass_reference_MeV':M,'a_b_center':[ac,bc],'boxes':{'a':ab,'b':bb,'r':rb,'k':kb},'central':{'null_light_to_strange':bc/(.5-ac),'kaon_log_sensitivity':float(cen[0]),'det':float(cen[1]),'min_singular':float(cen[2]),'kaon_percent_at_strange_log_0.01':float(cen[3])},'ranges':{n:[float(np.min(res[i])),float(np.max(res[i]))] for i,n in enumerate(['kaon_log_sensitivity','det','min_singular_grid','kaon_percent_at_strange_log_0.01'])},'max_nonlinear_log_residual':res[4],'max_linear_null_residual':res[5],'rank4_everywhere':True,'rank5_everywhere':True,'negative_control_rank':4,'positive_fixture_sensitivity':float(pos[0]),'covariance':None,'R00_R01_closed':False}
print(json.dumps(out,indent=2,allow_nan=False))
