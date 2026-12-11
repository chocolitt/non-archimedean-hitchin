import tempfile,contextlib,io,json
from pathlib import Path
import two_handle as test
results=[]
with tempfile.TemporaryDirectory() as directory:
 lib=test.load_rank_library(directory)
 for level,p,t in [(4,17,4),(6,13,4),(8,17,2),(9,19,4),(10,11,2),(12,13,2)]:
  assert pow(t,level,p)==1 and all(pow(t,j,p)!=1 for j in range(1,level))
  for d in range(2,level):
   if level%d:continue
   ranks=[]
   for k in range(level//d):
    scalars=[pow(t,k,p),1,1,1]
    params=(d,2,p,pow(t,level//d,p),2*level if level%2==0 else level,[1,1],[],3*d*d,100,scalars)
    with contextlib.redirect_stdout(io.StringIO()):r,n,v=test.run_case(f'{level}/{d}/{k}',params,lib)
    assert r == 3*d*d - (1 if d==3 and k==0 else 0)
    ranks.append(r)
    results.append({'level':level,'central_order':d,'prime':p,'primitive_level_root':t,'scalar_A1_exponent':k,'rank':r,'cochain_variables':n,'coboundary_dimension':v,'remaining_quotient_dimension':n-r-v})
   print('level',level,'centralorder',d,'A1scalar exponents',list(range(level//d)),'ranks',ranks,'fullrank',3*d*d,flush=True)
Path(__file__).with_name('normalized_results.json').write_text(json.dumps(results,indent=2))
