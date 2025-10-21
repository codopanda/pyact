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
    # def patch_wrapper(thing_to_mock: str, given: str, upon_receiving: dict, will_respond_with: Any):
    #     patch(thing_to_mock, returns=will_respond_with)
    # return patch_wrapper
    return partial(patch, thing_to_mock, {"returns":will_respond_with})
