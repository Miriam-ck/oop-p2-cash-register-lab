# Cash Register

A Python class that simulates a cash register for an e-commerce site.

## Features
- Add items with a price and quantity
- Apply a percentage discount (whole number from 0 to 100)
- Void the last transaction

## Running the tests
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
pytest
```

## Known limitation
Voiding a transaction after a discount subtracts the full, undiscounted price.

## Screenshot
![All tests passing](screenshot.png)
