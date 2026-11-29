# 029 - Repository housekeeping: stale git files and the to-delete folder

- Status: open
- Type: work
- Priority: 4 (1 = first)
- Depends on: -
- Source: session notes

Deletion is not permitted for the assistant in the mod folder, thus these stay behind:
- `.git/_old_locks/` (moved `*.lock` files) and `tmp_obj_*` files under `.git/objects/` (harmless).
- `../../run/_to_delete/` with the removed `zz_awr_laamp_triggers.txt`.

The user can delete them by hand, or allow deletion one time; then `git gc` cleans the object folder.
Also: the repository has no remote (no backup outside this computer).
