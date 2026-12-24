import os

# Fastest run-length decoder: no regex (importing re costs more CPU than the
# decode itself on small tests). Two C-speed str.translate passes split the
# line into its letters (digits deleted) and its counts (letters turned to
# spaces, then split); each letter is repeated its count of times and the
# pieces are joined once. Adjacent pairs with the same letter stay separate
# pairs, which decodes identically.
DEL = {48: None, 49: None, 50: None, 51: None, 52: None, 53: None,
       54: None, 55: None, 56: None, 57: None, 10: None}
SP = {c: " " for c in range(97, 123)}

_in = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_name = os.listdir(_in)[0]
with open(os.path.join(_in, _name), "rb") as _f:
    _s = _f.read().decode()
_decoded = "".join(
    [c * n for c, n in zip(_s.translate(DEL),
                           map(int, _s.translate(SP).split()))])
with open(os.path.join(_out, _name[:-3] + ".out"), "wb") as _f:
    _f.write(_decoded.encode())
    _f.write(b"\n")
