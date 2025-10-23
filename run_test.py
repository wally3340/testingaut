import pytest

# Lista de archivos de pruebas a ejecutar
test_files = [
    "tests/test_login.py",
    "tests/test_titulo.py",
    "tests/test_inventory.py",
    "tests/test_carrito.py",
]

# Argumentos para pytest
pytest_args = test_files + [
    "--html=report.html",
    "--self-contained-html",
    "-v"
]

# Ejecutar pytest
pytest.main(pytest_args)
