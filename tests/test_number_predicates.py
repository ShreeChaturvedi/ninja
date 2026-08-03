from number import Fibonacci, Factors, GCD, LCM, NarcissisticQ, PrimeQ, Primes


def test_prime_q():
    assert PrimeQ(2) is True
    assert PrimeQ(3) is True
    assert PrimeQ(17) is True
    assert PrimeQ(1) is False
    assert PrimeQ(4) is False
    assert PrimeQ(15) is False
    assert PrimeQ(0) is False
    assert PrimeQ(-7) is False


def test_primes():
    assert Primes(10) == [2, 3, 5, 7]
    assert Primes(2) == [2]
    assert Primes(1) == []
    assert Primes(0) == []
    assert Primes(-5) == []
    assert Primes(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_narcissistic_q():
    assert NarcissisticQ(153) is True
    assert NarcissisticQ(370) is True
    assert NarcissisticQ(9474) is True
    assert NarcissisticQ(1) is True
    assert NarcissisticQ(10) is False
    assert NarcissisticQ(0) is False
    assert NarcissisticQ(-153) is False


def test_gcd_lcm():
    assert GCD(54, 24) == 6
    assert GCD(0, 5) == 5
    assert LCM(4, 6) == 12
    assert LCM(0, 5) == 0


def test_fibonacci():
    assert Fibonacci(0) == 0
    assert Fibonacci(1) == 1
    assert Fibonacci(10) == 55


def test_factors():
    assert set(Factors(12)) == {1, 2, 3, 4, 6, 12}
    assert Factors(1) == [1]
    assert Factors(0) == []
