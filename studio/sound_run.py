"""The tune of the light (story.md). It is heard whenever the light is there, always the same six notes, so that people know it before they see anything: D, up to A, G, E, F, D. Every episode from Night 26 on takes it from here."""
from sound_more import *
LIGHT = ((293.66, .5), (440.0, 1.5), (392.0, .5), (329.63, .5), (349.23, 1.0), (293.66, 2.0))      # note, beats
def lighttune(beat=.70, voice='glass', up=2.0, notes=LIGHT, g=1.0, echo=True):
    """The six notes. up: 2 is an octave higher. voice: glass, mbox, ep. Returns two channels."""
    d = sum(b for _, b in notes) * beat + 3.0; m = Mix(d); t = 0.0
    for i, (f, b) in enumerate(notes):
        x = {'glass': lambda: glass(f * up, 2.2), 'mbox': lambda: mbox(f * up, 1.9), 'ep': lambda: epiano(f * up, 2.2)}[voice](); m.add(x, t, g, .25 * (-1) ** i); t += b * beat
    return reverb(m.b, 2.4, .75, 5200, .55, 23)[:int(d * SR)] if echo else m.b
