# Crush Quarantine

A (totally serious) system to prevent crushes from taking over your life.

---

## Table of Contents

1. Overview
2. Features
3. Installation
4. Usage
5. Project Structure
6. Documentation
7. License

---

## Overview

`crush_quarantine` is a Python library that deploys a **Crush Shield** to detect messages containing potential crushes and automatically respond with:

- Distractions
- Memes
- Reality checks
- Friend interventions

It gamifies staying focused while he;ping you maintain your "Crush Meter" under control.

---

## Fetures

- Detects crush-related keywords in messages
- Sends automated distractions and neutral replies
- Generates memetic countermeasures
- Tracks crush intensity via a **Crush Mester**
- Optional friend interventions to keep you on tract
- Fully extendable for new distractions, emems, and reality checks

---

## Installation

### manual installation

- extract the `.zip` file
- install in editable mode

``` bash
pip install -e src
```

---

## Usage

``` python
from crush_quarantine.crush_shield import CrushShield

shield = CrushShield("Idk")
shield.deploy()

incoming_message = "I think I might have a crush on you..."
result = shield.respond_to_message(incoming_message)
print(result)
```

Check `demo/demo.py` for a full interavtive demo

---

## Project Structure

``` bash
.
├── demo
│   └── demo.py 
├── documentation
│   ├── API_documentation 
│   │   ├── crush_shield.md
│   │   ├── detector.md
│   │   ├── distraction.md
│   │   ├── gamification.py
│   │   └── reality.md
│   ├── CHANGELOG.md 
│   ├── README.md
│   └── user_manual.md
├── LICENSE.txt
├── setup.py
├── src
│   ├── crush_quarantine
│   │   ├── crush_shield.py
│   │   ├── detector.py
│   │   ├── distraction.py
│   │   ├── gamification.py
│   │   ├── __init__.py
│   │   └── reality.py
│   └── crush_quarantine.egg-info
│       ├── dependency_links.txt
│       ├── PKG-INFO
│       ├── SOURCES.txt
│       └── top_level.txt
└── test
    └── test_detector.py
```

---

## Documentation

- API docs: `documentation/API_documentation/`
- Change log: `documentation/CHANGELOG.md`
- User manual: `documentation/uder_manual.md`

---

## License

This project is licensed under the **MIT License** - see `LICENSE.txt` for details
