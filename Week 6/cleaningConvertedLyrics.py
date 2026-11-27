import json
with (
    open("Data/convertedLyrics.jsonl", mode="r", encoding="utf-8") as inputFile,
    open("Data/cleanConverted.jsonl", mode = "w", encoding = "utf-8") as outputFile,
):
    for line in inputFile:
        record = json.loads(line)
        if record.get("plainLyrics") is None:
            continue
        outputFile.write(line)
        