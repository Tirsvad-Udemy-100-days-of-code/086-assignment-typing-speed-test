# Rust conventions

The Rust API Guidelines and the Rust Style Guide (what `rustfmt` implements)
are the rule source; this sub-skill fixes the choices a project needs on top.

## Standard base

The 2024 edition (`edition = "2024"` in `Cargo.toml`) on the stable toolchain.
Pin the toolchain in `rust-toolchain.toml` and the minimum supported Rust
version in `rust-version`. A project may stay on an older edition and records
the reason. Use no `nightly` feature in a library.

## Naming

| Element | Convention | Example |
| --- | --- | --- |
| Crate, module, file | `snake_case` | `stay_reader`, `stay_reader.rs` |
| Type (`struct`, `enum`, `union`), trait, type alias | `PascalCase` | `StayReader`, `Stay` |
| Enum variant | `PascalCase` | `Status::NotFound` |
| Function, method, variable, parameter, field | `snake_case` | `read_stays`, `byte_count` |
| Constant, `static` | `UPPER_SNAKE` | `MAX_RETRIES` |
| Generic type parameter | short `PascalCase`, or a descriptive `PascalCase` | `T`, `ItemT` |
| Lifetime | short lowercase | `'a`, `'src` |
| Cargo feature | `kebab-case` | `serde-support` |

- A conversion follows the API Guidelines: `as_` (cheap, borrowed to borrowed),
  `to_` (costly or owned), `into_` (consumes `self`). A getter has no `get_`
  prefix (`len()`, not `get_len()`); `is_`/`has_` for booleans.
- An acronym is one word: `HttpClient`, `parse_url`, not `HTTPClient`.

## Project layout

Layers follow the `clean-architecture` skill ("Folder structure" and "Names per
language"). One Cargo workspace; a layer is a crate (or a module when the
project is small), and the dependency direction is enforced by the crate graph:
`domain` has no workspace dependency, `application` depends on `domain`, and
the outer crates depend on both.

```
myapp/
├── Cargo.toml             # [workspace], shared [workspace.lints]
├── crates/
│   ├── domain/            # entities, value objects, ports (traits)
│   ├── application/       # use cases
│   ├── infrastructure/    # persistence, config; implements the ports
│   └── presentation/      # binary: composition root and delivery
└── tests/                 # workspace integration tests (unit tests sit in the module)
```

## Formatting

- `rustfmt` with a checked-in `rustfmt.toml`, if any; defaults otherwise.
  Do not hand-format.
- `use` declarations: standard library, external crates, then `crate`/`self`/
  `super`, in groups; no glob import except a prelude or `use super::*` in a
  test module.
- One item per `use` path unless the items share a prefix; no unused import.

## Language rules

- **Ownership:** borrow by default (`&T`, `&mut T`); take ownership only when
  the function stores or consumes the value. Do not `clone()` to silence the
  borrow checker; say why when a clone is needed. Prefer `&str` over `&String`
  and `&[T]` over `&Vec<T>` in parameters.
- **Make invalid states unrepresentable:** an `enum` for alternatives, a
  newtype (`struct Email(String)`) for a validated or unit-bearing value,
  `Option` for "maybe". No sentinel value, no `bool` flag pair that allows an
  impossible combination.
- **`unsafe`:** forbidden by default (`#![forbid(unsafe_code)]`). Where it is
  needed it is confined to one small module, each block has a `// SAFETY:`
  comment that states the invariant, and it is wrapped in a safe API.
- No `unwrap()`, `expect()`, `panic!`, indexing that can go out of range or
  `todo!()` in library or production code; they are allowed in tests, and
  `expect("why this cannot fail")` is allowed where the invariant is proven.
- Prefer iterators and combinators over index loops; `match` is exhaustive with
  no `_ =>` arm on an enum you own, so a new variant is a compile error.
- Derive what is true of the type (`Debug` on every public type; `Clone`,
  `PartialEq`, `Eq`, `Hash`, `Default` only when the meaning is right). Public
  types are `#[non_exhaustive]` where the crate may add fields or variants.
- Traits are narrow, one per consumer need. Use generics (static dispatch) by
  default and `dyn Trait` where a heterogeneous collection or a plug-in is
  needed.
- Concurrency: share by message passing or `Arc<Mutex<T>>`/`RwLock` with the
  smallest critical section; never hold a lock across an `.await`. `Send` and
  `Sync` bounds are stated, not assumed. One async runtime per project.
- Public items carry `///` documentation with a one-line summary, and `# Errors`,
  `# Panics` and `# Safety` sections where they apply; examples are doctests.
  Enable `#![warn(missing_docs)]` in a library.
- No global mutable state; if unavoidable, `OnceLock`/`LazyLock` for init-once
  data, never `static mut`.

## Errors

Return `Result<T, E>`; propagate with `?`. A library defines a typed error
`enum` (derive with `thiserror`) with one variant per cause that a caller can
act on and keeps the source error (`#[source]`). An application's outermost
layer may use `anyhow` to add context (`.context("what failed")`). Never
discard a `Result` (`let _ =` needs a comment); never log and return the same
error. Panic only for a broken invariant (a bug), never for bad input or an
unavailable resource.

## Tests

The built-in harness. Unit tests in a `#[cfg(test)] mod tests` beside the code;
integration tests in `tests/`; documentation examples as doctests. Name a test
for the behaviour (`rejects_checkout_before_checkin`). Use `proptest` for
properties and boundary values, `tokio::test` (or the project's runtime) for
async, a fake clock and an in-memory port instead of sleeping or the network.
Run `cargo test` with `--all-features` in CI, and `cargo miri test` on code
that contains `unsafe`. Cover the kinds of rule 17 of the overall skill.

## Tooling

`rustfmt` (`cargo fmt --check`), `clippy` (`cargo clippy --all-targets
--all-features -- -D warnings`, with `clippy::pedantic` enabled and the
exceptions listed in `[workspace.lints]`), `cargo deny` or `cargo audit` for
licences and advisories, `cargo doc` with warnings as errors. Commit
`Cargo.lock` for a binary.

Review with `QC-RS-001`.
