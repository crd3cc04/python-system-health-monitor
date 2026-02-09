# 🖥️ Python System Health Monitor (CLI)

A lightweight command‑line tool that checks CPU usage, memory, disk space, uptime, running processes, and network status — now enhanced with **colorized output**, **alert thresholds**, and **CLI flags** for full customization.  
This project demonstrates practical automation and system‑level scripting, the kind of “glue code” used across DevOps, SRE, and software engineering teams.

---

## 🚀 Features

- CPU, memory, and disk usage monitoring  
- Colorized terminal output (green/yellow/red)  
- Customizable alert thresholds via CLI flags  
- Running process count  
- System uptime calculation  
- Network status check  
- Automatic logging to `system_report.log`  
- Clean, modular Python code  

---

## ▶️ How to Run

Default usage:

```bash
python3 src/health_monitor.py
```

Run with custom thresholds:

```bash
python3 src/health_monitor.py --cpu-threshold 60 --memory-threshold 70 --disk-threshold 90
```

---

## 🧩 CLI Flags

| Flag | Description | Default |
|------|-------------|---------|
| `--cpu-threshold` | Alert threshold for CPU usage | 80 |
| `--memory-threshold` | Alert threshold for memory usage | 80 |
| `--disk-threshold` | Alert threshold for disk usage | 85 |

Example:

```bash
python3 src/health_monitor.py --cpu-threshold 50
```

---

## 🎨 Colorized Output

The monitor uses ANSI colors to make system status easy to read:

- **Green** → Healthy  
- **Yellow** → Approaching threshold  
- **Red** → Above threshold (alert)  

This gives the CLI a polished, professional feel.

---

## 📁 Project Structure

```
python-system-health-monitor/
│
├── src/
│   └── health_monitor.py
│
├── logs/
│   └── system_report.log   # Auto‑generated
│
└── README.md
```

---

## 📌 Why This Project Matters

This tool demonstrates:

- Python scripting  
- System diagnostics  
- CLI design with argparse  
- Colorized terminal output  
- Threshold‑based alerting  
- Logging and reporting  
- Practical “glue engineering” used in real software teams  

Perfect for showcasing applied software engineering skills — especially for roles like **Software Developer**, **SRE**, **DevOps Engineer**, or **Platform Engineer**.

---

## 🧪 Sample Output

```
===== System Health Report =====
CPU Usage: 45%
Memory Usage: 62%
Disk Usage: 70%
Running Processes: 214
System Uptime: 5.42 hours

===== Alerts =====
No alerts. System is healthy.
```

(Colors appear in terminal.)

---

## 🔧 Future Enhancements

- JSON export mode  
- `--minimal` flag for quiet output  
- Toggleable logging (`--log`)  
- Scheduled monitoring mode (`--interval 5`)  
- Email or webhook alerts  
