import sys
import os
from faster_whisper import WhisperModel

# ----------------------------------------
# よく間違える言葉の置換辞書（自由に追加してOK）
# 「間違い」: 「正しい表記」
# ----------------------------------------
REPLACEMENTS = {
    "下振り名所": "霜降り明星",
    "下振り": "霜降り",
    "オールデートリポン": "オールナイトニッポン",
    "オールナイトリポン": "オールナイトニッポン",
    "せいえ": "せいや",
    "風数": "フースーヤー",
    "転職": "電飾",
}

# ----------------------------------------
# 固有名詞・よく出る言葉のヒント（精度向上）
# ----------------------------------------
INITIAL_PROMPT = (
    "霜降り明星のオールナイトニッポン。せいや、粗品、フースーヤー、"
    "ニッポン放送、リスナー、コーナー、メール、電飾、"
    "霜降り明星、お笑い、漫才、ツッコミ、ボケ。"
)


def apply_replacements(text):
    for wrong, correct in REPLACEMENTS.items():
        text = text.replace(wrong, correct)
    return text


def transcribe(audio_path):
    print(f"\n読み込み中: {audio_path}")
    print("モデルを準備中（初回のみダウンロードが走ります）...\n")

    model = WhisperModel("small", device="cpu", compute_type="int8")

    print("文字起こし開始...（2時間の音声で30〜60分ほどかかります）\n")
    segments, info = model.transcribe(
        audio_path,
        language="ja",
        beam_size=5,
        initial_prompt=INITIAL_PROMPT,
    )

    output_path = os.path.splitext(audio_path)[0] + "_transcript.txt"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"【文字起こし】{os.path.basename(audio_path)}\n")
        f.write("=" * 60 + "\n\n")

        for segment in segments:
            minutes = int(segment.start // 60)
            seconds = int(segment.start % 60)
            text = apply_replacements(segment.text.strip())
            line = f"[{minutes:02d}:{seconds:02d}] {text}"
            f.write(line + "\n")
            print(line)

    print(f"\n✅ 完了！保存先: {output_path}")
    print("\nこのテキストをClaudeに貼り付けて、まとめを作ってもらいましょう。")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("=" * 60)
        print("  霜降り明星ANN 文字起こしツール")
        print("=" * 60)
        print("\n使い方：音声ファイル（mp3など）をこのファイルに")
        print("ドラッグ＆ドロップするか、パスを直接入力してください。\n")
        audio_path = input("音声ファイルのパス: ").strip().strip('"')
    else:
        audio_path = sys.argv[1]

    if not os.path.exists(audio_path):
        print(f"\n❌ エラー: ファイルが見つかりません → {audio_path}")
        input("\nEnterキーで終了...")
        sys.exit(1)

    transcribe(audio_path)
    input("\nEnterキーで終了...")
