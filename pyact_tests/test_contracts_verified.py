"""Meta-tests that ensure all recorded contracts are fulfilled by producers."""

from pyact.pyact import iter_contracts


def test_all_contracts_are_fulfilled():
    missing = [
        f"producer={producer} consumer={entry['consumer']} given={entry['given']}"
        for producer, entry in iter_contracts()
        if not entry.get("verified")
    ]

    assert not missing, "Unfulfilled contracts:\n" + "\n".join(missing)
