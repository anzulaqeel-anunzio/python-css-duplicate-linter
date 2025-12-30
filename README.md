# CSS Duplicate Selector Linter

A helpful utility that scans CSS files to find identical selectors defined multiple times. This helps identifying accidentally overridden styles or code bloat.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Bloat Detection**: Finds repeated `.class { ... }` definitions.
*   **Safety**: Ignores media queries (`@media`) and keyframes.
*   **Line Tracking**: Reports exactly where the duplicate occurs and where it was first defined.

## Usage

```bash
python run_linter.py [path]
```

### Examples

**1. Scan Project**
```bash
python run_linter.py styles/
```

**2. Detects**
```css
.btn { color: red; }
/* ... 500 lines later ... */
.btn { color: blue; } /* Flagged! */
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
