import itertools, tempfile, contextlib, io, collections,json
from pathlib import Path
import two_handle as test
results=[]
with tempfile.TemporaryDirectory() as directory:
 lib=test.load_rank_library(directory)
 for level,d,p,t in [(4,2,17,4),(6,2,13,4),(6,3,13,4)]:
  assert pow(t,level,p)==1 and all(pow(t,j,p)!=1 for j in range(1,level))
  bins=collections.defaultdict(list)
  for labels in itertools.product(range(level//d),repeat=4):
   scalars=[pow(t,j,p) for j in labels]
   params=(d,2,p,pow(t,level//d,p),2*level,[1,1],[],3*d*d,100,scalars)
   with contextlib.redirect_stdout(io.StringIO()):r,n,v=test.run_case(str(labels),params,lib)
   expected = (10 if (labels[0]*labels[1]+labels[2]*labels[3])%2 else 12) if level==4 else (26 if d==3 and not any(labels) else 3*d*d)
   assert r==expected
   bins[n-r-v].append(labels)
   results.append({'level':level,'central_order':d,'prime':p,'primitive_level_root':t,'scalar_labels':labels,'rank':r,'cochain_variables':n,'coboundary_dimension':v,'remaining_quotient_dimension':n-r-v})
  print('level',level,'central order',d,'residual dimensions/counts',{k:len(v) for k,v in bins.items()},flush=True)
  for k,v in bins.items():print(' residual',k,'labels',v,flush=True)
Path(__file__).with_name('scalar_results.json').write_text(json.dumps(results,indent=2))
