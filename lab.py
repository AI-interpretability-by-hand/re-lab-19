"""19 · Reading an edge in an attribution graph"""
import json


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def lab19(rng):
    """An attribution edge can feed a thresholded nonlinear unit."""
    weight = dot([.75, .25], [1, 2*(-.5)])
    rows = []
    for a in (2, 1.5, 1.3, 0):
        edge = a*weight
        z = edge+.3+.1-.6
        # TODO logit · See README.md for the exercise.
        rows.append(dict(activation=a, edge=edge, input=z, logit=todo("logit")))
    return rows


if __name__ == "__main__":
    result = lab19(None)
    print(json.dumps(result, indent=2, allow_nan=False))
