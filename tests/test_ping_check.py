import pytest
from ping_check import parse_ping, check


def test_parse_good():
    with open("tests/ping_good.txt") as f:
        loss, avg = parse_ping(f.read())
    assert loss == 0
    assert avg is not None


def test_parse_host_down():
    with open("tests/ping_down.txt") as f:
        loss, avg = parse_ping(f.read())
    assert loss == 100
    assert avg is None


def test_parse_garbage():
    with pytest.raises(ValueError):
        parse_ping("nothing useful here")


def test_check_pass():
    assert check(0, 10.0) == "PASS"


def test_check_fail_high_latency():
    assert check(0, 120.0) == "FAIL"


def test_check_fail_host_down():
    assert check(100, None) == "FAIL"
