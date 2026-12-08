import logging
import pytest


@pytest.fixture
def verify_clear_during_teardown(caplog):
    yield
    assert [r.getMessage() for r in caplog.get_records('call')] == ['call-marker']
    caplog.clear()
    assert [r.getMessage() for r in caplog.get_records('call')] == ['call-marker']


def test_clear_during_teardown_preserves_call_records(verify_clear_during_teardown):
    logging.warning('call-marker')
