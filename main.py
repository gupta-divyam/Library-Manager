from time import perf_counter


def calc(text, typed, sec):
    a = text.split()
    b = typed.split()
    n = 0

    for i in range(min(len(a), len(b))):
        if a[i] == b[i]:
            n += 1

    total = max(len(a), len(b))
    acc = n / total * 100 if total else 0
    wpm = len(b) * 60 / sec if sec > 0 else 0

    return wpm, acc


def main():
    text = "The rain stopped just before noon. We walked down to the lake and watched a small duck swim under the wooden bridge."

    print("Typing Speed Tester")
    print("Type the paragraph below and press Enter to finish.\n")
    print(text)
    input("\nPress Enter to start the timer.")

    t = perf_counter()
    typed = input("> ")
    sec = perf_counter() - t

    wpm, acc = calc(text, typed, sec)

    print(f"Speed: {wpm:.1f} WPM")
    print(f"Accuracy: {acc:.1f}%")
    print(f"Time: {sec:.2f} seconds")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nTest canceled.")
