# PYact (pie-act)

A contract testing library for python monoliths.
PYact is like pact except that Pact only does contract testing for services between network boundaries while PYact does contract testing between function and class boundaries.

## Definitions

- **Producer**: The function, class, or module that owns the canonical implementation of the behaviour
- **Consumer**: The call site (often a different module or team) that relies on the producer contract
- **Contract**: A spec describing inputs, outputs, side-effects, and invariants that the producer guarantees to any consumer
- **Verification**: Automated tests that ensure both producer and consumer adhere to the shared contract

## Why PYact?

In a large organization integration tests can be the only effective way to make sure that code paths work between different services but there are many hurdles to this:

- Integration tests take a long time
- Because each service has it's own dependencies, it can be extremely difficult to do integration test only between the services that you care about. You'll have to mock additional things from other services you don't care about which means that you are now tightly coupling your test to the internal dependencies of other teams services.
- Any integration test where mocks are used can become irrelevant as services changes and get updated. The Mock vs real implementations can drift

## Examples

You can see the difference between what integration tests currently look like and how it would differ with pyact in the `classic_integration_tests` and `pyact_tests` folders.
