
import argparse, numpy as np, pandas as pd, matplotlib.pyplot as plt
from pathlib import Path
def main(artifacts, outdir):
    outdir=Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    df=pd.read_csv(Path(artifacts)/"scored.csv"); thr=np.quantile(df["score"],0.98); df["flag"]=(df["score"]>=thr).astype(int)
    plt.figure(); plt.plot(df["t"], df["score"], linewidth=0.8, label="score"); plt.axhline(thr, linestyle="--", label="threshold"); plt.scatter(df.loc[df["flag"]==1,"t"], df.loc[df["flag"]==1,"score"], s=5); plt.title("Anomaly Timeline"); plt.legend(); plt.tight_layout(); plt.savefig(outdir/"anomaly_timeline.png"); plt.close()
    plt.figure(); plt.hist(df["score"], bins=50); plt.title("Anomaly Score Distribution"); plt.tight_layout(); plt.savefig(outdir/"score_hist.png"); plt.close()
    pivot=df.pivot_table(index="hour", columns="country", values="score", aggfunc="mean")
    plt.figure(); plt.imshow(pivot.values, aspect="auto"); plt.title("Segment Heatmap: mean score by hour x country"); plt.colorbar(); plt.xlabel("country"); plt.ylabel("hour"); plt.tight_layout(); plt.savefig(outdir/"segment_heatmap.png"); plt.close()
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--artifacts", type=str, default="artifacts"); p.add_argument("--outdir", type=str, default="figures"); a=p.parse_args(); main(a.artifacts,a.outdir)
