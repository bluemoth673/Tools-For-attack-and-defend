You are a senior Python software engineer and cybersecurity simulation architect.

Your task is to build a complete educational project called:

"Multi-Phase Recon + Correlation Detector"

The system simulates attacker reconnaissance behavior and detects it using a defensive correlation engine based on shared logs.

---

# 🚨 CRITICAL GOAL
Prioritize:
- correctness over complexity
- modular design over cleverness
- debuggability over optimization

The project must run locally and be easy to debug inside Cursor.

---

# 📁 REQUIRED PROJECT STRUCTURE

project/
├── attacker/
│   ├── main.py
│   ├── modules/
│   └── utils/
│
├── defender/
│   ├── main.py
│   ├── detector.py
│   ├── correlator.py
│   └── utils/
│
├── shared/
│   ├── logger.py
│   ├── schemas.py
│
├── logs/
│   └── events.jsonl

---

# 🔗 CORE DESIGN RULE

Attacker and Defender MUST NOT communicate directly.

They communicate ONLY via:
logs/events.jsonl (JSONL format)

This file is the single source of truth.

---

# 🧾 LOG FORMAT (STRICT STANDARD)

Every event must follow this schema:

{
  "timestamp": "ISO-8601",
  "source": "attacker | defender",
  "event_type": "string",
  "data": { ... }
}

All logs must be:
- JSON Lines (one JSON object per line)
- append-only
- safe against corruption

---

# 🧵 MULTITHREADING REQUIREMENT

## Attacker:
Must use threads to simulate:
- port scanning
- service probing
- evasion delays

## Defender:
Must use threads for:
- log file monitoring
- detection engine
- correlation engine

Threads must be simple and stable (no advanced async unless necessary).

---

# ⚔️ ATTACKER REQUIREMENTS

Must simulate:
- port scan events
- service probe events
- timing variation (evasion behavior)

Must include at least ONE evasion technique:
- random sleep delays OR burst scanning pattern

Must be configurable via CLI:
- target
- mode (normal/stealth)
- threads

---

# 🛡️ DEFENDER REQUIREMENTS

Must:
- continuously read log file
- detect suspicious activity using thresholds
- correlate multiple small events into a single attack session

Must detect:
- repeated scans in short time window
- abnormal frequency patterns

Must output alerts clearly in console.

---

# ⚙️ CLI REQUIREMENTS (STRICT)

Use argparse ONLY.

attacker/main.py:
- --target
- --mode
- --threads

defender/main.py:
- --threshold
- --window

No hardcoded runtime values.

---

# 🧱 ROBUSTNESS REQUIREMENTS

- Must handle empty logs safely
- Must ignore malformed JSON lines
- Must not crash on file read/write conflicts
- Must allow configurable thresholds
- Must avoid false positives in clean baseline mode

---

# 🐳 DOCKER REQUIREMENT (OPTIONAL BUT INCLUDED)

Provide:
- attacker container
- defender container
- shared volume for logs/
- docker-compose.yml

No external network required.

---

# 🧠 IMPLEMENTATION RULES

- Use only standard Python libraries
- Keep code simple and readable
- Avoid overengineering or unnecessary design patterns
- Each file must be independently understandable
- Add minimal comments only where needed for clarity
- Ensure imports are correct and consistent across modules

---

# 📦 OUTPUT FORMAT

Return:

1. Full project folder structure
2. Complete code for every file
3. Docker setup files (if included)

Do NOT omit files.
Do NOT use pseudocode.
Do NOT overcomplicate architecture.

Focus on:
"stable, working, and easy to debug in Cursor"
