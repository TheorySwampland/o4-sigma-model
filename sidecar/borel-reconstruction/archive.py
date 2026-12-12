"""Build the anonymous review archive from the checked manifest, without Git metadata."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent
MANIFEST = "manifest.sha256"
DEST = ROOT / "output" / "borel-reconstruction.zip"


def reviewed_files():
    manifest = (ROOT / MANIFEST).read_bytes()
    files = {MANIFEST: manifest}
    for row in manifest.decode("utf-8").splitlines():
        digest, name = row.split("  ", 1)
        path = PurePosixPath(name)
        if path.is_absolute() or any(s.startswith(".") for s in path.parts):
            raise ValueError(f"Invalid member {name!r}")
        if name != str(path) or name in files:
            raise ValueError(f"Noncanonical or duplicate member {name!r}")
        source = ROOT.joinpath(*path.parts)
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Expected a regular file at {name!r}")
        data = source.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"Digest mismatch for {name!r}")
        files[name] = data
    return files


def main():
    files = reviewed_files()
    with ZipFile(DEST, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo("borel-reconstruction/" + name, (2026, 12, 12, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if name == "build.sh" else 0o100644) << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(DEST) as archive:
        if len(archive.namelist()) != len(files):
            raise ValueError("Archive size mismatch")
        for name, data in files.items():
            if archive.read("borel-reconstruction/" + name) != data:
                raise ValueError(f"Archive mismatch for {name!r}")
    print(f"{len(files)} files, SHA-256 {sha256(DEST.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
