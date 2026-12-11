def celcius_ke_fahrenheit(celcius):
	"""Mengonversi suhu dari Celcius ke Fahrenheit."""
	if not isinstance(celcius, (int, float)):
		raise TypeError("Input harus berupa angka.")
	return (celcius * 9/5) + 32
