import pytest

import app


@pytest.mark.unit
def test_app_package_has_init() -> None:
    # Deliberate failure for Phase A Day-1 branch protection gate test.
    assert False
