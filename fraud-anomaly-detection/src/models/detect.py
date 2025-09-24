
import argparse, numpy as np, pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
def main(data, artifacts):
    artifacts=Path(artifacts); artifacts.mkdir(parents=True, exist_ok=True)
    df=pd.read_csv(data); X=df[["amount","merchant","country","hour"]].astype(float)
    X=StandardScaler().fit_transform(X)
    iso=IsolationForest(random_state=42, contamination=0.02); iso.fit(X)
    score=-iso.score_samples(X); out=df.copy(); out["score"]=score; out.to_csv(artifacts/"scored.csv", index=False)
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--data", type=str, default="data/tx.csv"); p.add_argument("--artifacts", type=str, default="artifacts"); a=p.parse_args(); main(a.data,a.artifacts)
