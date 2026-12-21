import base64
from pathlib import Path

INPUT_FILE =Path(__file__).parent / "base64.txt"

def main():
    if not INPUT_FILE.exists():
        print(f"找不到文件: {INPUT_FILE}")
        return

    lines = INPUT_FILE.read_text(encoding="utf-8").splitlines()
    print(f"读取文件: {INPUT_FILE.name}，共 {len(lines)} 行")
    print("-" * 50)

    for i, line in enumerate(lines, 1):
        line = line.strip()                      # 去掉行首尾的空格和换行
        if not line:                             # 空行跳过
            continue

        try:
            # 有的 base64 结尾的 "=" 可能被吃掉，这里按 4 的倍数补齐再解
            data = base64.b64decode(line + "=" * (-len(line) % 4))
            text = data.decode("utf-8", errors="replace")   # 字节 -> 字符串
        except Exception as exc:
            print(f"[{i}] 解码失败: {line} -> {exc}")
            continue

        print(f"[{i}] {text}")


if __name__ == "__main__":
    main()