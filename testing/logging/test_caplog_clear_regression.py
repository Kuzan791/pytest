import logging


def test_clear_keeps_phase_records_live(caplog):
    logging.warning("before-clear")
    assert [r.getMessage() for r in caplog.get_records("call")] == ["before-clear"]
    caplog.clear()
    assert caplog.get_records("call") == []
    assert caplog.records == []
    logging.warning("after-clear")
    assert [r.getMessage() for r in caplog.get_records("call")] == ["after-clear"]
    assert caplog.get_records("call") is caplog.records
