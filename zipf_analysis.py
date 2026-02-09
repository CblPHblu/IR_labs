import re
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def tokenize_text(text: str) -> list[str]:
    """Простая токенизация текста на слова."""
    text = text.lower()
    tokens = re.findall(r'[а-яёa-z0-9-]{3,}', text)
    return tokens


def read_corpus(corpus_path: str) -> str:
    """Читает текстовый корпус и возвращает объединённый текст."""
    text = ""
    try:
        with open(corpus_path, 'r', encoding='utf-8') as f:
            for line in f:
                text += line + " "
    except FileNotFoundError:
        print(f"Ошибка: файл {corpus_path} не найден")
        return ""
    return text


def compute_zipf(rank: np.ndarray, constant: float, exponent: float = 1.0) -> np.ndarray:
    """Вычисляет закон Ципфа: f(r) = C / r^exponent"""
    return constant / (rank ** exponent)


def compute_mandelbrot(rank: np.ndarray, constant: float, beta: float = 0.0, exponent: float = 0.85) -> np.ndarray:
    """Вычисляет модель Мандельброта: f(r) = C / (r + beta)^exponent"""
    return constant / ((rank + beta) ** exponent)


def generate_zipf_plot(corpus_path: str, output_path: str = "zipf_plot.png"):
    """Генерирует график распределения Ципфа для корпуса."""
    
    print(f"Читаю корпус из {corpus_path}...")
    corpus_text = read_corpus(corpus_path)
    
    if not corpus_text:
        return
    
    print("Токенизирую текст...")
    tokens = tokenize_text(corpus_text)
    
    print(f"Всего токенов: {len(tokens)}")
    
    freq_counter = Counter(tokens)
    sorted_freqs = sorted(freq_counter.values(), reverse=True)
    
    print(f"Уникальных терминов: {len(sorted_freqs)}")
    print(f"Топ-10 терминов: {sorted(freq_counter.items(), key=lambda x: x[1], reverse=True)[:10]}")
    
    ranks = np.arange(1, len(sorted_freqs) + 1)
    
    N_fit = min(100, len(sorted_freqs))
    fit_ranks = ranks[:N_fit]
    fit_freqs = np.array(sorted_freqs[:N_fit])
    
    zipf_constant = np.mean(fit_freqs * fit_ranks)
    mandelbrot_constant = np.mean(fit_freqs * ((fit_ranks + 0.0) ** 0.85))
    
    print(f"\nПараметры подгонки:")
    print(f"  Ципф: C = {zipf_constant:.2f}")
    print(f"  Мандельброт: C = {mandelbrot_constant:.2f}")
    
    zipf_values = compute_zipf(ranks, zipf_constant, exponent=1.0)
    mandelbrot_values = compute_mandelbrot(ranks, mandelbrot_constant, beta=0.0, exponent=0.85)
    
    plt.figure(figsize=(12, 8))
    
    plt.loglog(ranks, sorted_freqs, color='#1f77b4', linewidth=2, label='Термины корпуса (частоты)')
    plt.loglog(ranks, zipf_values, color='#ff7f0e', linestyle='--', linewidth=2, label='Ципф: C/r^1.0')
    plt.loglog(ranks, mandelbrot_values, color='#2ca02c', linestyle=':', linewidth=2, label='Мандельброт: C/(r+β)^0.85, β=0.00')
    
    plt.xlabel('Ранг термина (log)', fontsize=12)
    plt.ylabel('Частота (log)', fontsize=12)
    plt.title('Распределение Ципфа для текстового корпуса', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11, loc='upper right')
    plt.grid(True, which='both', alpha=0.3)
    
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\n✓ График сохранён в {output_path}")
    plt.close()


if __name__ == "__main__":
    import sys
    
    corpus_file = "corpus_dump.txt"
    output_file = "zipf_plot.png"
    
    if len(sys.argv) > 1:
        corpus_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    
    generate_zipf_plot(corpus_file, output_file)
