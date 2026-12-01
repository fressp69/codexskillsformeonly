# Decompiler workflow

1. Run `python3 scripts/check_environment.py`. Use a supported local Java runtime and a trusted, version-pinned Vineflower JAR first; use CFR second. `javap -p -c -s` provides bytecode, not reconstructed source.
2. Set `VINEFLOWER_JAR=/path/to/vineflower.jar` or `CFR_JAR=/path/to/cfr.jar`. Obtain tools only from their official distribution channels and verify their published checksum/signature. This skill deliberately does not download binaries or assume internet access.
3. Run `python3 scripts/inspect_plugin.py input.jar --output work/inspection.json`. Check name, version, loader metadata and entry paths.
4. Run `python3 scripts/decompile.py input.jar work/decompiled --engine auto`. The wrapper logs output and applies a timeout. Review the log and source; a zero exit status does not guarantee every class was reconstructed correctly.
5. Run `python3 scripts/extract_resources.py input.jar work/resources`. The extractor rejects absolute/traversal paths, symlinks, large archives, excessive file counts and suspicious compression ratios. Its fixed limits are conservative defaults; do not weaken them without a reason.
6. Index and describe results using `index_classes.py` and `generate_metadata.py`. Store the original JAR read-only or preserve an untouched copy; record exact hash and any failures.

Example sequence:

```sh
python3 scripts/check_environment.py
python3 scripts/inspect_plugin.py plugin.jar --output work/inspection.json
python3 scripts/decompile.py plugin.jar work/decompiled
python3 scripts/extract_resources.py plugin.jar work/resources
python3 scripts/index_classes.py work/decompiled --output work/class-index.json
python3 scripts/generate_metadata.py plugin.jar --output work/metadata.json --decompiler 'Vineflower X.Y' --decompiled work/decompiled --resources work/resources
```

The scripts inspect file structure and metadata but do not load plugin classes. `javap` fallback requires JDK tools (`javap`, `jar`).
