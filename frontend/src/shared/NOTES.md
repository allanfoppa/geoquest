# Notes

## 1. About the `shared/` folder

* I moved `ThemeToggle` to `shared/components` mainly to **keep a clear architectural example in the codebase**.
* In practice: **a feature should NEVER import anything directly from inside another feature**.
* If something is generic or used in multiple places without being tied to a specific business rule (button, modal, toggle, utility), put it in `shared`.

## 2. What if I need something from another feature without moving it to `shared`?

If the component/logic contains strong domain business rules and makes sense to stay in its original feature, **create a Public API (`index.ts`)** at the feature root to export only what's necessary.

* **Don't do this (direct internal import):**
```typescript
import { TreasureMap } from "../hunt-treasure/components/TreasureMap";
```

* **Do this (via Public API):**
First, expose it in `src/features/hunt-treasure/index.ts`:
```typescript
export { TreasureMap } from "./components/TreasureMap";
```

Then import it cleanly in the other feature:
```typescript
import { TreasureMap } from "@/features/hunt-treasure";
```

> **TL;DR:** Don't break folder encapsulation. It either goes to `shared`, or leaves through the front door (`index.ts` of the feature).