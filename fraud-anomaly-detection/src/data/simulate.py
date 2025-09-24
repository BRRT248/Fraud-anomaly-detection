
import argparse, numpy as np, pandas as pd
from pathlib import Path
def simulate(n=20000, seed=42):
    rng=np.random.default_rng(seed); t=np.arange(n)
    amt=np.exp(rng.normal(3,0.7,n))*(1+0.2*np.sin(t/500))
    merchant=rng.integers(0,50,n); country=rng.integers(0,10,n); hour=t%24
    anomaly=np.zeros(n,dtype=int); idx=rng.choice(n,size=int(0.01*n),replace=False)
    amt[idx]*=rng.uniform(3,8,size=len(idx)); merchant[idx]=rng.integers(50,100,len(idx)); anomaly[idx]=1
    return pd.DataFrame(dict(t=t, amount=amt, merchant=merchant, country=country, hour=hour, anomaly=anomaly))
def main(n,out):
    out=Path(out); out.parent.mkdir(parents=True, exist_ok=True); simulate(n).to_csv(out,index=False)
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--n", type=int, default=20000); p.add_argument("--out", type=str, default="data/tx.csv"); a=p.parse_args(); main(a.n,a.out)
