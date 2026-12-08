import logging
import pytest


@pytest.fixture
def setup_log(caplog):
    logging.warning('setup-marker')


def test_clear_keeps_other_phases_and_new_call_logs(caplog, setup_log):
    assert [r.getMessage() for r in caplog.get_records('setup')] == ['setup-marker']
    logging.warning('before-clear')
    caplog.clear()
    assert [r.getMessage() for r in caplog.get_records('setup')] == ['setup-marker']
    assert caplog.get_records('call') == []
    logging.warning('after-clear')
    assert [r.getMessage() for r in caplog.get_records('call')] == ['after-clear']


def test_clear_preserves_existing_phase_list_reference(caplog):
    saved = caplog.get_records('call')
    logging.warning('before-clear')
    caplog.clear()
    assert saved is caplog.get_records('call')
    assert saved == []
    logging.warning('after-clear')
    assert [r.getMessage() for r in saved] == ['after-clear']
