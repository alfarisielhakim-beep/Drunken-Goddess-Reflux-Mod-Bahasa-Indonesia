import argparse
import glob
import json
import os
import re
import struct

TAG_RE = re.compile(r"<[^>]+>|\{[^}]+\}|%[sdif]")
TEXT_SUBDIR = os.path.join("PUKEY_GODDESS_SHOT_TRICK", "Content", "Bacchus", "Text")


def read_fstr(b, o):
    ln, = struct.unpack_from("<i", b, o)
    o += 4
    if ln == 0:
        return "", o
    if ln > 0:
        raw = b[o:o + ln]
        if raw[-1:] != b"\x00":
            raise ValueError(f"Expected null terminator at offset {o + ln - 1}")
        return raw[:-1].decode("utf-8", errors="replace"), o + ln
    n = -ln
    raw = b[o:o + n * 2]
    if raw[-2:] != b"\x00\x00":
        raise ValueError(f"Expected UTF-16 null terminator at offset {o + n * 2 - 2}")
    return raw[:-2].decode("utf-16le"), o + n * 2


def write_fstr(s):
    if s == "":
        return struct.pack("<i", 0)
    try:
        raw = s.encode("ascii")
        return struct.pack("<i", len(raw) + 1) + raw + b"\x00"
    except UnicodeEncodeError:
        raw = s.encode("utf-16le")
        return struct.pack("<i", -(len(raw) // 2 + 1)) + raw + b"\x00\x00"


def parse_uexp(path):
    b = open(path, "rb").read()
    o = 0
    hdr = b[o:o + 2]
    o += 2
    n_lang, = struct.unpack_from("<i", b, o)
    o += 4
    langs = []
    for _ in range(n_lang):
        s, o = read_fstr(b, o)
        langs.append(s)
    n_rows, = struct.unpack_from("<i", b, o)
    o += 4
    rows = []
    for i in range(n_rows):
        rhdr = b[o:o + 2]
        o += 2
        key, o = read_fstr(b, o)
        n_vals, = struct.unpack_from("<i", b, o)
        o += 4
        if n_vals != n_lang:
            raise ValueError(f"Row {i} ({key}): n_vals={n_vals} != n_lang={n_lang}")
        vals = []
        for _ in range(n_vals):
            v, o = read_fstr(b, o)
            vals.append(v)
        rows.append((rhdr, key, vals))
    trailer = b[o:]
    return hdr, langs, rows, trailer, len(b)


def serialize_uexp(hdr, langs, rows, trailer):
    out = bytearray()
    out += hdr
    out += struct.pack("<i", len(langs))
    for lang in langs:
        out += write_fstr(lang)
    out += struct.pack("<i", len(rows))
    for rhdr, key, vals in rows:
        out += rhdr
        out += write_fstr(key)
        out += struct.pack("<i", len(vals))
        for v in vals:
            out += write_fstr(v)
    out += trailer
    return bytes(out)


def find_unique_qword_offset(data, val, label):
    hits = [off for off in range(len(data) - 8) if struct.unpack_from("<q", data, off)[0] == val]
    if len(hits) != 1:
        raise ValueError(f"Expected 1 hit for {label}={val}, got {hits}")
    return hits[0]


def resolve_text_dir(root):
    candidate = os.path.join(root, TEXT_SUBDIR)
    return candidate if os.path.isdir(candidate) else root


def cmd_export(args):
    unpacked_dir = resolve_text_dir(args.unpacked)
    os.makedirs(args.json_en, exist_ok=True)
    files = sorted(glob.glob(os.path.join(unpacked_dir, "*.uexp")))
    if not files:
        raise FileNotFoundError(f"No .uexp files found in {unpacked_dir}")
    total_keys = 0
    for fp in files:
        stem = os.path.splitext(os.path.basename(fp))[0]
        _, langs, rows, _, _ = parse_uexp(fp)
        en_idx = langs.index("en")
        obj = {key: vals[en_idx] for _, key, vals in rows}
        out_path = os.path.join(args.json_en, stem + ".json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
        total_keys += len(obj)
        print(f"EXPORTED {stem}.json ({len(obj)} keys)")
    print(f"TOTAL_FILES={len(files)} TOTAL_KEYS={total_keys}")


def cmd_build(args):
    unpacked_dir = resolve_text_dir(args.unpacked)
    stage_dir = os.path.join(args.stage, TEXT_SUBDIR)
    os.makedirs(stage_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(unpacked_dir, "*.uexp")))
    if not files:
        raise FileNotFoundError(f"No .uexp files found in {unpacked_dir}")
    total_keys = 0
    warn_count = 0
    for fp in files:
        stem = os.path.splitext(os.path.basename(fp))[0]
        uasset_fp = fp[:-5] + ".uasset"
        id_json_fp = os.path.join(args.json_id, stem + ".json")
        if not os.path.exists(id_json_fp):
            raise FileNotFoundError(f"Missing translation file: {id_json_fp}")
        id_data = json.load(open(id_json_fp, "r", encoding="utf-8"))

        en_data = None
        if args.json_en:
            en_json_fp = os.path.join(args.json_en, stem + ".json")
            if os.path.exists(en_json_fp):
                en_data = json.load(open(en_json_fp, "r", encoding="utf-8"))

        hdr, langs, rows, trailer, orig_len = parse_uexp(fp)
        en_idx = langs.index("en")
        expected_keys = [key for _, key, _ in rows]

        if set(expected_keys) != set(id_data.keys()):
            missing = sorted(set(expected_keys) - set(id_data.keys()))[:10]
            extra = sorted(set(id_data.keys()) - set(expected_keys))[:10]
            raise ValueError(f"{stem}: key mismatch missing={missing} extra={extra}")

        new_rows = []
        for rhdr, key, vals in rows:
            iv = id_data[key]
            if not isinstance(iv, str):
                raise ValueError(f"{stem}:{key} value is not a string")
            ev = en_data[key] if en_data is not None else vals[en_idx]
            if ev.strip() and not iv.strip():
                raise ValueError(f"{stem}:{key} empty translation for non-empty source {ev!r}")
            etags = sorted(TAG_RE.findall(ev))
            itags = sorted(TAG_RE.findall(iv))
            if etags != itags:
                warn_count += 1
                print(f"WARN TAG {stem}:{key} en={etags} id={itags}")
            nv = list(vals)
            nv[en_idx] = iv
            new_rows.append((rhdr, key, nv))

        new_uexp = serialize_uexp(hdr, langs, new_rows, trailer)
        orig_uasset = open(uasset_fp, "rb").read()
        orig_serial = orig_len - 4
        orig_bulk = len(orig_uasset) + orig_serial

        serial_off = find_unique_qword_offset(orig_uasset, orig_serial, f"{stem}.SerialSize")
        bulk_off = find_unique_qword_offset(orig_uasset, orig_bulk, f"{stem}.BulkDataStartOffset")

        new_serial = len(new_uexp) - 4
        new_bulk = len(orig_uasset) + new_serial

        new_uasset = bytearray(orig_uasset)
        struct.pack_into("<q", new_uasset, serial_off, new_serial)
        struct.pack_into("<q", new_uasset, bulk_off, new_bulk)

        with open(os.path.join(stage_dir, stem + ".uasset"), "wb") as f:
            f.write(new_uasset)
        with open(os.path.join(stage_dir, stem + ".uexp"), "wb") as f:
            f.write(new_uexp)

        total_keys += len(new_rows)
        print(f"BUILT {stem} rows={len(new_rows)} uexp={orig_len}->{len(new_uexp)}")

    print(f"BUILD_OK files={len(files)} total_keys={total_keys} tag_warnings={warn_count}")


def cmd_verify(args):
    verify_dir = resolve_text_dir(args.verify)
    files = sorted(glob.glob(os.path.join(verify_dir, "*.uexp")))
    if not files:
        raise AssertionError(f"No .uexp files found in {verify_dir}")
    total_keys = 0
    for fp in files:
        stem = os.path.splitext(os.path.basename(fp))[0]
        id_data = json.load(open(os.path.join(args.json_id, stem + ".json"), "r", encoding="utf-8"))
        _, langs, rows, trailer, _ = parse_uexp(fp)
        en_idx = langs.index("en")
        assert trailer == bytes.fromhex("00000000c1832a9e"), f"{stem}: bad trailer {trailer.hex()}"
        assert len(rows) == len(id_data), f"{stem}: row count mismatch"
        for _, key, vals in rows:
            assert key in id_data, f"{stem}: missing key {key}"
            assert vals[en_idx] == id_data[key], f"{stem}:{key} mismatch"
        total_keys += len(rows)
        print(f"VERIFIED {stem} ({len(rows)} keys)")
    print(f"VERIFY_OK files={len(files)} total_keys={total_keys}")


def main():
    parser = argparse.ArgumentParser(
        description="Export, rebuild, and verify DA_LocalizeTextData_*.uasset/.uexp for Drunken Goddess Reflux."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_exp = sub.add_parser("export", help="Export English strings from unpacked .uexp files to JSON.")
    p_exp.add_argument("--unpacked", required=True, help="Directory from `retoc to-legacy`.")
    p_exp.add_argument("--json-en", required=True, help="Output directory for English JSON files.")

    p_bld = sub.add_parser("build", help="Patch unpacked .uasset/.uexp files with translated JSON.")
    p_bld.add_argument("--unpacked", required=True, help="Directory containing original legacy .uasset/.uexp files.")
    p_bld.add_argument("--json-id", required=True, help="Directory containing translated Indonesian JSON files.")
    p_bld.add_argument("--json-en", help="Optional directory containing source English JSON files for tag checks.")
    p_bld.add_argument("--stage", required=True, help="Output staging directory for `retoc to-zen`.")

    p_ver = sub.add_parser("verify", help="Verify re-extracted .uexp files match translated JSON.")
    p_ver.add_argument("--verify", required=True, help="Directory from re-running `retoc to-legacy` on the mod.")
    p_ver.add_argument("--json-id", required=True, help="Directory containing translated Indonesian JSON files.")

    args = parser.parse_args()
    {"export": cmd_export, "build": cmd_build, "verify": cmd_verify}[args.cmd](args)


if __name__ == "__main__":
    main()
