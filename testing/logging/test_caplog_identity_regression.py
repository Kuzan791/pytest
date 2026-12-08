import logging


def test_clear_preserves_existing_phase_list_reference(caplog):
    saved = caplog.get_records('call')
    logging.warning('before-clear')
    caplog.clear()
    assert saved is caplog.get_records('call')
    assert saved == []
    logging.warning('after-clear')
    assert [r.getMessage() for r in saved] == ['after-clear']
