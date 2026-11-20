# React conventions

React is written in TypeScript. The React documentation ("Thinking in React",
the Rules of React) and the TypeScript handbook are the rule source; this
sub-skill fixes the choices a project needs on top.

## Standard base

The current stable React (function components and hooks only; no class
component in new code) and TypeScript in `strict` mode (`"strict": true`,
`"noUncheckedIndexedAccess": true`). ECMAScript modules; the Node.js LTS
version is pinned in `package.json` (`engines`) and `.nvmrc`. A project that
cannot use TypeScript records the reason and uses JSDoc types checked by `tsc`.

## Naming

| Element | Convention | Example |
| --- | --- | --- |
| Component, type, interface, enum, type alias | `PascalCase` | `OrderListView`, `Stay` |
| Props type | component name plus `Props` | `OrderListViewProps` |
| Function, variable, parameter | `camelCase` | `readStays`, `byteCount` |
| Custom hook | `use` plus `PascalCase` | `useStays` |
| Event-handler prop / handler | `on` / `handle` plus event | `onSelect`, `handleSelect` |
| Constant (module-level, never reassigned) | `UPPER_SNAKE` | `MAX_RETRIES` |
| Enum member | `PascalCase` | `Status.NotFound` |
| Component file | `PascalCase.tsx`, one exported component | `OrderListView.tsx` |
| Other module file, folder | `kebab-case` | `stay-reader.ts`, `order-list/` |
| Test file | the file name plus `.test` | `OrderListView.test.tsx` |

- Booleans read as a question: `isLoading`, `hasError`, `canRetry`.
- A component is a noun; a hook and a handler are verbs.
- Prefer a `type` for unions and props; use `interface` where declaration
  merging or `extends` is needed. No `I` prefix.

## Project layout

Layers follow the `clean-architecture` skill ("Folder structure" and "Names per
language"). Under `src/`, a layer is a folder; the presentation layer is grouped
by feature:

```
myapp/
├── src/
│   ├── domain/            # entities, value objects, ports (types); no React import
│   ├── application/       # use-cases
│   ├── infrastructure/    # api/, storage/, config/; implements the ports
│   ├── presentation/
│   │   ├── features/orders/   # OrderListView.tsx, useOrders.ts, order-list.css
│   │   └── shared/            # design-system components, hooks, theme
│   └── main.tsx               # composition root: builds the dependencies, renders <App />
├── tests/                 # integration/ and e2e/ (unit tests sit beside the file)
└── package.json
```

`domain` and `application` import no `react` and no browser API; they test
with no DOM. Import through a layer's `index.ts` only, not into its folders.

## Formatting

- `prettier` with a checked-in config (2 spaces, single quotes or the
  project's setting, semicolons, trailing commas); do not hand-format.
- Imports in order: external packages, absolute project paths, relative paths,
  styles; `import type` for type-only imports; no default export except where
  a framework requires it (a route or page); no unused import.
- `const` by default, `let` only when reassigned, never `var`. `===` always.

## Language rules

- **Rules of React:** components and hooks are pure. A render does not mutate
  props, state or a variable outside it, and does no fetch, timer,
  subscription or DOM write. Side effects run in event handlers or
  `useEffect`. Call hooks at the top level of a component or custom hook,
  never in a condition, loop or nested function.
- **State:** keep the minimum state and derive the rest during render (no state
  that mirrors a prop or another state). Update immutably (`setItems(items =>
  [...items, item])`); never mutate state. Lift state to the nearest common
  parent; use context for data that many levels need, not for frequent
  updates. One server-state library (`@tanstack/react-query` or similar) for
  remote data; do not copy it into local state.
- **Effects:** use an effect only to synchronise with something outside React.
  Do not use it to compute a value, to react to a user event, or to reset
  state (use a `key`). Every effect lists all its dependencies (the
  `react-hooks/exhaustive-deps` rule is an error) and returns a cleanup for
  every subscription, timer and request (use `AbortController`).
- **Props and types:** type every prop; no `any` (use `unknown` and narrow); no
  non-null assertion `!` or `as` cast without a comment; model alternatives as
  a discriminated union. Pass few props; prefer composition (`children`, slots)
  over a flag that switches behaviour. Do not spread unknown props onto a DOM
  element.
- **Lists and keys:** a stable, unique `key` from the data (an id), never the
  array index for a list that can reorder.
- **Performance:** measure first. `React.memo`, `useMemo` and `useCallback`
  only where a profile shows a cost or a referential identity is required;
  split code with `lazy`/`Suspense` at the route level.
- **Business rules are not in components:** a component renders state and
  sends events; rules live in `domain`/`application` and are reached through a
  hook that is the view model.
- **Accessibility:** use semantic elements (`button`, `a`, `label`, `nav`),
  not a clickable `div`; every input has a label; every image has `alt`; the UI
  is operable by keyboard; ARIA only where no native element fits.
- **Security:** never `dangerouslySetInnerHTML` with unsanitised input; no
  secret in the bundle (anything in the client is public); validate data from
  the network at the boundary (a schema such as `zod`).
- Exported components, hooks and types carry TSDoc (`/** ... */`). No
  `console.log` committed; use a logger.

## Errors

Throw `Error` (or a subclass), never a string. `async` code uses `try`/`catch`
at a boundary that can act on the failure; never an empty `catch`. Map a
failure to UI state (loading, data, error) and show a message that holds no
stack trace or secret. Wrap each route or feature in an error boundary
(`react-error-boundary`) with a fallback. Handle a rejected promise: an
un-awaited promise is an error (`@typescript-eslint/no-floating-promises`).

## Tests

`vitest` (or `jest`) with React Testing Library and `@testing-library/user-event`;
`msw` to fake the network; `playwright` for end to end. Test what the user
sees and does: query by role, label or text, not by class or test id first;
no assertion on component internals or state. Use fake timers, never a fixed
sleep; await with `findBy*`/`waitFor`. Name a test for the behaviour. Unit
tests of `domain` and `application` need no DOM. Cover the kinds of rule 17 of
the overall skill. Run an end-to-end test in a container or the platform
sandbox, never on the host desktop (`AGENTS.md`, "GUI testing").

## Tooling

`prettier`, `eslint` with `typescript-eslint` (strict type-checked config),
`eslint-plugin-react`, `eslint-plugin-react-hooks` and `eslint-plugin-jsx-a11y`,
`tsc --noEmit`, a bundler (Vite or the framework's). Commit the lock file
(`package-lock.json`, `pnpm-lock.yaml`), `tsconfig.json`, the eslint and
prettier configuration.

Review with `QC-RX-001`.
