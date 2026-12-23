"""Reproduce the separate Venue Types competition entry. No uploads."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from catboost import CatBoostClassifier
from scipy.spatial import cKDTree
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import OneHotEncoder

out = Path(__file__).resolve().parent
data = out.parent / "data"
train = pd.read_csv(data / "VenueTypesID.shuf.lrn.csv")
test = pd.read_csv(data / "VenueTypesID.shuf.tes.csv")
x = train.drop(columns=["ID", "class"])
y = train["class"].to_numpy()
xt = test[x.columns]
cats = list(x.select_dtypes("object"))
nums = list(x.select_dtypes("number"))
dev, hold = train_test_split(
    np.arange(len(y)), test_size=0.2, stratify=y, random_state=42
)
folds = [
    (dev[a], dev[b])
    for a, b in StratifiedKFold(5, shuffle=True, random_state=42).split(dev, y[dev])
]


def score(idx, pred):
    return round(f1_score(y[idx], pred, average="macro"), 5), round(
        accuracy_score(y[idx], pred), 5
    )


types = ["restaurant", "cafe", "fast-food", "bar-pub"]


def local_features(ref, labels, query):
    # Retrieve candidate neighbors from the fit partition. Omit each row itself.
    coords = ["dist-bus-stop-m", "dist-tram-stop-m", "dist-station-m", "n-all-2000m"]
    z = query[coords].to_numpy(dtype=float)
    z[:, 3] /= 2
    distance, idx = cKDTree(z[: len(ref)]).query(z, k=48)
    near = idx != np.arange(len(query))[:, None]
    count = {}
    loss = np.minimum(distance / 70, 4)
    for radius in ["100m", "500m"]:
        names = [f"n-{t}-{radius}" for t in types]
        count[radius] = query[names].to_numpy(dtype=float)
        other = query.filter(regex="-" + radius + "$").drop(
            columns=names + ["n-all-" + radius]
        )
        u = np.sqrt(other.to_numpy())
        loss += np.sqrt(((u[idx] - u[:, None]) ** 2).sum(2)) / (
            3 if radius == "100m" else 4
        )
    loss[~near] = 1e6
    cols = {"nearest": loss.min(1)}
    for radius, v in count.items():
        # A nearby venue's counts describe the surroundings from another viewpoint.
        delta = v[idx] - v[:, None]
        raw = np.sign(delta)
        adjusted = delta + np.eye(4)[labels[idx] - 1]
        confidence = np.exp(-loss * (2.5 if radius == "100m" else 1.65))
        w = confidence / (confidence.sum(1, keepdims=True) + 0.004)
        for tag, values in [
            ("delta", raw),
            ("adjusted", np.sign(adjusted)),
            ("match", np.exp(-np.abs(adjusted[:, :, None, :] - np.eye(4)).sum(3))),
        ]:
            vote = (w[:, :, None] * values).sum(1)
            for i, t in enumerate(types):
                cols[f"{tag}-{radius}-{t}"] = vote[:, i]
    return pd.DataFrame(cols)


def evidence(raw, labels):
    # Rank neighbors separately at each radius using transit and amenity similarity.
    coords = raw[
        ["dist-bus-stop-m", "dist-tram-stop-m", "dist-station-m", "n-all-2000m"]
    ].to_numpy(float)
    coords[:, 3] /= 3
    dist, ix = cKDTree(coords[: len(labels)]).query(coords, k=64)
    dist[ix == np.arange(len(raw))[:, None]] = 1e6
    cols = []
    mismatch = []
    counts = []
    neighbor_type = np.eye(4)[labels[ix] - 1]
    for radius in ["100m", "500m"]:
        names = [f"n-{t}-{radius}" for t in types]
        v = raw[names].to_numpy(float)
        counts.append(v)
        z = (
            raw.filter(regex="-" + radius + "$")
            .drop(columns=names + ["n-all-" + radius])
            .to_numpy(float)
        )
        q = np.sqrt(z)
        mismatch.append(np.square(q[ix] - q[:, None]).sum(2))
    for j, v in enumerate(counts):
        near = v[ix]
        delta = near - v[:, None]
        # Include the known reference type when comparing the local inventories.
        diff = delta + neighbor_type
        base = (
            dist / (75 if j == 0 else 230)
            + mismatch[0] / (15 if j == 0 else 60)
            + mismatch[1] / 25
        )
        # A radius containing both centers should contain the reference venue.
        absent = (v[:, None] * neighbor_type).sum(2) == 0
        base += absent * 4
        w = np.exp(-base)
        cols.extend([w.max(1), w.sum(1)])
        for k in [1, 3]:
            weight = w**k
            weight /= weight.sum(1, keepdims=True) + 0.0001
            cols.append((weight[:, :, None] * (near == 0)).sum(1))
            cols.append((weight[:, :, None] * np.clip(diff, -2, 2)).sum(1))
        # A count difference of one in a rare category is more informative.
        variance = 0.15 + (1 - np.exp(-dist[:, :, None] / [110, 480][j])) * (
            0.5 + near + v[:, None]
        )
        support = (diff - 0.5) / variance
        support[near == 0] = -6
        cols.append((w[:, :, None] * support).sum(1))
        closest = np.argmin(base, axis=1)
        cols.append(diff[np.arange(len(v)), closest])
        for a in range(4):
            quality = np.abs(diff - np.eye(4)[a]).sum(2)
            cols.append((base + quality).min(1))
    return np.column_stack(cols)


def predict(a, target, extended=True):
    # Reference rows come first. The tree and encoder fit only those rows.
    raw = pd.concat([x.iloc[a], target], ignore_index=True)
    enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    enc.fit(x.iloc[a][cats])
    hours = raw["closes-at-h"] - raw["opens-at-h"]
    blocks = [
        raw[nums],
        enc.transform(raw[cats]),
        hours,
        local_features(x.iloc[a], y[a], raw),
    ]
    if extended:
        blocks.append(evidence(raw, y[a]))
    values = np.column_stack(blocks)
    model = CatBoostClassifier(
        iterations=350 if extended else 360,
        depth=6,
        learning_rate=0.1 if extended else 0.09,
        random_seed=17 if extended else 42,
        thread_count=5,
        allow_writing_files=False,
        verbose=False,
    )
    model.fit(values[: len(a)], y[a])
    return model.predict_proba(values[len(a) :])


def decide(prob, a, power=0.45):
    # Discount common classes using frequencies from the training partition only.
    frequency = np.bincount(y[a])[1:] / len(a)
    return (prob / frequency**power).argmax(1) + 1


def validate():
    print("Variant, exponent, mean macro-F1, mean accuracy")
    for extended in [False, True]:
        probabilities = [predict(a, x.iloc[b], extended) for a, b in folds]
        for power in [0, 0.15, 0.3, 0.45, 0.6]:
            scores = [
                score(b, decide(prob, a, power))
                for (a, b), prob in zip(folds, probabilities)
            ]
            print(
                "Extended" if extended else "Local",
                power,
                np.mean(scores, axis=0).round(5),
            )
    pred = decide(predict(dev, x.iloc[hold]), dev)
    print("Holdout:", score(hold, pred))


def submit():
    full = np.arange(len(y))
    labels = decide(predict(full, xt), full)
    sample = pd.read_csv(data / "VenueTypesID.shuf.sol.ex.csv")
    submission = pd.DataFrame({"ID": test["ID"], "class": labels})
    assert submission.columns.equals(sample.columns)
    assert submission.ID.equals(sample.ID) and submission.ID.is_unique
    assert submission["class"].isin([1, 2, 3, 4]).all()
    submission.to_csv(out / "submission.csv", index=False)
    print(len(submission), "predictions written to", out / "submission.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Run the fold comparison and holdout without writing predictions.",
    )
    if parser.parse_args().validate:
        validate()
    else:
        submit()
