# Progress
## Done
- Repo skeleton, pinned deps, .gitignore
- check-disk command (exit 0 OK / 2 CRITICAL) + 2 pytest tests
- scan-log command (counts ERROR/WARN, exit 0/1/2) + 2 tests, sample log
- check-mem (/proc/meminfo, MemAvailable) + check-load (load avg per core) + 3 tests
## Decisions
- Python 3.14.2 (Codespaces default), deps pinned in requirements.txt
- Start with local modules (disk/log/report); SSH checks added after the network lab
- Exit codes follow Nagios convention (0 OK, 1 WARNING, 2 CRITICAL)
- No psutil: read /proc and os.getloadavg directly (no extra dependency)
## Next
- Phase 4: report command (run all checks, write summary file to reports/)
