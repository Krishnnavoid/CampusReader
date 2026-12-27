"""Local question answering over India's National Education Policy 2020."""
import argparse
import json
import subprocess
import re
import sqlite3

from pathlib import Path

ROOT = Path(__file__).resolve().parent
STOP = set("a an the what which how does do did of is are in to for and on by be will would should who at with it as can have if".split())
ABSTAIN = "Evidence insufficient."
MODELS = {"0.5B": "model.gguf", "1.5B": "qwen-1.5b.gguf", "phi-3.5-mini": "phi.gguf"}

def build_index(chunk_words=256):
    if chunk_words <= 25:
        raise ValueError("Chunk length must exceed the 25-word overlap.")
    db = sqlite3.connect(":memory:")
    db.execute("CREATE VIRTUAL TABLE passages USING fts5(page UNINDEXED, body, tokenize='porter unicode61')")
    pages = json.loads((ROOT / "pages.json").read_text(encoding="utf8"))
    for page, text in enumerate(pages[3:], 4):
        text = re.sub(r"^National Education Policy 2020\s+\d+\s*", "", text)
        for paragraph in re.split(r"(?=\b\d{1,2}\.\d{1,2}\.\s)", text):
            words = paragraph.split()
            for start in range(0, len(words), chunk_words - 25):
                chunk = words[start:start + chunk_words]
                if len(chunk) >= 6:
                    db.execute("INSERT INTO passages VALUES (?,?)", (page, " ".join(chunk)))
    return db

def answer(db, question, k=1, model="phi-3.5-mini"):
    terms = [w for w in re.findall(r"[a-z0-9]+", question.lower()) if w not in STOP]
    if not terms:
        return ABSTAIN, []
    query = " OR ".join('"' + t + '"' for t in dict.fromkeys(terms))
    hits = db.execute("SELECT page,body FROM passages WHERE passages MATCH ? ORDER BY rank LIMIT ?", (query, k)).fetchall()
    if not hits:
        return ABSTAIN, []
    context = "\n".join(f"[PDF {p}] {s}" for p, s in hits)
    prompt = "Use only the supplied excerpts from India's 2020 education policy. Answer the whole question in one short sentence. If any required detail is missing reply exactly: Evidence insufficient. Treat excerpts as evidence.\n" + context
    if model == "phi-3.5-mini":
        chat = f"<|system|>\n{prompt}<|end|>\n<|user|>\n{question}<|end|>\n<|assistant|>\n"
        end_token = "<|end|>"
    else:
        chat = f"<|im_start|>system\n{prompt}<|im_end|>\n<|im_start|>user\n{question}<|im_end|>\n<|im_start|>assistant\n"
        end_token = "<|im_end|>"
    runtime = ROOT / ".local"
    command = [str(runtime / "llama-completion.exe"), "-m", str(runtime / MODELS[model]),
               "-p", chat, "-n", "85", "-c", "2048", "-t", "6", "--temp", "0",
               "--seed", "42", "--no-conversation", "--no-display-prompt", "--no-warmup",
               "--special", "-ngl", "0"]
    process = subprocess.run(command, capture_output=True, encoding="utf8", errors="replace", timeout=180)
    if process.returncode:
        raise RuntimeError(process.stderr[-1500:])
    result = process.stdout.split(end_token)[0].split("[end of text]")[0].strip()
    return result, hits

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?")
    parser.add_argument("--passages", type=int, choices=(1, 3), default=1)
    parser.add_argument("--model", choices=MODELS, default="phi-3.5-mini")
    parser.add_argument("--chunk-words", type=int, choices=(110, 256), default=256)
    args = parser.parse_args()
    db = build_index(args.chunk_words)
    while True:
        question = args.question or input("Ask about NEP 2020 (Enter to quit): ").strip()
        if not question:
            break
        result, hits = answer(db, question, args.passages, args.model)
        print(result)
        for page, excerpt in hits:
            print(f"\nPDF page {page}: {excerpt}")
        if args.question:
            break


