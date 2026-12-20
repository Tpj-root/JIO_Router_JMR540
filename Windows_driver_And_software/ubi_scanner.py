
#!/usr/bin/env python3

from pathlib import Path

# --------------------------------------------------
# Configuration
# --------------------------------------------------

INPUT_FILE = "system.img"
OUTPUT_FILE = "ubi_report-admin.txt"

SEARCH_TEXT = b"administrator"

BEFORE_BYTES = 64
AFTER_BYTES = 64

# --------------------------------------------------
# Hex dump formatter
# --------------------------------------------------

def format_hex(data, start_offset):
    lines = []

    for i in range(0, len(data), 16):
        chunk = data[i:i + 16]

        hex_part = " ".join(f"{b:02X}" for b in chunk)

        ascii_part = "".join(
            chr(b) if 32 <= b <= 126 else "."
            for b in chunk
        )

        lines.append(
            f"{start_offset + i:08X}  "
            f"{hex_part:<47}  {ascii_part}"
        )

    return "\n".join(lines)


# --------------------------------------------------
# Main scanner
# --------------------------------------------------

def scan_ubi():

    file_path = Path(INPUT_FILE)

    if not file_path.exists():
        print(f"[ERROR] File not found: {INPUT_FILE}")
        return

    data = file_path.read_bytes()

    file_size = len(data)

    print("=" * 65)
    print("             UBI BINARY SCANNER")
    print("=" * 65)

    print(f"File       : {file_path}")
    print(f"File size  : {file_size:,} bytes")
    print(f"Search     : {SEARCH_TEXT!r}")
    print("=" * 65)

    results = []
    position = 0

    # Find ALL occurrences, including overlapping matches.
    while True:

        offset = data.find(SEARCH_TEXT, position)

        if offset == -1:
            break

        results.append(offset)

        position = offset + 1

    report = []

    report.append("UBI BINARY SCAN REPORT")
    report.append("=" * 70)
    report.append(f"File       : {file_path}")
    report.append(f"File size  : {file_size:,} bytes")
    report.append(f"Search     : {SEARCH_TEXT!r}")
    report.append(f"Total hits : {len(results)}")
    report.append("=" * 70)

    for index, offset in enumerate(results, start=1):

        start = max(0, offset - BEFORE_BYTES)

        end = min(
            file_size,
            offset + len(SEARCH_TEXT) + AFTER_BYTES
        )

        context = data[start:end]

        before = data[start:offset]
        matched = data[offset:offset + len(SEARCH_TEXT)]
        after = data[offset + len(SEARCH_TEXT):end]

        report.append("")
        report.append("#" * 70)

        report.append(f"MATCH NUMBER : {index}")
        report.append(f"HEX OFFSET   : 0x{offset:08X}")
        report.append(f"DEC OFFSET   : {offset:,}")
        report.append(f"BEFORE SIZE  : {len(before)} bytes")
        report.append(f"MATCH        : {matched!r}")
        report.append(f"AFTER SIZE   : {len(after)} bytes")

        report.append("-" * 70)
        report.append("MEMORY CONTEXT (32 BEFORE + MATCH + 32 AFTER)")
        report.append("-" * 70)

        report.append(format_hex(context, start))

        report.append("-" * 70)

    report.append("")
    report.append("=" * 70)
    report.append(f"SCAN COMPLETED: {len(results)} MATCHES")
    report.append("=" * 70)

    final_report = "\n".join(report)

    # Display report
    print(final_report)

    # Save report
    Path(OUTPUT_FILE).write_text(
        final_report,
        encoding="utf-8"
    )

    print(f"\n[OK] Report saved: {OUTPUT_FILE}")


# --------------------------------------------------
# Entry point
# --------------------------------------------------

if __name__ == "__main__":
    scan_ubi()
