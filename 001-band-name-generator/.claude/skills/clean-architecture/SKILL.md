---
name: clean-architecture
description: Layer source code so the business rules do not depend on the framework, the database or the delivery mechanism - the layer map, ports and a composition root, where to draw a boundary, and how to test the rules alone. Use when designing or reviewing the structure of code, adding a module or an external dependency, or when business logic starts to import infrastructure. Language-neutral; a language's agent or sub-skill adds its specifics.
---

# Clean Architecture

Keeps the expensive-to-reverse choices (the database, the framework, a
provider) outside the business rules, so they can change without touching the
rules. It is language-neutral: module names, import checks and the form of an
interface belong to the language's sub-skill or agent.

It applies three shared rules and does not restate them: dependencies point
inward (rule 12 of `coding-conventions`), state each piece of knowledge once
(rule 11) and SOLID (rule 13). This skill adds the layers, the ports, the
composition root and where a boundary is worth drawing.

## Layer map

One package or directory per layer. Tests mirror the layout.

| Layer | Holds | Depends on |
| --- | --- | --- |
| `domain` | entities, value objects, the rules of the business; no input or output | nothing |
| `application` | use cases, and the ports (interfaces) they need from outside | `domain` |
| `adapters` | implementations of ports for one technology or delivery mechanism: a database repository, a web controller, a command line, a file reader | `application`, `domain` |
| `infrastructure` | the framework, drivers, configuration and the composition root | every layer inward |

Four layers are typical, not sacred. A small project may merge `adapters` and
`infrastructure`. `domain` is never merged with anything that does input or
output.

## Folder structure

The default layout of a project's source. One project (or package) per layer;
the root holds `src/`, `tests/`, `README.md` and `LICENSE`. The example is
shown in C# casing; the casing of layer and file names in another language
follows `coding-conventions`.

```
📁 MyApp/
├── 📁 src/
│   ├── 📦 MyApp.Domain/                 # Core business rules; framework-independent
│   │   ├── 📂 Abstract/                 # IEntity.cs and other base contracts
│   │   ├── 📂 Attributes/
│   │   ├── 📂 Entities/
│   │   ├── 📂 ValueObjects/
│   │   ├── 📂 Repositories/             # Interfaces
│   │   └── 📂 Errors/
│   ├── 📦 MyApp.Application/            # Use cases and orchestration
│   │   ├── 📂 UseCases/
│   │   ├── 📂 Dto/
│   │   └── 📂 Ports/                    # Interfaces for external services
│   ├── 📦 MyApp.Infrastructure/         # Implementations and external systems
│   │   ├── 📂 Persistence/
│   │   ├── 📂 Repositories/
│   │   ├── 📂 Messaging/
│   │   └── 📂 Config/
│   └── 📦 MyApp.Presentation/           # UI, HTTP, CLI, or other entry points
│       ├── 📂 Features/
│       │   ├── 📂 Orders/
│       │   │   ├── 🖼️ OrderListView.xaml
│       │   │   ├── 🧠 OrderListViewModel.cs
│       │   │   └── 🧠 OrderDetailsViewModel.cs
│       │   └── 📂 Customers/
│       └── 📂 Shared/
├── 📁 tests/
│   ├── 🧪 unit/
│   ├── 🧪 integration/
│   └── 🧪 e2e/
├── 📄 README.md
└── 📄 LICENSE
```

