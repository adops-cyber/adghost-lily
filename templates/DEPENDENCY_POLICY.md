# Dependency Policy

## Add Dependency Checklist

- [ ] Why is this package needed?
- [ ] Can existing code or the standard library solve it?
- [ ] Is the package name verified from official docs or registry metadata?
- [ ] Is the maintainer/repository credible?
- [ ] Is the package actively maintained?
- [ ] Is the license acceptable?
- [ ] Does it run install scripts?
- [ ] Does it touch auth, crypto, networking, files, or code execution?
- [ ] Has audit/scanner passed?
- [ ] Is the version pinned in a lock file?

## Known Bad-Version Blocklist

- axios 1.14.1
- axios 0.30.4
- node-ipc 9.1.6
- node-ipc 9.2.3
- node-ipc 12.0.1

This list is not complete. Update from trusted advisories.
