from opsctl.logscan import scan_log


def test_counts_and_critical(tmp_path):
    log = tmp_path / "a.log"
    log.write_text("INFO ok\nWARN slow\nERROR fail\n")
    r = scan_log(str(log))
    assert (r["ERROR"], r["WARN"], r["status"]) == (1, 1, "CRITICAL")


def test_clean_log_ok(tmp_path):
    log = tmp_path / "b.log"
    log.write_text("INFO ok\n")
    assert scan_log(str(log))["status"] == "OK"
