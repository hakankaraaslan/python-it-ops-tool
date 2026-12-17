# Progress
## Done
- Repo skeleton, pinned deps, .gitignore
- check-disk command (exit 0 OK / 2 CRITICAL) + 2 pytest tests
## Decisions
- Python 3.14.2 (Codespaces default), deps pinned in requirements.txt
- Start with local modules (disk/log/report); SSH checks added after the network lab
- Exit codes follow Nagios convention
## Next
- Phase 2: log scan command (count ERROR/WARN lines in a log file)
