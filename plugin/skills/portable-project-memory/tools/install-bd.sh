#!/bin/sh
# Install only the Beads CLI in a user-owned directory. No project operations.
set -eu
umask 077
fail() { printf '%s\n' "$*" >&2; exit 1; }
[ "$#" -ge 1 ] && [ "$#" -le 2 ] || fail 'Usage: sh tools/install-bd.sh VERSION [offline-directory]'
version=$1
printf '%s\n' "$version" | awk 'NR > 1 || !/^[0-9]+\.[0-9]+\.[0-9]+$/ {exit 1}' ||
    fail 'Use a pinned Beads version in MAJOR.MINOR.PATCH form'
dest=${PPM_BIN:-${HOME:?Set HOME or PPM_BIN}/.local/bin}
case $dest in /*) ;; *) fail 'PPM_BIN must be an absolute path' ;; esac
if command -v bd >/dev/null 2>&1; then
    printf 'Existing bd on PATH (%s). Left unchanged. Check bd --version.\n' "$(command -v bd)"
    exit 0
fi
target=$dest/bd
if [ -e "$target" ] || [ -L "$target" ]; then
    fail "Destination occupied: $target. Check it and PATH before proceeding."
fi
case $(uname -s) in Darwin) os=darwin ;; Linux) os=linux ;; *) fail 'Use the manual path in INSTALL.md' ;; esac
case $(uname -m) in x86_64|amd64) arch=amd64 ;; arm64|aarch64) arch=arm64 ;; *) fail 'Unsupported CPU. See INSTALL.md' ;; esac
asset=beads_${version}_${os}_${arch}.tar.gz
sums=$(dirname "$0")/beads.sha256
expected=$(awk -v name="$asset" '$2 == name {print $1}' "$sums")
[ "${#expected}" -eq 64 ] || fail "Expected one SHA-256 pin for $asset. Check tools/beads.sha256."
case $expected in *[!0-9a-f]*) fail "Invalid SHA-256 for $asset" ;; esac
url=https://github.com/gastownhall/beads/releases/download/v$version/$asset
command -v tar >/dev/null || fail 'Need tar with gzip support. See INSTALL.md'
if command -v sha256sum >/dev/null; then hash() { sha256sum < "$1"; }
elif command -v shasum >/dev/null; then hash() { shasum -a 256 < "$1"; }
elif command -v openssl >/dev/null; then hash() { openssl dgst -sha256 -r < "$1"; }
else fail 'No SHA-256 utility. See INSTALL.md'; fi

mkdir -p "$dest"
tmp=$(mktemp -d "$dest/.bd-XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
file=$tmp/download.tar.gz
if [ "$#" -eq 2 ]; then
    [ -n "$2" ] || fail 'Supply a directory with the release archive'
    cp "$2/$asset" "$file"
elif command -v curl >/dev/null; then
    curl -q -fsSL --proto '=https' --proto-redir '=https' --retry 2 --max-time 300 -o "$file" "$url"
elif command -v wget >/dev/null; then
    wget -O "$file" "$url"
else
    fail "No curl or wget. Transfer $asset and use the offline option."
fi
actual=$(hash "$file")
[ "${actual%% *}" = "$expected" ] || fail "SHA-256 mismatch for $asset. No executable installed."
# macOS archives use ./bd, Linux archives use bd. Extract just the executable.
member=$(tar -tzf "$file" | awk '$0 == "bd" || $0 == "./bd" {print}')
case $member in bd|./bd) ;; *) fail 'Unexpected archive contents' ;; esac
tar -xOzf "$file" "$member" > "$tmp/bd"
[ -s "$tmp/bd" ] || fail 'Executable is empty'
chmod 755 "$tmp/bd"
ln "$tmp/bd" "$target" || fail 'Could not place bd without overwriting. See INSTALL.md'
printf 'Verified %s and installed %s. Check its version and PATH before use.\n' "$asset" "$target"
