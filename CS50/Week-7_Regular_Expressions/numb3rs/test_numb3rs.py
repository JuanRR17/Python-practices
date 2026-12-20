import pytest
from numb3rs import validate

@pytest.mark.parametrize("ip", [
    "0.0.0.0",
    "255.255.255.255",
    "123.123.123.123",
    "140.247.235.144",
    "127.0.0.1",
    ])
def test_validate_valid(ip):
    # Act and Assert
    assert validate(ip) == True

@pytest.mark.parametrize("ip",[
    "cat",
    "256.256.256.256",
    "-1.-1.-1.-1",
    "1.2.3.1100",
    "12.153.125",
    "123.123.123.123.123",
    "000.001.010.100",
    "256.255.255.255",
    "61.128.256.512",
    "8.8.8",
    "10.10.10.10.10",
    "2001:0db8:85a3:0000:0000:8a2e:0370:7334",
    "1.1.1.11111",
    "1.2.3.4.5"
    ])
def test_validate_invalid(ip):
    # Act and Assert

    assert validate(ip) == False