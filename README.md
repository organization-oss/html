# html

Pure HTML structural partials for static dashboards and documents.

## Layout

| Path | Holds |
| --- | --- |
| `src/base.html` | document shell |
| `src/dashboard.html` | dashboard shell |
| `src/components/` | cards, tables, navigation, forms, pagination, empty states |
| `examples/` | static gallery with inline styles |

## Validation

```bash
bash infra/scripts/ci.sh
```

## Rules

- Public asset package only.
- No JavaScript, TypeScript, or stylesheet files; consume `css` for styling.
- Versioned by tag.
