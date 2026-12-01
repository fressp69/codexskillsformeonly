# Troubleshooting and fallback

- **No Java/decompiler:** State what is missing and do not claim source decompilation. You can still inspect JAR metadata and extract safe resources if Python is available. Ask for a locally decompiled source bundle or offer these Windows commands after the user installs a verified decompiler:

```powershell
$Jar = (Resolve-Path '.\plugin.jar').Path
$Out = Join-Path $PWD 'analysis'
New-Item -ItemType Directory -Force -Path $Out | Out-Null
Get-FileHash $Jar -Algorithm SHA256
java -jar "$env:USERPROFILE\Tools\vineflower.jar" $Jar (Join-Path $Out 'decompiled')
```

- **Vineflower error:** Keep the log, try CFR with a trusted local JAR, then `javap` for bytecode. Do not conceal partial output.
- **Bad archive/unsafe path:** Stop extraction, report the rejected entry, and do not bypass traversal or symlink checks. Consider listing entries without extraction.
- **Obfuscated or partial source:** Search call sites and descriptors, compare bytecode, and label uncertain names/control flow. Do not invent readable identifiers.
- **Unsupported Java class version:** Report the class-file version, update the local JDK/decompiler from an official source, and retry in a separate output directory.
- **Large archive/timeouts:** Preserve the original and hash, narrow analysis to needed classes/resources, increase limits only after reviewing archive size and provenance.
- **No GitHub connector:** Do not imply repository access. Package results locally and give commands the user can review and run.
