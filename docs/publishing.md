# Publishing notes

To get an app into the [app store](https://apps.badge.emfcamp.org/):

1. App in its own public repo with `app.py` + `tildagon.toml` **at the root**.
2. Add the **`tildagon-app`** topic to the repo.
3. Create a **GitHub release** (e.g. `v0.0.1`).
4. The store auto-discovers it within ~15 minutes.

See the [publish docs](https://tildagon.badge.emfcamp.org/tildagon-apps/publish/).

Renaming a published app's repo changes its store code and its folder on the
badge, so installed copies stop updating.
