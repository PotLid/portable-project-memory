# Versioning and releases

[Semantic Versioning](https://semver.org/) covers installation paths, prompt entry points, stored handoff formats and validator behavior. The [manifest](../plugin/plugin.json) is the source of truth for stable `MAJOR.MINOR.PATCH` versions. The Git tag adds `v`. Storage markers change only when the on-disk contract changes.

| Change | Bump | From 4.1.0 |
| --- | --- | --- |
| Breaking installation or data format change | Major | 5.0.0 |
| Compatible new capability | Minor | 4.2.0 |
| Compatible fix | Patch | 4.1.1 |

Use the highest applicable bump. A documentation-only change can wait for the next release. Never move a published tag or replace a published package.

## Prepare

1. Start with a clean branch, fetch the previous release tag and commit your changes using descriptive subjects.
2. Run `python3 -I -B scripts/prepare_release.py patch`, substituting `minor` or `major` as appropriate. The script bumps the manifest and drafts the [changelog](../CHANGELOG.md) from commit subjects. Check the wording, document migration steps for breaking changes, and commit both files.
3. Run the checks below. The validator and installer tests use disposable projects. Packaging uses Python 3.9+ and Node 24. The final local command requires Antigravity.

```sh
python3 -I -B -m unittest discover -s tests -v
python3 -I -B scripts/package.py
npm pack ./dist/npm --ignore-scripts --pack-destination dist
VERSION=$(node -p "require('./plugin/plugin.json').version")
python3 -I -B scripts/check_release.py --tag "v$VERSION"
agy plugin validate dist/portable-project-memory-plugin.zip --strict
```

## Ship

After the reviewed changes reach `main`, wait for macOS, Linux and Windows tests on that commit. From the tested checkout, set `VERSION` as above.

```sh
git tag -a "v$VERSION" -m "Portable Project Memory v$VERSION"
git push origin "refs/tags/v$VERSION"
```

[Verify and release](../.github/workflows/verify.yml) runs the tests, checks the tag and changelog, compares both ZIPs and the packed npm files against a clean build, then publishes the GitHub release. After that job succeeds and before advancing `main`, start [Publish to npm](../.github/workflows/release.yml).

```sh
gh workflow run release.yml --ref main -f version="$VERSION"
```

Only `PotLid/portable-project-memory` on `main` in the `npm` environment can publish through this workflow. It uses [npm trusted publishing](https://docs.npmjs.com/trusted-publishers/) with short-lived GitHub identity and signed provenance. No saved npm token is required. The workflow checks that the commit matches the tag, downloads the GitHub ZIPs, compares the packed npm files, and checks the public registry after publication.

If verification times out after npm accepts a package, check `npm view portable-project-memory dist-tags` before retrying. Run the read-only public check on the tagged checkout with `python3 -I -B scripts/check_release.py --tag "v$VERSION" --published`. Never submit the same version twice.
