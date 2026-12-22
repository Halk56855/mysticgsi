import pathlib
import sys


def main() -> None:
    if len(sys.argv) < 2:
        return

    prop_path = pathlib.Path(sys.argv[1])
    if not prop_path.is_file():
        return

    lines = prop_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    target_keys = {
        "ro.product.property_source_order",
        "persist.sys.usb.config",
        "ro.secure",
        "ro.debuggable",
        "ro.control_privapp_permissions",
        "ro.config.knox",
        "ro.config.dmverity",
    }

    last_index: dict[str, int] = {}
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if "=" in stripped and not stripped.startswith("#"):
            key = stripped.split("=", 1)[0].strip()
            if key in target_keys:
                last_index[key] = idx

    cleaned: list[str] = []
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if "=" in stripped and not stripped.startswith("#"):
            key = stripped.split("=", 1)[0].strip()
            if key in target_keys and last_index.get(key) != idx:
                continue
        cleaned.append(line)

    prop_path.write_text("\n".join(cleaned) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
