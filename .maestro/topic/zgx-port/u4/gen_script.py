import json, random, sys
random.seed(4)
WORDS = ("engine fold stream doc harness viewport layout paint scroll frame transcript reducer loro patch virtual row "
         "measure shape glyph atlas signal effect binding script queue drain worker socket").split()
def para(n):
    return " ".join(random.choice(WORDS) for _ in range(n)).capitalize() + ".\n\n"
def block(i):
    k = i % 5
    if k == 0: return f"## Section {i}\n\n" + para(60)
    if k == 1: return para(90)
    if k == 2: return "- " + "\n- ".join(para(12).strip() for _ in range(5)) + "\n\n"
    if k == 3: return "```rust\nfn f%d(x: u32) -> u32 {\n    let y = x + %d;\n    y * 2\n}\n```\n\n" % (i, i)
    return "| a | b | c |\n|---|---|---|\n" + "".join(f"| {random.choice(WORDS)} | {random.choice(WORDS)} | {j} |\n" for j in range(5)) + "\n"
def seed(n):
    return [{"type": "textDelta", "text": "".join(block(i) for i in range(40))},
            {"type": "toolCall", "id": f"s{n}", "call": {"command": f"cargo test -p seed{n}", "kind": "exec"}},
            {"type": "toolResult", "id": f"s{n}", "isError": False, "output": "ok"},
            {"type": "textDelta", "text": "".join(block(i) for i in range(40, 60))}]
stream = []
i = 0
while len(stream) < 2 * 4000:
    text = block(i); i += 1
    for at in range(0, len(text), 24):
        stream.append({"type": "textDelta", "text": text[at:at + 24]})
        stream.append({"sleep": 40})
turns = [{"match": f"seed{n}", "steps": seed(n)} for n in range(8)]
turns.append({"match": "stream", "steps": stream})
json.dump(turns, open(sys.argv[1], "w"))
print("turns", len(turns), "stream steps", len(stream), "at 25 deltas/s lasts", len(stream) / 2 / 25, "s")
