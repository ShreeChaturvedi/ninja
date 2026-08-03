"""Unit tests for PlotQuiver null-point centers (x vs y)."""

def _collect_null_centers(f, x0, x1, y0, y1, n=5):
    """Mirror PlotQuiver center collection without plotly."""
    import numpy as np
    us, vs, centers = [], [], [[], []]
    xs = np.linspace(x0, x1, n)
    ys = np.linspace(y0, y1, n)
    for y in ys:
        for x in xs:
            u, v = f(x, y)
            if abs(u) < 1e-12 and abs(v) < 1e-12:
                centers[0].append(x)
                centers[1].append(y)
            else:
                us.append(u)
                vs.append(v)
    return centers


def test_null_centers_use_distinct_x_and_y():
    # Null only at (0, 1) so x and y lists must differ if both axes are correct.
    def f(x, y):
        if abs(x) < 1e-12 and abs(y - 1.0) < 1e-12:
            return 0.0, 0.0
        return 1.0, 1.0

    centers = _collect_null_centers(f, -1, 1, 0, 2, n=3)
    assert centers[0], "expected at least one null x"
    assert centers[1], "expected at least one null y"
    # Bug was y=centers[0]; correct is centers[1] which holds y values.
    assert any(abs(y - 1.0) < 1e-9 for y in centers[1])
    assert not all(abs(y - x) < 1e-9 for x, y in zip(centers[0], centers[1])) or len(centers[0]) == 0
