"""Builds body.js for the covers: the kit's cover tools from the first nine, three objects from the films, nine new covers."""
import re
R=lambda f: open(f).read().split('\n')
a=[l.replace('sound = () => ({})','sound = () => ({ _sfx: [] })').replace("['wisedata.sg']","['Start wisedata.sg']") for l in R('../instagram-wisedata/body.js') if l.startswith(('const TEXT','const head','let SOL','const DARK'))]
def pick(f,*k): return [l for l in R(f'../{f}/body.js') if l.startswith(k)]
o=['//NAME Covers for the industry films //ACTS',*a,*pick('66-perfect-part','const flange'),*pick('68-one-wrong-word','const BX','function ship'),*pick('69-the-second-shift','const place'),open('designs.js').read()]
open('body.js','w').write('\n'.join(o))
