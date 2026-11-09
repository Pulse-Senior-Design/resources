"""Build the statement with the unmodified default Pandoc PDF style."""

import argparse
from pathlib import Path
import subprocess
import os

from pypdf import PdfReader, PdfWriter


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=root / "Ethics_Statement.pdf")
    args = parser.parse_args()
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["pandoc", "Ethics_Statement.md", "--output", str(output)],
        cwd=root,
        check=True,
    )
    attachments = [
        root / "NOTICE.md",
        root / "Ethics/Privacy_Register.md",
        root / "Ethics/Audit_Record.md",
        root / "Ethics/dependencies.json",
        root / "Ethics/security-scan.json",
        root / "Ethics/cargo-tests.log",
    ]
    # Attach evidence without changing Pandoc's page contents or visual style.
    writer = PdfWriter(clone_from=output)
    for source in attachments:
        writer.add_attachment(source.name, source.read_bytes())
    temporary = output.with_suffix(".attached.pdf")
    with temporary.open("wb") as stream:
        writer.write(stream)
    os.replace(temporary, output)
    reader = PdfReader(output)
    for source in attachments:
        assert reader.attachments[source.name][0] == source.read_bytes()
    print(output)


if __name__ == "__main__":
    main()
