import pytest
from thermostst import Thermostat
@pytest.fixture
def thermostat():
    smartthermostat = Thermostat()
    return smartthermostat

def test_default_setting(thermostat):
    assert thermostat.current_temp == 22
    assert thermostat.mode == 'auto'

def test_valid_temperature_change(thermostat):
    thermostat.set_temprature(26)
    assert thermostat.current_temp == 26
    thermostat.set_mode('cool')
    assert thermostat.mode == 'cool'

def test_invalid_temperature_raise_error(thermostat):
    thermostat_valid_status = thermostat.set_temprature(45)
    assert thermostat_valid_status == ValueError
    thermostat_valid_status = thermostat.set_temprature(9)
    assert thermostat_valid_status == ValueError
