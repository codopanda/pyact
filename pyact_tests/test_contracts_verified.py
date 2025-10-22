"""Meta-tests that ensure all recorded contracts are fulfilled by producers."""

from pathlib import Path
import json


def test_all_contracts_are_fulfilled():
    """Loops through the contract files and ensures that all entries are verified, otherwise throws an error"""
    missing = []

    contracts_dir = Path(__file__).resolve().parents[1] / "contracts"
    for contract_file in sorted(contracts_dir.glob("*.json")):
        data = json.loads(contract_file.read_text())
        producer = data.get("producer", contract_file.stem)
        for record in data.get("contracts", []):
            if not record.get("verified"):
                consumer = record.get("consumer", "<unknown consumer>")
                missing.append(
                    f"{contract_file.name}: {producer} -> {consumer}"
                )

    assert not missing, "Unfulfilled contracts:\n" + "\n".join(missing)
