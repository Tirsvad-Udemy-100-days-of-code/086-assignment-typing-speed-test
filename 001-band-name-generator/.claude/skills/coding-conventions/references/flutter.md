# Flutter conventions

Flutter apps are written in Dart. The Effective Dart guide and the official
Flutter style guide are the rule source; this sub-skill fixes the choices a
project needs on top.

## Standard base

The current stable Flutter SDK and the Dart SDK it bundles, with sound null
safety and the Dart language version set in `pubspec.yaml`
(`environment: sdk: ^3.x`). Pin the Flutter version (for example with `fvm` or
`.fvmrc`). Use no `dev` or `master` channel in a released app.

## Naming

| Element | Convention | Example |
| --- | --- | --- |
| Class, enum, mixin, extension, typedef | `PascalCase` | `StayRepository`, `Status` |
| Widget | `PascalCase` noun, the role as a suffix | `OrderListView`, `PrimaryButton` |
| Function, method, variable, parameter, named argument | `lowerCamelCase` | `readStays`, `byteCount` |
| Constant (`const`, `static const`, enum value) | `lowerCamelCase` | `maxRetries`, `Status.notFound` |
| Private member or top-level | leading underscore | `_buffer`, `_parse` |
| Package, file, directory, library | `snake_case` | `stay_reader.dart` |
| Import prefix | `snake_case` | `import '...' as stay_api;` |

- A widget file holds one public widget and is named after it
  (`order_list_view.dart`). Tests mirror the path with a `_test.dart` suffix.
- Booleans read as a question: `isLoading`, `hasError`, `canRetry`.
- An acronym is one word: `HttpClient`, `parseUrl`, `userId`.

## Project layout

Layers follow the `clean-architecture` skill ("Folder structure" and "Names per
language"). Under `lib/`, a layer is a directory; the presentation layer is
grouped by feature:

```
myapp/
├── lib/
│   ├── main.dart                 # composition root: builds the dependencies, runs the app
│   ├── domain/                   # entities/, value_objects/, repositories/ (abstract ports)
│   ├── application/              # use_cases/
│   ├── infrastructure/           # persistence/, network/, config/; implements the ports
│   └── presentation/
│       ├── features/orders/      # order_list_view.dart, order_list_view_model.dart
│       └── shared/               # theme, reusable widgets
├── test/                         # unit and widget tests, mirrors lib/
└── integration_test/             # end-to-end on a device or emulator
```

`domain` and `application` import no Flutter package (`package:flutter/...`);
they are plain Dart and test with `dart test`. Generated files
(`*.g.dart`, `*.freezed.dart`) are not hand-edited.

## Formatting

- `dart format` (80 columns, trailing commas as the formatter expects); do not
  hand-format. A trailing comma on a widget argument list is what makes the
  formatter break it one argument per line.
- Imports in order: `dart:`, `package:` (third party), the project's own
  `package:myapp/...`, then relative imports only within the same feature.
  Do not mix `package:myapp/` and relative imports for the same file. No unused
  import.
- `final` for every variable that is not reassigned, `const` for every
  compile-time constant and constant constructor (a `const` widget is not
  rebuilt).

## Language rules

- **Null safety:** avoid `!` and `late` unless the invariant is proven and
  commented; prefer a required parameter, `?.`, `??`, or a pattern. Do not
  return `null` for "empty": return an empty collection.
- **Types:** annotate public APIs and avoid `dynamic`; no `var` for a public
  member. Use `sealed` classes and pattern matching (`switch` expressions)
  for alternatives, and records for small immutable tuples. A state or entity
  class is immutable (`final` fields, `copyWith`; `freezed` or `equatable` for
  value equality).
- **Widgets:**
  - Split a large `build` method into widget classes, not into helper methods
    that return widgets (a class can be `const` and rebuilds on its own).
  - `build` is pure and cheap: no network, no file, no timer, no navigation, no
    state change. Side effects live in a view model, a controller or an event
    handler.
  - Keep a `Key` where the list or animation needs identity (`ValueKey`).
  - Dispose what you create (`AnimationController`, `TextEditingController`,
    `StreamSubscription`) in `dispose()`.
  - Never use a `BuildContext` after an `await` without checking `mounted`.
- **State management:** one approach per project (Riverpod, Bloc or Provider);
  the view model or notifier holds state and calls use cases; a widget
  renders state and sends events. Business rules are not in widgets.
- **Async:** `async`/`await` with `Future`/`Stream`; every `Future` is awaited
  or explicitly `unawaited`; cancel a subscription on dispose. Heavy work goes
  to an `Isolate` (`compute`), never on the UI thread.
- **Platform:** no `dart:io` in code that must run on the web; guard with
  `kIsWeb` or conditional imports. Strings shown to the user come from
  localisation (`flutter gen-l10n`, ARB files), not literals; colours and text
  styles from `Theme`, not hard-coded values. Add `Semantics` labels to
  non-text controls.
- Public declarations carry `///` documentation (a one-line summary first).
  No `print`; use a logger.

## Errors

Throw an `Exception` subclass for a recoverable failure and an `Error` only
for a programming bug; never `throw` a string. Catch a specific type
(`on StayNotFound catch (e)`), never a bare `catch` that swallows. At the
boundary of the application layer map an exception to a result type
(`Result`/`Either` or a sealed class) so the UI renders each failure as state
(loading, data, error). Report an uncaught error with `FlutterError.onError`
and `PlatformDispatcher.instance.onError`; do not show a stack trace or a
secret to the user.

## Tests

`flutter_test` for unit and widget tests, `integration_test` for end to end,
`mocktail` for fakes, golden tests for stable visuals. A widget test pumps the
widget (`pumpWidget`, `pump`, `pumpAndSettle`), finds by key, type or
semantics, and uses a fake clock and fake repository; no real network and no
fixed `Future.delayed`. Name a test for the behaviour. Cover the kinds of rule
17 of the overall skill. Run an end-to-end test on an emulator in a container
or the platform sandbox, never on the host desktop (`AGENTS.md`, "GUI testing").

## Tooling

`dart format --set-exit-if-changed .`, `flutter analyze` with the
`flutter_lints` (or stricter `very_good_analysis`) rule set in
`analysis_options.yaml`, `dart fix --apply`, `flutter test --coverage`. Commit
`pubspec.lock` for an app, and `analysis_options.yaml` with the code.

Review with `QC-FL-001`.
