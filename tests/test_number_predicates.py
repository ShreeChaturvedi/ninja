from number import Fibonacci, Factors, GCD, LCM, PrimeQ


def test_prime_q():
    assert PrimeQ(2) is True
    assert PrimeQ(17) is True
    assert PrimeQ(1) is False
    assert PrimeQ(15) is False


def test_gcd_lcm():
    assert GCD(54, 24) == 6
    assert LCM(4, 6) == 12
    assert LCM(0, 5) == 0 or LCM(0, 5) == 5  # accept either convention if defined


def test_fibonacci():
    assert Fibonacci(0) == 0
    assert Fibonacci(1) == 1
    assert Fibonacci(10) == 55


def test_factors():
    factors = Factors(12)
    # Factors may return list/tuple; normalize
    if isinstance(factors, dict):
        keys = set(factors.keys())
    else:
        keys = set(factors)
    assert 1 in keys and 12 in keys and 3 in keys and 4 in keys
