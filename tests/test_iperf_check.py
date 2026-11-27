import pytest
from iperf_check import parse_result


def test_good_run():
    with open("tests/good_run.json") as f:
        loss, jitter = parse_result(f.read())
    assert loss == 0
    assert jitter < 1


def test_iperf_error():
    with pytest.raises(ValueError):
        parse_result('{"error": "unable to connect to server"}')



def test_garbage_input():
    with pytest.raises(ValueError):
        parse_result("this is not json")
