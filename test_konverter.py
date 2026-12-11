from konverter import celcius_ke_fahrenheit
import pytest

def test_konversi_titik_beku():
	assert celcius_ke_fahrenheit(0) == 32

def test_konversi_ke_fahrenheit():
	assert celcius_ke_fahrenheit(100) == 212

def test_input_non_numerik():
	with pytest.raises(TypeError):
		celcius_ke_fahrenheit("bukan angka")

