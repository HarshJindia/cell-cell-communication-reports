"""QC and presentation of precomputed directional group-level summaries."""

import numpy as np
import pandas as pd


def communication_matrix(table):
    """Return a sender-by-receiver score matrix and presence indicator.

    Absent observations remain NaN; explicitly measured zeros remain zero.
    Duplicate pairs must be resolved upstream, not silently averaged.
    """
    columns = ['sender', 'receiver', 'score']
    if not set(columns) <= set(table.columns):
        raise ValueError('Expected sender, receiver, score columns')
    data = table[columns].copy()
    if data.empty or data[['sender', 'receiver']].isna().any().any():
        raise ValueError('Expected at least one labeled observation')
    if data[['sender', 'receiver']].astype(str).apply(lambda s: s.str.strip().eq('')).any().any():
        raise ValueError('Empty group label')
    if data.duplicated(['sender', 'receiver']).any():
        raise ValueError('Duplicate sender–receiver pair')
    data['score'] = pd.to_numeric(data.score, errors='raise')
    if not np.isfinite(data.score).all():
        raise ValueError('Scores must be finite; omit unobserved pairs')
    matrix = data.pivot(index='sender', columns='receiver', values='score').sort_index().sort_index(axis=1)
    return matrix, matrix.notna()