| Project | Holds | References |
| --- | --- | --- |
| `Domain` | `Abstract` (base contracts such as `IEntity.cs`), `Attributes` (the domain's own marker attributes), `Entities`, `ValueObjects`, the `Repositories` interfaces of the aggregates, and the `Errors` the rules raise | nothing |
| `Application` | `UseCases`, the `Dto` types that cross its boundary, and the `Ports` for external services (clock, mail, payment) | `Domain` |
| `Infrastructure` | `Persistence` (database context, mappings, migrations), the `Repositories` implementations, `Messaging` and the `Config` of the technology it uses | `Application`, `Domain` |
| `Presentation` | `Features` (one folder per feature) and `Shared`; the entry point and the composition root | `Application`, `Domain`, `Infrastructure` (only in the composition root) |

- The layer names of the table above map to the projects as follows:
  `domain` is `Domain`, `application` is `Application`, the `adapters` for
  storage and messaging are in `Infrastructure`, the `adapters` for delivery (a
  controller, a view model) are in `Presentation`, and the `infrastructure`
  layer's configuration is in `Infrastructure`; the composition root is in the
  `Presentation` project, because it is the entry point and may name every
  layer.
- A `Repositories` interface that belongs to the business (get an order by its
  key) is in `Domain`; a port for something outside the business (send mail)
  is in `Application/Ports`. The implementation of either is in
  `Infrastructure`.
- `Presentation` calls a use case; it never calls an `Infrastructure` class
  except to build it in the composition root, and no `Domain` entity crosses
  it: use a `Dto`.
- The `tests/` folders mirror `src/`: `unit` for `Domain` and `Application`
  without any external system, `integration` for `Infrastructure` against the
  real technology, `e2e` for a complete path through `Presentation`. A test
  project is named after what it tests (`MyApp.Domain.Tests`). A GUI is tested
  in Windows Sandbox or a Docker container, never on the host desktop
  (`framework/process/gui-testing.md`).
- A small project may merge `Infrastructure` and `Presentation`, never
  `Domain`. A layer with nothing in it yet is created when its first file is
  added, not as an empty folder.
- The `Presentation` layout shown is the default for a user interface. The
  layout for an HTTP API and a command line, and the rule for wireframes, are
  in "Presentation layer" below; the other three projects and the dependency
  direction do not change.
- Every file and folder name is English and has no space.

## Names per language

The layer, folder, feature and file names of the tree above, in the casing of
each language (the casing table in `coding-conventions` is authoritative; this
table applies it). A layer keeps its meaning and its name in every language;
only the casing and the separator change. Shell has no layers: a script keeps
to one responsibility (rule 13 of `coding-conventions`).

| Element | Python | C | C++ | C# |
| --- | --- | --- | --- | --- |
| Layer | package `myapp.domain` (directory `domain/`) | directory `domain/`, symbol prefix `domain_` | namespace `myapp::domain` (directory `domain/`) | project and namespace `MyApp.Domain` |
| Folder | `value_objects/`, `use_cases/` | `value_objects/`, `use_cases/` | `value_objects/`, `use_cases/` | `ValueObjects/`, `UseCases/` |
| Feature folder | `features/orders/` | `features/orders/` | `features/orders/` | `Features/Orders/` |
| Type file | `order.py`, `order_repository.py` | `order.h`, `order.c` | `order.h`, `order.cpp` | `Order.cs`, `IOrderRepository.cs` |
| View, view model | `order_list_view.py`, `order_list_view_model.py` | not used (no view model; see the command line below) | `order_list_view.h`, `order_list_view_model.h` | `OrderListView.xaml`, `OrderListViewModel.cs` |
| Test project or folder | `tests/unit/`, file `test_order.py` | `tests/unit/`, file `test_order.c` | `tests/unit/`, file `test_order.cpp` | `tests/unit/` or a project `MyApp.Domain.Tests` |

- The names of the three folders under `tests/` (`unit`, `integration`, `e2e`)
  are lower case in every language.
- Python and C++ keep `Domain`, `Application`, `Infrastructure` and
  `Presentation` as lower case package or directory names; C# keeps them as
  `PascalCase` project names with the application name as prefix.
- A C project has no namespaces: a directory is a layer, and a public symbol
  carries the layer and the module (`domain_order_total()`), as `c.md` says.
- A name that crosses two languages in one repository (a C# service with a
  Python script) follows the language of the file it is in.

## Presentation layer

The `Presentation` project holds every entry point. The pattern is chosen per
project and is recorded in an ADR when it is not the default.

| Project type | Default pattern | Layout under `Presentation` |
| --- | --- | --- |
| User interface (desktop, mobile, web client) | MVVM (Model-View-ViewModel) | `Features/<Feature>/<Feature>View`, `<Feature>ViewModel`, and `Shared/` for what several features use |
| HTTP API | MVC (Model-View-Controller) | `Controllers/` (one controller per resource), `Contracts/` (the request and response models), `Shared/` (error mapping, filters) |
| Command line | Command per use case | `Commands/` (one command per use case), `Shared/` |

- A **view** shows data and raises events; it holds no rule and no call to an
  adapter. A **view model** exposes data and commands for one view, and calls a
  use case. A **controller** maps a request to a use case call and the result
  to a response. None of them calls an `Infrastructure` class.
- A request, a response and a view model are plain data (`Dto`), never a
  `Domain` entity; map at this boundary.
- A feature folder holds everything for one feature, so removing a feature
  removes one folder. Code used by two or more features goes in `Shared/`, and
  only then (rule 11 of `coding-conventions`: state each piece once).
- Another pattern (MVP, MVU, a hexagonal HTTP adapter) is allowed when the
  project says why in an ADR. The other three projects and the dependency
  direction do not change.

### Wireframes

A wireframe is the Product Owner's design of a screen: its layout, fields,
navigation and states. It is the first edition of the presentation layer.

- Where a wireframe exists for a feature, the AI implements it and does not
  redesign it. A wireframe given in the first prompt, as text, a drawing or an
  image, counts as one.
- A wireframe changes only on input from the user or from a use case. The
  wireframe is changed first and the code follows, in the same change.
- A wireframe given in a prompt is saved with the project, so it is not lost
  when the conversation ends. The default place is `wireframe.md` in the use
  case's folder, next to the use case it illustrates.
- A screen with no wireframe is built from its use case and then drawn as a
  wireframe for review.
- When the code and the wireframe differ, ask which one is right; do not
  silently change either.

## Ports and the composition root

- A **port** is an interface the inner layer defines for something it needs
  from outside (read stays, send a message, tell the time). Keep ports narrow,
  one per consumer need, not one large interface for a whole subsystem.
- An **adapter** implements a port. The inner layers never name an adapter.
- The **composition root** (the program's entry point or bootstrap) is the one
  place that creates the concrete implementations and hands them to the code
  that needs them. Nothing else constructs an adapter.
- No framework type crosses a boundary. Pass plain data in and out (a request
  object, a response object, a primitive), and map to and from framework types
  inside the adapter.

## Domain and application code

- Value objects are immutable. Behaviour lives with the data it guards; a
  domain made only of data holders, with the rules in service classes, has no
  model.
- Domain and application code use no framework, ORM or dataframe types. If a
  library is needed to read or shape data, it lives in an adapter.
- A use case takes plain input, uses its ports and the domain, and returns
  plain output.

## Where to draw a boundary

Draw a boundary only where something is likely to change, or must be replaced
to test: the database, a third-party service, the delivery mechanism, the clock,
the file system. Ask what would force a rewrite if that thing changed. A
boundary with nothing likely to change behind it is cost without benefit;
do not wrap every class in an interface.

## Tests

- Domain and use-case tests need no database, network, file system or
  framework. Use fakes of the ports, not mocks of the adapters.
- Adapter tests run against the real technology, in few and slow tests.
- The diagnostic for the whole design: can the business rules run under test
  with nothing else running? If not, a dependency points the wrong way.

## Common mistakes

| Mistake | Fix |
| --- | --- |
| Domain code imports the ORM or the web framework | Move the use of it to an adapter; define a port. |
| A use case returns a framework response or entity | Return plain data; map in the adapter. |
| Concrete clients are created inside the business rules | Receive them through a port; create them in the composition root. |
| One repository interface for every query in the system | Split into narrow ports, one per consumer need. |
| An interface for every class | Draw boundaries only where something is likely to change. |
| A shared `utils` or `common` package everything imports | Put the code in the layer that owns the knowledge (rule 11). |
