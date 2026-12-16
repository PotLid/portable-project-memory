# Optional Beads installation

Markdown works offline with any text editor or chat. When the user or project needs [Beads](https://github.com/gastownhall/beads), install it only with permission. If you have no terminal, share these steps with the environment owner.

## 1. Check first

Read the project’s tool and storage rules. Check the CLI outside any repository before opening the store. To disable [usage metrics](https://github.com/gastownhall/beads/blob/v1.4.0/cmd/bd/metrics.go) in this session, first set `export BD_DISABLE_METRICS=1` or `$env:BD_DISABLE_METRICS = '1'`.

| Environment | Locate | Verify |
| --- | --- | --- |
| POSIX shell | `command -v bd` | `bd --version` |
| PowerShell | `Get-Command bd` | `bd --version` |

If the CLI is compatible, go to [BEADS.md](BEADS.md). The examples use Beads [1.4.0](https://github.com/gastownhall/beads/releases/tag/v1.4.0) for **new projects**. For an existing [1.3.4](https://github.com/gastownhall/beads/releases/tag/v1.3.4) project, substitute `1.3.4` throughout. The 1.4.0 database upgrade is one-way. Never open a migrated database with 1.3.x.

## 2. Install only the CLI

From the folder containing this guide, review and run the matching helper. Use the project’s Beads version in `MAJOR.MINOR.PATCH` form. Only archives pinned in [beads.sha256](tools/beads.sha256) are supported. Follow the project owner’s instructions for other releases or migrations.

Both helpers verify the archive, preserve existing files and skip installation if any `bd` is on PATH. Neither edits your profile or needs admin rights. For side-by-side versions, install manually in a separate directory and use the exact executable or approved wrapper.

### macOS and Linux · x64 or ARM64

```sh
sh tools/install-bd.sh 1.4.0
```

Uses `curl` or `wget`, standard Unix tools, `tar` with gzip, and `sha256sum`, `shasum` or `openssl`. Default destination is `$HOME/.local/bin/bd`. Set `PPM_BIN` to choose another absolute user-owned directory.

### Windows PowerShell · x64 or ARM64

```powershell
.\tools\install-bd.ps1 -Version 1.4.0
```

Uses `curl.exe` or `Invoke-WebRequest`, `Get-FileHash` and `Expand-Archive`. Default destination is `$HOME\.local\bin\bd.exe`. Use `-BinDirectory` for another fully qualified user-owned directory. The [Windows ARM64 build](https://github.com/gastownhall/beads/blob/v1.4.0/.goreleaser.yml) lacks CGO. Use an approved server configuration there. Skip the embedded initialization example.

## 3. Offline or manual installation

Transfer the matching official archive from an approved connected machine. Keep the exact filename in [beads.sha256](tools/beads.sha256). Supply the folder containing it. These commands never fall back to the network.

```sh
sh tools/install-bd.sh 1.4.0 "/path/to/archives"
```

```powershell
.\tools\install-bd.ps1 -Version 1.4.0 -OfflineDirectory 'D:\archives'
```

If scripts are unavailable, download through an approved browser or use `curl`. This example downloads the Linux x64 archive.

```sh
asset=beads_1.4.0_linux_amd64.tar.gz
curl -q -fL --proto '=https' --proto-redir '=https' -o "$asset" "https://github.com/gastownhall/beads/releases/download/v1.4.0/$asset"
sha256sum "$asset"
```

Compare the filename and SHA-256 with the bundled pins from the upstream `checksums.txt`. On macOS use `shasum -a 256` and on Windows use `Get-FileHash -Algorithm SHA256`. Stop on a mismatch. Extract only after verification. Place `bd` or `bd.exe` in an unused user-owned location. On Unix make it executable. For unsupported platforms see [upstream installation](https://github.com/gastownhall/beads/blob/v1.4.0/docs/getting-started/installation.md). If a required store is unreachable, return an unsaved handoff.

## 4. Verify and continue

**After a skip or failure, leave PATH alone.** After a successful install, check the exact new file first. Substitute your custom location if applicable.

| Shell | Check the new file | Optional, only after the version matches |
| --- | --- | --- |
| POSIX | `"$HOME/.local/bin/bd" --version` | `export PATH="$HOME/.local/bin:$PATH"` |
| PowerShell | `& (Join-Path $HOME '.local\bin\bd.exe') --version` | `$env:Path = "$(Join-Path $HOME '.local\bin');$env:Path"` |

These PATH changes last for the current shell and child processes. Repeat step 1 in the agent’s actual terminal or use the full path. Follow [BEADS.md](BEADS.md) to verify the project separately. To undo an install, remove only the executable you added and reverse your PATH change. Keep the project data.
