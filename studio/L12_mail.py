"""The mail of Long 12 (Not Quite): every letter he writes, and what is left of it in the morning. Nothing here is drawn, so script, pictures and sound can all read it.
Double brackets mark what stays: [[I need]]. Everything else is rubbed out. So no answer can hold a single letter that he has not written himself: that is the whole trick of the film, and check() proves it."""
import re

LETTERS = {
 'w1': ("To whoever finds this:",
        "I'm fine! [[I'm on a small island,]] and",
        "it's very nice here. [[There's a lighthouse,]] so it's",
        "not even dark. Please don't go to any trouble.",
        "I just wanted to say [[hello.]]"),
 'w2': ("Dear neighbor! I can't believe it! [[There's]] only",
        "one little problem: I'm out of [[water]]. I've looked",
        "under the stairs. I've looked [[under the]] crabs.",
        "But I'm fine!",
        "And how's your [[house]]?"),
 'w3': ("Dear neighbor! You were right about the water!",
        "Now I'm fine! I've got everything [[I need]]. If",
        "you ever want any [[help]], just say so!",
        "P.S. The crabs say hi."),
 'w4': ("Dear neighbor! [[Please]] hang in there! I put up a",
        "sign for you, so somebody's bound to [[turn]] up.",
        "The wind took my hat [[off]], but I'm fine!",
        "I'll leave [[the light]] on for you."),
 'w5': ("[[Help.]]",),
 'w7': ("I'm going to turn it off now.",
        "It's going to get really dark out there.",
        "Can [[you make it to morning]]?"),
}
ANSWERS = {'w1': "I'm on a small island, There's a lighthouse, hello.", 'w2': "There's water under the house", 'w3': "I need help", 'w4': "Please turn off the light", 'w5': "Help.", 'w7': "you make it to morning"}

def parts(row):
    """One row as [(text, stays)], cut at the brackets."""
    out, i = [], 0
    for m in re.finditer(r'\[\[(.*?)\]\]', row):
        if m.start() > i: out.append((row[i:m.start()], False))
        out.append((m[1], True)); i = m.end()
    if i < len(row): out.append((row[i:], False))
    return out
def full(key): return ' '.join(''.join(p for p, _ in parts(r)) for r in LETTERS[key])
def left(key): return ' '.join(' '.join(p for p, k in parts(r) if k) for r in LETTERS[key] if any(k for _, k in parts(r)))
def count(key): return len(full(key).split()), len(left(key).split())

# ---------------- night six: every word he knows (except crab). Night seven: the way her thumb goes through them ----------------
WORDS = ("yes no up down left right boat rock mother Tuesday sandwich hello water house door bed table chair window roof wall hand foot nose red blue green yellow big little long short old new hot cold "
         "the a and or but if then because maybe please thanks sorry good bad nice I you my your his her we they it is am are was will can never always every on in off out under over behind near far "
         "day night morning noon summer winter sun moon star cloud rain wind sea sand tree fish bird dog cat horse turn wave fix broke run walk jump sleep eat drink open close look see hear say ask "
         "name idea friend neighbor light dark switch stairs pen paper spoon fork shoe sock hat soup cheese apple banana pickle butter bread egg salt that this here there one two three too many "
         "piano trumpet dance song book lamp clock key ladder rope hammer nail bucket broom pillow blanket button zipper pocket elbow knee tooth tomorrow yesterday Wednesday Ohio triangle").split()
PATH1 = "my name is idea | I fix the light | my boat broke | I am on the rock | every night I wave my little sun | you never see it | your light is too big"
PATH2 = "up the stairs | red switch | turn it off | that is my pen"

def check():
    for k, a in ANSWERS.items():
        assert left(k) == a, (k, left(k), a); f = full(k); i = 0      # the answer, letter by letter, in this order inside the letter
        for ch in a.replace(' ', ''): i = f.index(ch, i) + 1
    for k in ('w1', 'w2', 'w3', 'w4'): assert full(k).count("I'm fine!") == 1 and "fine" not in left(k), k      # e11: he wrote it in every one, and it never came back
    ws = set(WORDS); assert 'crab' not in ws and 'crabs' not in ws and 'flashlight' not in ws and 'Ida' not in ws and 'lighthouse' not in ws
    for p in (PATH1, PATH2):
        for w in p.replace('|', ' ').split(): assert w in ws, w
    return True
if __name__ == '__main__':
    check()
    for k in LETTERS: print(k, count(k), '\n   ', full(k), '\n   ->', left(k))
    print(len(WORDS), 'words,', len(set(WORDS)), 'different')
