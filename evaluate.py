"""Run both retrieval settings. Only the optional benchmark needs psutil."""
import csv
import argparse
import threading
import time
from pathlib import Path
import psutil
from reader import MODELS, answer, build_index

def measure(db, question, k, model):
    process = psutil.Process()
    peak = [0]
    stop = threading.Event()
    def sample():
        while not stop.is_set():
            rss = process.memory_info().rss
            for child in process.children(recursive=True):
                try:
                    rss += child.memory_info().rss
                except psutil.NoSuchProcess:
                    pass
            peak[0] = max(peak[0], rss)
            stop.wait(0.05)
    thread = threading.Thread(target=sample)
    thread.start()
    try:
        start = time.perf_counter()
        result, hits = answer(db, question, k, model)
        seconds = time.perf_counter() - start
    finally:
        stop.set()
        thread.join()
    return result, hits, round(seconds, 3), round(peak[0] / 1048576, 1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--model", choices=MODELS, default="phi-3.5-mini")
    parser.add_argument("--chunk-words", type=int, choices=(110, 256), default=256)
    parser.add_argument("--passages", type=int, choices=(1, 3), nargs="+", default=[1, 3])
    args = parser.parse_args()
    source, destination = args.source, args.destination
    with source.open(encoding="utf-8-sig") as input_file:
        questions = list(csv.DictReader(input_file))
    db = build_index(args.chunk_words)
    with destination.open("x", newline="", encoding="utf-8-sig") as output:
        writer = csv.writer(output)
        writer.writerow([*questions[0], "model", "k", "answer", "retrieved_pdf_pages", "evidence", "seconds", "peak_RSS_MiB", "correct", "unsupported"])
        for k in args.passages:
            for row in questions:
                result, hits, seconds, rss = measure(db, row["question"], k, args.model)
                writer.writerow([*row.values(), args.model, k, result, "|".join(str(p) for p,s in hits), "\n".join(f"p{p}: {s}" for p,s in hits), seconds, rss, "", ""])
                output.flush()
