"""Generate a small synthetic example of downstream communication reporting."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from communication import communication_matrix

rng = np.random.default_rng(42)
labels = ['Group A', 'Group B', 'Group C', 'Group D']
table = pd.DataFrame([(s, r, float(rng.uniform(0, 1))) for s in labels for r in labels if (s,r) != ('Group B','Group C')], columns=['sender','receiver','score'])
matrix, observed = communication_matrix(table)
out = Path('examples/output'); out.mkdir(parents=True, exist_ok=True)
table.to_csv(out/'synthetic_scores.csv', index=False)
matrix.to_csv(out/'score_matrix.csv'); observed.to_csv(out/'coverage.csv')
fig, ax = plt.subplots(figsize=(6,5), layout='constrained')
cmap = plt.get_cmap('Blues').copy(); cmap.set_bad('#dddddd')
img = ax.imshow(matrix.to_numpy(), cmap=cmap, vmin=0, vmax=1)
ax.set(xticks=range(len(matrix.columns)), xticklabels=matrix.columns,
       yticks=range(len(matrix.index)), yticklabels=matrix.index,
       xlabel='Receiver group', ylabel='Sender group', title='Synthetic directional summary')
for i in range(len(matrix.index)):
    for j in range(len(matrix.columns)):
        val = matrix.iloc[i,j]
        ax.text(j,i,'NA' if pd.isna(val) else f'{val:.2f}', ha='center', va='center', color='white' if pd.notna(val) and val>.65 else 'black')
fig.colorbar(img,ax=ax,label='Precomputed illustrative score')
plt.rcParams['svg.fonttype']='none'; plt.rcParams['svg.hashsalt']='portfolio'
fig.savefig(out/'overview.svg',metadata={'Date':None}); plt.close(fig)
