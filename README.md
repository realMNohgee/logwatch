# logwatch 🏷️
![CI](https://github.com/realMNohgee/logwatch/actions/workflows/ci.yml/badge.svg) ![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

**Real-time tail with colorized output.** Zero dependencies, pure Python stdlib.

Tail log files with automatic syntax highlighting. Errors glow red, warnings turn yellow, IP addresses pop in cyan — no grep pipelines or installs required.

> Part of the **Trust & Reliability Layer for Agentic AI**

## Why it exists

Reading raw log files in a terminal is a wall of monochrome text. You miss the ERROR buried three screens up. logwatch applies ANSI colors based on built-in patterns — log levels, IPs, timestamps, numbers — so your eyes go straight to what matters.

## One tool, many domains

| Domain | What logwatch does |
|---|---|
| 🏷️ **SRE / DevOps** | Real-time tail with instant error visibility |
| 🏷️ **Debugging** | Scan static logs with colorized patterns |
| 🏷️ **Monitoring** | Follow application logs during deploys |

## Install
```bash
git clone git@github.com:realMNohgee/logwatch.git
cd logwatch
python3 logwatch.py --help
```

## Quick start
```bash
# Tail a log file in real time
python3 logwatch.py watch app.log --follow

# Colorize a static log file
python3 logwatch.py parse error.log

# Show built-in color rules
python3 logwatch.py patterns
```

## Built-in patterns
| Pattern | Color |
|---|---|
| ERROR | Red |
| WARN / WARNING | Yellow |
| INFO | Green |
| DEBUG | Dim |
| IP addresses | Cyan |
| Timestamps | Dim |
| Numbers | Magenta |

## License
MIT — see [LICENSE](LICENSE).

---
🧰 **[Tool on Hermtica Marketplace](https://hermtica.com/marketplace)**
