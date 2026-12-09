"""Build the offline PCA and t-SNE teaching example from sklearn's digits dataset."""
import json
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from threadpoolctl import threadpool_limits

data = load_digits()
rng = np.random.default_rng(2026)
indices = np.sort(np.concatenate([
    rng.choice(np.flatnonzero(data.target == digit), 55, replace=False)
    for digit in range(10)
]))
images, labels = data.data[indices], data.target[indices]
selected = [int(np.flatnonzero(labels == digit)[10]) for digit in range(10)]
counts = [1, 4, 8, 16, 32, 64]

with threadpool_limits(limits=2):
    pca = PCA(n_components=64, svd_solver="full")
    scores = pca.fit_transform(images)
    views = {}
    for perplexity, seed in ((5, 17), (30, 17), (60, 17), (30, 43)):
        embedding = TSNE(n_components=2, perplexity=perplexity, init="random", random_state=seed,
                         max_iter=1000, learning_rate="auto").fit_transform(images)
        views[f"{perplexity} / {seed}"] = np.round(embedding, 4).tolist()

reconstructions = {}
for k in counts:
    approximated = scores[selected, :k] @ pca.components_[:k] + pca.mean_
    reconstructions[str(k)] = {
        "variance": round(100 * float(pca.explained_variance_ratio_[:k].sum()), 1),
        "images": approximated.round(3).tolist(),
        "rmse": np.sqrt(((approximated - images[selected]) ** 2).mean(axis=1)).round(2).tolist(),
    }

def neighbors(points, focus):
    squared = ((points - points[focus]) ** 2).sum(axis=1)
    squared[focus] = np.inf
    return np.argsort(squared, kind="stable")[:5].tolist()

payload = {
    "labels": labels.tolist(),
    "selected": selected,
    "originalNeighbors": [neighbors(images, i) for i in selected],
    "originals": images[selected].astype(int).tolist(),
    "meanImage": pca.mean_.tolist(),
    "components": counts,
    "reconstructions": reconstructions,
    "embeddings": {"PCA": scores[:, :2].round(4).tolist(), **views},
    "pcaAxes": (100 * pca.explained_variance_ratio_[:2]).round(1).tolist(),
}
assert all(value["variance"] <= 100 for value in reconstructions.values())
assert reconstructions["64"]["rmse"] == [0] * 10
output = Path(__file__).resolve().parents[1] / "data" / "pca-digits.json"
output.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
print(f"{len(images)} digits, {len(views)} t-SNE fits, {len(counts)} reconstruction sizes")
