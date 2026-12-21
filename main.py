"""Candidates considered (lesson check: one sentence to the alarm asking
for five more minutes, exact time evidence, self-confession, avoid pillow/
blanket-custody and dream-promotion title clusters):
1. Five more minutes: the pillow has custody and I cannot afford the lawyer.
2. Please, five more minutes - my 2:14 a.m. self already testified against
   me in the group chat, and I need time to find a lawyer.
3. Five more minutes, please: I set three alarms like a responsible adult,
   and I would hate for all three of us to be disappointed.
Picked 2: precise 2:14 a.m. evidence plus a self-incriminating twist; the
lawyer need gives the five minutes a concrete job.
"""
import os

LINE = (
    "Please, five more minutes: my 2:14 a.m. self already testified "
    "against me in the group chat, and I need five minutes to find a lawyer."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
