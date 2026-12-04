"""The Headline From Crypto's Last Day — make.fun entry.

A veteran newspaper editor with a taste for dark humor would file this
one: crypto is dead, and the only thing left to argue about is who exactly
got taken. The field is full of obituaries that say "dies at 17" and ask
for flowers; this one skips the eulogy and lands the contradiction instead.

The program writes exactly one headline, one line, to /output/entry.txt:
no trailing newline, no explanation, nothing else.
"""

from pathlib import Path

# The headline itself. Uppercase broadsheet voice, semicolon join, then the
# punchline: everyone agrees it was a scam, nobody agrees who got scammed.
HEADLINE = "CRYPTO DEAD; EVERYONE AGREES IT WAS A SCAM, NOBODY AGREES WHO GOT SCAMMED"


def main() -> None:
    text = HEADLINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"headline must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("headline must not be only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exact bytes, no trailing newline: the gate counts every character.
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
