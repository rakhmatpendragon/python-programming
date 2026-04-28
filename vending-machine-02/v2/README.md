# 🍟 Vending Machine — Modular Python OOP

A clean, modular Python project demonstrating every core OOP concept through a vending machine simulation.

---

## Project Structure

```
vending_machine/
│
├── vending/                 ← installable package
│   ├── __init__.py          ← public API (what consumers import)
│   ├── models.py            ← Product dataclass  (data layer)
│   ├── base.py              ← BaseVendingMachine  (abstract base)
│   ├── machines.py          ← SnackMachine, ElectronicsMachine
│   └── data.py              ← seed catalogues (fixture data)
│
├── tests/
│   ├── test_models.py       ← unit tests for Product
│   └── test_machines.py     ← unit tests for machine behaviour
│
├── main.py                  ← interactive demo entry point
├── pytest.ini               ← test runner config
└── README.md
```

---

## OOP Concepts & Where to Find Them

| Concept | File | Detail |
|---|---|---|
| **Dataclass** | `vending/models.py` | `@dataclass Product` with `field(repr=False)` |
| **Abstract Method** | `vending/base.py` | `@abstractmethod display_welcome`, `get_machine_type` |
| **Class Attributes** | `vending/base.py`, `vending/machines.py` | `company_name`, `total_machines_created`, `machine_type_label` |
| **Instance Attributes** | `vending/base.py`, `vending/machines.py` | `machine_id`, `location`, `has_cold_storage`, `warranty_days` |
| **Class Method** | `vending/base.py` | `@classmethod get_company_info()` |
| **Inheritance** | `vending/machines.py` | `SnackMachine(BaseVendingMachine)`, `ElectronicsMachine(BaseVendingMachine)` |
| **Class & Object** | `main.py` | `snack_machine = SnackMachine(...)` |

---

## How to Run

### Interactive demo
```bash
python main.py
```

### Full test suite
```bash
pip install pytest
python -m pytest
```

### Run a single test file
```bash
python -m pytest tests/test_models.py -v
python -m pytest tests/test_machines.py -v
```

---

## Adding a New Machine Type

1. Create a subclass in `vending/machines.py`:

```python
class CoffeeMachine(BaseVendingMachine):
    machine_type_label = "☕ COFFEE MACHINE"

    def __init__(self, machine_id, location):
        super().__init__(machine_id, location, capacity=6)
        self.cup_size_options = ["S", "M", "L"]

    def get_machine_type(self):
        return CoffeeMachine.machine_type_label

    def display_welcome(self):
        print("╔══════════════════╗\n║  ☕ COFFEE TIME  ║\n╚══════════════════╝")
```

2. Export it in `vending/__init__.py`.
3. Add a seed catalogue function in `vending/data.py`.
4. Write tests in `tests/test_machines.py`.
