# OpenCode Agent Memory

[![Version](https://img.shields.io/badge/Version-1.0.0-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen.svg)]()
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-yellow.svg)](https://www.python.org/)

Permanent UTF-8 JSONL learning memory bank for AI agents. Enables agents to record solved problems, steps, tags, and gotchas — and search past solutions before saying "I don't know", with **zero external dependencies**.

**بالعربي:** نظام ذاكرة دائمة بترميز UTF-8 للوكلاء (بدون أي مكتبات خارجية). يسمح للوكيل بتسجيل أي مشكلة حلها أو طريقة تعلمها، والبحث في ذاكرته السابقة قبل أن يقول "لا أعرف"، مع إخفاء أي مفاتيح API أو أسرار تلقائياً قبل الحفظ.

---

## ✨ Features & Benefits

- **Search Before Refusing (`search`):** Query past tasks, steps, and pitfalls across Arabic and English keywords.
- **Persistent Learning (`add`):** Stores structured lessons in `~/.opencode-agent-memory/learning_log.jsonl` (customizable via `MEMORY_BANK_DIR`).
- **Automatic Secret Redaction:** Automatically masks `sk-`, `gsk_`, `nvapi-`, `AIza`, and `PRIVATE KEY` patterns before writing to disk.
- **Zero Dependencies:** Uses only the Python standard library; works on any PC.

---

## 📦 Requirements

- **Python 3.10+** (no `pip install` needed)

---

## 🚀 Installation

```powershell
git clone https://github.com/YOUR_USERNAME/opencode-agent-memory.git
cd opencode-agent-memory
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

---

## 🛠️ Usage

```powershell
# Record a solved task
python scripts/memory_bank.py add --topic "Fix Arabic encoding" --summary "Force UTF-8 stdout" --steps "Set PYTHONUTF8=1" --tags "utf8,arabic"

# Search past solutions
python scripts/memory_bank.py search "arabic"

# View recent entries or stats
python scripts/memory_bank.py recent
python scripts/memory_bank.py stats
```

### Optional Environment Variable
- `MEMORY_BANK_DIR` — override the default `~/.opencode-agent-memory` directory.

---

## 🧪 Testing

```powershell
python -m unittest discover -s tests -v
```

## 📄 License

MIT © 2026 — see [LICENSE](LICENSE).
