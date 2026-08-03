from math import isnan, isclose, sin, cos, sqrt

from differentiate import Dn
from root import Secant


def test_dn_central_difference_polynomial():
    # d/dx x^2 at 3 is 6
    approx = Dn(lambda x: x * x, 3, 1e-6)
    assert isclose(approx, 6.0, rel_tol=1e-6, abs_tol=1e-6)


def test_dn_central_difference_sin():
    # d/dx sin(x) at 0 is cos(0) = 1
    approx = Dn(sin, 0, 1e-6)
    assert isclose(approx, 1.0, rel_tol=1e-6, abs_tol=1e-6)


def test_dn_central_difference_cubic():
    # d/dx x^3 at 2 is 12
    approx = Dn(lambda x: x ** 3, 2, 1e-6)
    assert isclose(approx, 12.0, rel_tol=1e-5, abs_tol=1e-5)


def test_secant_simple_root():
    root = Secant(lambda x: x * x - 2, 1.5, 100)
    assert isclose(root, sqrt(2), rel_tol=1e-8, abs_tol=1e-8)


def test_secant_constant_function_returns_nan():
    # fx0 == fx1 on the initial step; must not raise ZeroDivisionError
    result = Secant(lambda x: 5.0, 0.0, 100)
    assert isnan(result)


def test_secant_linear_root():
    root = Secant(lambda x: 2 * x - 4, 0.0, 100)
    assert isclose(root, 2.0, rel_tol=1e-8, abs_tol=1e-8)
