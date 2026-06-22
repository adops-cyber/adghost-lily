# 07 — Frontend Engineering Checklist

<tldr>Build a frontend that is clear, secure, maintainable, and observable.</tldr>

## Goal

Build a frontend that is clear, secure, maintainable, and observable.

## Checks

- Route structure is clear.
- Components are reusable but not overabstracted.
- Forms validate client-side and server-side.
- Auth-protected routes are guarded.
- Role-based UI is not trusted as security.
- API errors are handled.
- Loading, empty, error, and success states exist.
- No API keys or secrets are shipped to the browser.
- Sensitive business logic is not only in frontend.
- Images and assets are optimized.
- Accessibility basics exist.
- Analytics events are meaningful.

## Stack Notes

- React/Next: separate server/client boundaries; avoid leaking server secrets.
- Astro: ideal for static/SEO pages and content sites; add backend only where needed.
- Vue/Nuxt/SvelteKit: keep data loading and auth boundaries explicit.
- Plain HTML/static: great for simple sites; use backend/proxy for sensitive calls.

## Prompt

```md
Review my frontend plan/code.
Check routing, components, forms, API handling, auth guards, role-based UI, loading/error/empty states, mobile UX, accessibility, performance, and whether secrets or sensitive logic are exposed.
```
