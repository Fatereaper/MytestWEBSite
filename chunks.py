
#!/usr/bin/env python3

import sys
import json

JSON_FILE = "/opt/zabbix/cs_state.json"


def main():
    if len(sys.argv) < 2:
        print("not_found")
        return

    hostname = sys.argv[1].strip().split(".")[0]

    with open(JSON_FILE, "r", encoding="utf-8") as file:
        chunks_total = json.load(file)

    data = chunks_total.get("data", [])

    if not isinstance(data, list):
        print("not_found")
        return

    # Режим 1: обнаружение чанков
    # chunks.py["server01"]
    if len(sys.argv) == 2:
        result = {"data": []}

        for chunk in data:
            node = str(
                chunk.get("{#NODE}", "")
            ).strip().split(".")[0]

            if node == hostname:
                result["data"].append({
                    "{#CHUNK}": str(chunk["{#CHUNK}"]),
                    "{#NODE}": str(chunk["{#NODE}"])
                })

        print(json.dumps(result, ensure_ascii=False))
        return

    # Режим 2: получение статуса чанка
    # chunks.py["server01","1025"]
    chunk_id = sys.argv[2].strip()

    found = False

    for chunk in data:
        node = str(
            chunk.get("{#NODE}", "")
        ).strip().split(".")[0]

        current_chunk = str(
            chunk.get("{#CHUNK}", "")
        ).strip()

        if node == hostname and current_chunk == chunk_id:
            print(str(chunk.get("{#STAT}", "not_found")))
            found = True
            break

    if not found:
        print("not_found")


if __name__ == "__main__":
    main()
