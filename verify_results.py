from pathlib import Path
import csv,json,hashlib,itertools,re
import numpy as np
from zipfile import ZipFile
from tempfile import TemporaryDirectory

out=Path(__file__).resolve().parent
temporary = TemporaryDirectory(prefix='paper3-check-')
for archive_name in ('cohort-and-folds.zip', 'fixed-results.zip', 'nested-results.zip'):
    with ZipFile(out / archive_name) as archive:
        archive.extractall(temporary.name)
d = Path(temporary.name) / 'results/datasets/568172d7bfe313b06702'
b=d/'bayesian_paper/70a5b768de697e49';e=d/'bayesian_extension/5fc23be127449b93'
read=lambda p:list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
manifest=read(d/'manifest.csv');byid={r['row_id']:r for r in manifest}
assert len(manifest)==30357 and len(set(r['reciter'] for r in manifest))==310
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(d/'manifest.csv')=='a9d58ce7f7c93b263028995699d699eb90e714cdd91aedc25b2cc70f4ae16b11'
labels=['S'+str(i) for i in range(1,11)]
def metrics(rows):
 y=np.array([labels.index(r['label']) for r in rows]);pr=np.array([[float(r['p_'+x]) for x in labels] for r in rows]);pr=pr/pr.sum(1,keepdims=True)
 pred=np.array([labels.index(r['prediction']) for r in rows]);c=np.zeros((10,10));np.add.at(c,(y,pred),1);den=c.sum(0)+c.sum(1);f=np.divide(2*c.diagonal(),den,out=np.zeros(10),where=den>0)
 acc=np.mean(y==pred);conf=pr.max(1);correct=pr.argmax(1)==y;ece=0
 for k in range(10):
  m=(conf>=k/10)&(conf<((k+1)/10) if k<9 else conf<=1)
  if m.any():ece+=m.mean()*abs(conf[m].mean()-correct[m].mean())
 one=np.eye(10)[y]
 return [acc*100,f.mean()*100,-np.log(np.maximum(pr[np.arange(len(y)),y],1e-15)).mean(),np.sum((pr-one)**2,1).mean(),conf.mean()*100,ece]
s=(out/'expected-tables.md').read_text(encoding='utf-8');tables=[];cur=[]
for line in s.splitlines()+['']:
 if line.startswith('|'):cur.append([x.strip() for x in line.strip('|').split('|')])
 elif cur:tables.append(cur);cur=[]
checks=[]
def check(name,expected,actual,dec=2):
 assert abs(float(expected)-float(actual))<.51*10**(-dec),(name,expected,actual)
 checks.append({'check':name,'manuscript':str(expected),'recomputed':float(actual)})
fixed=read(b/'predictions.csv');outer=read(e/'outer_predictions.csv');partial=read(e/'partial_evidence_predictions.csv')
for rows in [fixed,outer]:
 for r in rows:
  orig=byid[r['row_id']];assert r['label']==orig['label'] and r['reciter']==orig['reciter'] and r['test_fold']==orig['test_fold']
for r in tables[0][2:]:
 model={'TAN':'TAN','Candidate-set logistic regression':'Candidate_LogisticRegression','MB naive Bayes':'MB_NaiveBayes','Learned BIC network':'LearnedBN','MB logistic regression':'MB_LogisticRegression','Naive Bayes':'NaiveBayes'}[r[0]]
 rows=[x for x in fixed if x['model']==model];assert len(rows)==30357 and len(set(x['row_id'] for x in rows))==30357
 vals=metrics(rows)
 for name,ex,ac in zip(['accuracy','macro_F1'],r[1:],vals[:2]):check(model+' '+name,ex,ac)
prior=[]
priors={}
for f in range(1,6):
 train=[r for r in manifest if int(r['test_fold'])!=f];priors[f]=np.array([sum(r['label']==x for r in train) for x in labels])/len(train)
for r in manifest:
 p=priors[int(r['test_fold'])];prior.append(dict(r,prediction=labels[int(p.argmax())],**{'p_'+x:str(p[i]) for i,x in enumerate(labels)}))
for r in tables[1][2:]:
 model={'Training-fold class prior':None,'Naive Bayes':'NaiveBayes','TAN':'TAN','BIC network':'BN_BIC','BDeu network':'BN_BDeu'}[r[0]]
 rows=prior if model is None else [x for x in outer if x['model']==model];assert len(rows)==30357
 vals=metrics(rows)
 for i,(ex,ac) in enumerate(zip(r[1:],vals)):check(r[0]+' metric '+str(i),ex,ac,2 if i in [0,1,4] else 3)
for r in tables[3][2:]:
 frac=float(r[0])/100
 for i,model in enumerate(['TAN','BN_BIC','BN_BDeu']):
  rows=[x for x in partial if x['model']==model and float(x['observed_fraction'])==frac];assert len(rows)==1000 and len(set(x['row_id'] for x in rows))==1000
  vals=metrics(rows)
  for j,v in enumerate([vals[1],vals[2],vals[3]]):check(model+' evidence '+str(frac)+' '+str(j),r[1+i*3+j],v,2 if j==0 else 3)
def sets(path):
 j=json.loads(path.read_text());ix=j['preprocessing']['indices'];parents=j['model']['parents'];cl=0;pa=set(parents[cl]);kids={i for i,p in enumerate(parents) if cl in p};blank=pa|kids|{p for k in kids for p in parents[k]};blank.discard(cl)
 return set(ix),{ix[i-1] for i in blank}
def jac(a,b):return len(a&b)/len(a|b) if a|b else 1
for row in tables[2][2:]:
 f=int(row[0]);ss=[sets(e/f'fold_{f}/bootstrap/replicate_{i:03d}/model.json') for i in range(20)];full=sets(e/f'fold_{f}/outer/BN_BIC/model.json')
 vals=[np.mean([jac(a[k],b[k]) for a,b in itertools.combinations(ss,2)]) for k in [0,1]]+[np.mean([jac(a[k],full[k]) for a in ss]) for k in [0,1]]
 for i,(ex,ac) in enumerate(zip(row[1:],vals)):check('stability fold '+str(f)+' '+str(i),ex,ac,3)
print(json.dumps({'status': 'PASS', 'numeric_checks': len(checks)}))
temporary.cleanup()
