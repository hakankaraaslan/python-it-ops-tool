from opsctl import system

MEMINFO = "MemTotal:       1000 kB\nMemFree:         100 kB\nMemAvailable:    200 kB\n"


def test_parse_meminfo():
    assert system.parse_meminfo(MEMINFO)["MemAvailable"] == 200


def test_check_mem_critical(tmp_path):
    f = tmp_path / "meminfo"
    f.write_text(MEMINFO)
    r = system.check_mem(threshold=80, path=str(f))
    assert (r["used_pct"], r["status"]) == (80.0, "CRITICAL")


def test_check_load_ok(monkeypatch):
    monkeypatch.setattr(system.os, "getloadavg", lambda: (0.5, 0.5, 0.5))
    monkeypatch.setattr(system.os, "cpu_count", lambda: 2)
    assert system.check_load()["status"] == "OK"
