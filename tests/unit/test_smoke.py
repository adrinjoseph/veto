import pytest

import app


@pytest.mark.unit
def test_app_package_has_init() -> None:
    # Verifies app is a real package with __init__.py (not a namespace package).
    assert app.__file__ is not None
