from collections import namedtuple

from opsctl import disk

Usage = namedtuple("Usage", "total used free")


def test_ok_below_threshold(monkeypatch):
    monkeypatch.setattr(disk.shutil, "disk_usage", lambda p: Usage(100, 50, 50))
    assert disk.check_disk("/", 80)["status"] == "OK"


def test_critical_at_threshold(monkeypatch):
    monkeypatch.setattr(disk.shutil, "disk_usage", lambda p: Usage(100, 90, 10))
    assert disk.check_disk("/", 80)["status"] == "CRITICAL"
