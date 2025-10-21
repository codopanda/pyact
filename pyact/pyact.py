from functools import partial
from unittest.mock import patch
from typing import Any

def pyact(thing_to_mock: str, given: str, upon_receiving: dict, will_respond_with: Any):
    """
    thing_to_mock: passthrough value to @patch
    given: description of what the initial setup for the test should be
    upon_recieving: args to the function being patched
    will_respond_with: passthrough value to @patch with key "returns"
    """
    # This code would create a contract in the contracts folder
    return partial(patch, thing_to_mock, {"returns":will_respond_with})

def validation( thing_to_validate: str, given: str, upon_receiving: dict, will_respond_with: Any):
    """
    thing_to_validate: the function that's being validated
    given: the precondition
    upon_recieving: the arguments passed through to this function
    will_respond_with: the expected outcome
    """
    # This code will wrap tests and based on thing_to_validate and given will update the contracts folder
    # context manager here that passes in upon_recieving and will_respond_with to the function
    raise NotImplementedError()
