# Security

Please report security problems privately, through [GitHub's private reporting form](https://github.com/yuseferi/blood-lychee/security/advisories/new), not in a public issue. Only the latest version on `main` gets fixes.

## Known limits

- `blood-lychee` only reads files and does not use the network. A link such as `../../x` makes it check whether that path exists, also outside the folder you give it.
