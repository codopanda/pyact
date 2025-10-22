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
- Any integration test where mocks are used can become irrelevant as the mocked services can change and get updated while the mock output stays the same. The Mock vs real implementations can drift
- Because each service has it's own dependencies, it can be extremely difficult to do integration test only between the services that you care about. You'll have to mock additional things like internal database calls from other services that other teams may own which you don't - which means that your tests become highly coupled to the internal dependencies of other teams services.

## Integration Testing Walkthrough

### Test Types

- **Unit tests** exercise a single component in isolation, asserting that its internal logic behaves as expected without coordinating with external systems.
- **Integration tests** verify that a small cluster of components collaborate correctly, often requiring partial versions (or mocks) of the surrounding systems.
- **End-to-end tests** span the entire request path through every dependent system, proving the real environment works together but at the cost of speed and brittleness.

The BirdService ecosystem makes these trade-offs concrete. BirdService owns the primary business logic and stores data in its database. BirdColorsService consumes BirdService to enrich its own responses with color information. The diagrams below show how each test type scopes those systems.

```mermaid
flowchart LR
    subgraph "Unit Tests"
        direction LR
        B((BirdService))
        DB((BirdService DB))
        C((BirdColorsService))
    end
    B --- DB
    C --- B
```

```mermaid
flowchart LR
    subgraph "End-to-End Test"
        direction LR
        B((BirdService))
        DB((BirdService DB))
        C((BirdColorsService))
    end
    B --- DB
    C --- B
```

```mermaid
flowchart LR
    subgraph "Integration Test Circle: Service + DB"
        direction LR
        B1((BirdService))
        DB1((BirdService DB))
    end
    subgraph "Integration Test Circle: Service + Colors"
        direction LR
        B2((BirdService))
        C1((BirdColorsService))
    end
    B1 --- DB1
    C1 --- B2
```

In a traditional integration test BirdColorsService needs to stub BirdService while also mocking the BirdService database so that the combined graph can run without the real infrastructure. That mock leaks implementation details: BirdColorsService now encodes assumptions about how BirdService persists data. If BirdService's internal implementation changes, the BirdColorsService tests break until every mocked storage detail is updated. The more teams in the chain, the harder it becomes to keep those mocks aligned with reality.

### Contract-Driven Collaboration

PYact focuses each team on a shared contract instead of fragile environment facsimiles. BirdColorsService, as the consumer, drives the contract by writing an executable specification for the interactions it needs. BirdService, as the producer, verifies that it fulfills that contract against its real code and datastore. The teams collaborate by exchanging the contract artifact rather than wiring up cross-team databases.

```mermaid
flowchart LR
    subgraph "Producer Verification Circle"
        direction LR
        BP((BirdService))
        DBP((BirdService DB))
        CT[[Contract]]
    end
    subgraph "Consumer Verification Circle"
        direction LR
        C2((BirdColorsService))
        CT2[[Contract]]
    end
    BP --- DBP
    C2 --- CT2
    CT -. shared expectations .- CT2
    BP ==> CT
```

When the BirdColorsService contract evolves, the team can open a pull request that updates the contract test as if BirdService were fully mocked. BirdService then raises a matching pull request that satisfies the new contract in its implementation. Each circle stays focused on the parts it owns, so test suites remain fast and resilient while still proving that both sides agree on the API they share. PYact automates this workflow inside a Python monolith, bringing the benefits of consumer-driven contracts to scenarios that would otherwise rely on brittle integration tests.

## Examples

You can see the difference between what integration tests currently look like and how it would differ with pyact in the `classic_integration_tests` and `pyact_tests` folders.
