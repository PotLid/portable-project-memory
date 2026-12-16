# Versioning and releases

We use [Semantic Versioning](https://semver.org/) for the plugin and standalone skill. Set the stable version once in [plugin.json](../plugin/plugin.json) as `MAJOR.MINOR.PATCH`. Use the same number with a leading `v` for the Git tag. For example, version `4.0.0` uses tag `v4.0.0`.

The public contract includes the installation layout, prompt entry points, saved handoff formats, validator invocation and exit behavior.

| Change | Bump | Example starting at `4.0.0` |
| --- | --- | --- |
| Incompatible installation paths or a required change to stored records or CLI behavior | Major | `5.0.0` |
| Backward-compatible capability, such as an optional host integration | Minor | `4.1.0` |
| Compatible correction to a validator, script or prompt | Patch | `4.0.1` |

Use the highest applicable bump. Reset lower fields to zero. Never move a released tag or replace its files. A documentation-only edit can wait for the next release. The README badge follows the latest published release.

## What changed at 4.0.0

The former top-level skill became a plugin containing a skill. The distribution now offers a plugin ZIP and a separate skill ZIP. New projects start with two files. These changes to package and setup paths warrant a major release. Existing v2 Markdown layouts created by the v2 and v3 kits remain supported. The storage marker describes the record format and does not change with every release.

## Test and ship

1. Update the manifest and [release notes](release-notes.md). Include migration instructions for breaking changes. Keep the README heading free of version numbers.
2. Run the checks below from the repository root with Python 3.9+. Use the actual next tag. The installer tests use synthetic archives and temporary directories.
3. After the changes reach `main`, check the three operating system jobs. Create and push an annotated tag on that tested commit. For example, for a new `4.0.1` release use `git tag -a v4.0.1 -m "Portable Project Memory v4.0.1"` followed by `git push origin refs/tags/v4.0.1`.
4. [GitHub Actions](../.github/workflows/verify.yml) reruns the checks, verifies the tag against the manifest, builds both ZIPs and publishes them with `SHA256SUMS`. Only stable tags in the stated format can publish. A failed job leaves the release unpublished. Inspect the logs before retrying.
5. Download both published assets and verify their digests. Check the release badge after its cache refreshes.

```sh
python3 -I -B -m unittest discover -s tests -v
python3 -I -B scripts/package.py --tag v4.1.0
agy plugin validate dist/portable-project-memory-plugin.zip --strict
```

Omit `--tag` for an ordinary local build. The last check needs Antigravity. The ZIP filenames stay stable for download links. Each version has a distinct GitHub release URL.

## Publish to npm

The same build stages `dist/npm` with the plugin manifest’s version and the plugin ZIP’s file list. In an authenticated maintainer session, package the tagged source, inspect the contents, then publish the exact inspected tarball. Substitute the version you are releasing.

```sh
npm pack ./dist/npm --ignore-scripts --pack-destination ./dist
npm publish ./dist/portable-project-memory-4.1.0.tgz --access public --ignore-scripts --dry-run
npm publish ./dist/portable-project-memory-4.1.0.tgz --access public --ignore-scripts
npm view portable-project-memory@4.1.0 version dist.integrity
```

Publishing to npm is a separate maintainer step. GitHub Actions needs no npm credentials.
