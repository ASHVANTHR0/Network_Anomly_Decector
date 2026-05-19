# Frontend Bug Fix Report

**Project:** AI-Based Intelligent Network Anomaly Detection System  
**Date:** 2026-05-19  
**Files Modified:** 6 files changed, 1 file created

---

## Bug #1 — Missing `postcss.config.js` (Critical)

**File:** `frontend/postcss.config.js` *(created)*  
**Severity:** Critical — Tailwind CSS completely non-functional without it

**Problem:**  
There was no `postcss.config.js` in the frontend root. Vite requires this file to route CSS through the PostCSS pipeline. Without it, the `@tailwind base`, `@tailwind components`, and `@tailwind utilities` directives in `style.css` are ignored — meaning zero Tailwind utility classes would render correctly in production.

**Fix:**  
Created `frontend/postcss.config.js` registering `tailwindcss` and `autoprefixer` as PostCSS plugins.

```js
// postcss.config.js
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

---

## Bug #2 — Dashboard Link Always Highlighted in Sidebar (High)

**File:** `frontend/src/App.vue`  
**Severity:** High — visual UX broken, wrong nav item highlighted

**Problem:**  
The global style targeted `.router-link-active` which Vue Router applies to **any** link that is a **prefix match** of the current URL. Since `/` is a prefix of every path, the Dashboard link (`to="/"`) was always styled as active — even when the user navigated to `/logs`.

```css
/* BEFORE — broken */
.router-link-active {
  @apply sidebar-item-active;   /* fires on every route because "/" matches everything */
}
```

**Fix:**  
Changed to `.router-link-exact-active`, which Vue Router only applies when the URL matches the link target **exactly**.

```css
/* AFTER — correct */
.router-link-exact-active {
  @apply sidebar-item-active;   /* fires only on the exact matching route */
}
```

---

## Bug #3 — Chart Shows 20 Oldest Records Instead of 20 Most Recent (High)

**File:** `frontend/src/views/Dashboard.vue`  
**Severity:** High — the "real-time" chart was plotting stale historical data

**Problem:**  
The API returns logs sorted `ORDER BY timestamp DESC`, so `logs[0]` is the newest record. The original loop ran from `length - 1` down to `length - 20`, which selects the **tail** of a newest-first array — i.e., the **oldest 20 records**. A real-time chart should display the most recent data.

```js
// BEFORE — shows 20 oldest records
const startIndex = Math.max(0, length - 20)
for (let i = length - 1; i >= startIndex; i--) {
  result.push(logs[i].score)   // logs[99]..logs[80] = 20 oldest in a newest-first array
}
```

**Fix:**  
Slice the first 20 entries (the 20 newest), then reverse them so the chart reads left=older → right=newer — the correct time-series direction.

```js
// AFTER — shows 20 most recent records in chronological order
const chartData = computed(() =>
  store.logs.slice(0, 20).reverse().map(log => log.score)
)
```

The same fix was applied to `chartLabels`.

---

## Bug #4 — `lastUpdate` Ref Defined and Updated But Never Used (Low)

**File:** `frontend/src/views/Dashboard.vue`  
**Severity:** Low — dead code / memory overhead

**Problem:**  
`lastUpdate` was declared as a `ref`, assigned in the `setInterval` callback every 5 seconds, but never referenced anywhere in the template or any computed property.

```js
// BEFORE — ref updated every 5s, never consumed
const lastUpdate = ref(new Date().toLocaleTimeString([], { hour12: false }))
// ...
interval = setInterval(() => {
  lastUpdate.value = new Date().toLocaleTimeString([], { hour12: false })
  store.fetchStats()
  store.fetchLogs()
}, 5000)
```

**Fix:**  
Removed the `lastUpdate` ref declaration and its assignment inside the interval.

---

## Bug #5 — Navbar Imports Unused Icons, Hardcodes SVGs Instead (Medium)

**File:** `frontend/src/components/Navbar.vue`  
**Severity:** Medium — causes Vue/lint warnings; bundle includes unused symbol references

**Problem:**  
`ShieldIcon`, `UserIcon`, and `BellIcon` were imported from `lucide-vue-next` in `<script setup>` but not used as components. The template had identical SVG paths manually hardcoded as raw `<svg>` elements, making the imports dead.

```js
// BEFORE — imports unused, SVGs are hardcoded inline
import { ShieldIcon, UserIcon, BellIcon } from 'lucide-vue-next'
```

```html
<!-- inline hardcoded SVG path instead of <ShieldIcon /> -->
<svg ... class="..."><path d="M20 13c0 5..."></path></svg>
```

**Fix:**  
Replaced the three hardcoded `<svg>` elements with the imported lucide components directly.

```html
<!-- AFTER — uses imported components -->
<ShieldIcon class="w-5 h-5 lg:w-6 lg:h-6 text-purple-500" />
<BellIcon class="w-4 h-4 lg:w-5 lg:h-5 text-gray-400 group-hover:text-purple-500 transition-colors" />
<UserIcon class="w-4 h-4 lg:w-5 lg:h-5 text-gray-400 group-hover:text-purple-500 transition-colors" />
```

---

## Bug #6 — Search Input Non-Functional (No `v-model`, No Filter Logic) (High)

**File:** `frontend/src/views/Logs.vue`  
**Severity:** High — entire search feature was a UI facade with no behavior

**Problem:**  
The search `<input>` had no `v-model` binding, so user keystrokes were never captured. There was also no computed property to filter `store.logs` — the table always rendered all records regardless of what was typed.

```html
<!-- BEFORE — input not bound to anything -->
<input type="text" placeholder="FILTER BY ATTRIBUTE..." class="..." />
```

**Fix:**  
Added `v-model="searchQuery"`, a `searchQuery` ref, a `filteredLogs` computed that filters by ID, timestamp, and score, and a `watch` that resets pagination when the query changes.

```html
<!-- AFTER — input bound and reactive -->
<input v-model="searchQuery" type="text" placeholder="FILTER BY ATTRIBUTE..." class="..." />
```

```js
const filteredLogs = computed(() => {
  let logs = store.logs
  if (searchQuery.value.trim()) {
    const q = searchQuery.value.toLowerCase()
    logs = logs.filter(l =>
      String(l.id).includes(q) ||
      new Date(l.timestamp).toLocaleString().toLowerCase().includes(q) ||
      String(l.score).includes(q)
    )
  }
  return logs
})
```

Also added **Status Filter Tabs** (All / Anomaly / Normal) to let users filter by anomaly status without typing.

---

## Bug #7 — Pagination Buttons Non-Functional (High)

**File:** `frontend/src/views/Logs.vue`  
**Severity:** High — pagination feature was a UI facade with no behavior

**Problem:**  
The PREV and NEXT buttons had no `@click` handlers. `currentPage` state didn't exist. The table showed `store.logs` directly (all 100 records) instead of a paginated slice.

```html
<!-- BEFORE — buttons do nothing -->
<button class="...">PREV</button>
<button class="...">NEXT</button>
```

**Fix:**  
Added `currentPage` ref, `totalPages` computed, `paginatedLogs` computed (sliced by `PAGE_SIZE = 10`), and wired up PREV/NEXT with `disabled` states.

```html
<!-- AFTER — fully functional pagination -->
<button @click="currentPage--" :disabled="currentPage <= 1" class="...">PREV</button>
<button @click="currentPage++" :disabled="currentPage >= totalPages" class="...">NEXT</button>
```

The footer now shows `Page X / Y` and `Showing N of M events`.

---

## Bug #8 — Missing Null Safety on Log Fields (Medium)

**File:** `frontend/src/views/Logs.vue`  
**Severity:** Medium — potential runtime errors if any log field is `null`

**Problem:**  
`log.src_bytes`, `log.dst_bytes`, and `log.duration` were accessed directly and passed to `.toLocaleString()` / `.toFixed()`. If any value is `null` (e.g., a malformed record), this throws a runtime TypeError and crashes the row render.

```html
<!-- BEFORE — crashes if field is null -->
<span>{{ log.src_bytes.toLocaleString() }}</span>
<span>{{ log.duration }}ms</span>
```

**Fix:**  
Applied nullish coalescing (`?? 0`) before calling any method on these fields.

```html
<!-- AFTER — safe fallback to 0 -->
<span>{{ (log.src_bytes ?? 0).toLocaleString() }}</span>
<span>{{ (log.duration ?? 0).toFixed(2) }}ms</span>
```

---

## Bug #9 — Chart Gradient Cache Never Invalidates on Resize (Medium)

**File:** `frontend/src/components/TrafficChart.vue`  
**Severity:** Medium — chart fill gradient renders incorrectly after browser window resize

**Problem:**  
`cachedGradient` was a `ref` set once on the first render and reused on every subsequent call. A `LinearGradient` is tied to specific pixel coordinates on the canvas. When the chart resizes (e.g., sidebar collapse, window resize), the canvas dimensions change but the old gradient — built for the old dimensions — kept being returned. This caused the fill to render with wrong proportions or cut off entirely.

```js
// BEFORE — gradient created once, never updated on resize
if (!cachedGradient.value) {
  const gradient = ctx.createLinearGradient(0, chartArea.top, 0, chartArea.bottom)
  // ...
  cachedGradient.value = gradient
}
return cachedGradient.value   // stale after resize
```

**Fix:**  
Removed the cache entirely. Chart.js calls the `backgroundColor` function only during paint, so recreating the gradient per-paint is cheap and always produces the correct result for the current canvas size. The unused `ref` and `watch` imports were also removed.

```js
// AFTER — gradient always matches current canvas dimensions
const gradient = ctx.createLinearGradient(0, chartArea.top, 0, chartArea.bottom)
gradient.addColorStop(0, 'rgba(168, 85, 247, 0.15)')
gradient.addColorStop(0.5, 'rgba(168, 85, 247, 0.05)')
gradient.addColorStop(1, 'rgba(168, 85, 247, 0)')
return gradient
```

---

## Summary

| # | File | Severity | Category |
|---|------|----------|----------|
| 1 | `postcss.config.js` (created) | Critical | Build / Config |
| 2 | `App.vue` | High | Vue Router |
| 3 | `Dashboard.vue` | High | Logic / Data |
| 4 | `Dashboard.vue` | Low | Dead Code |
| 5 | `Navbar.vue` | Medium | Unused Import |
| 6 | `Logs.vue` | High | Missing Feature |
| 7 | `Logs.vue` | High | Missing Feature |
| 8 | `Logs.vue` | Medium | Null Safety |
| 9 | `TrafficChart.vue` | Medium | Rendering |

**Total: 9 bugs fixed across 6 files**
