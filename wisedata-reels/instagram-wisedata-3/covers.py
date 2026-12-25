"""Builds body.js for the covers: the kit's cover tools from the first nine plus designs.js."""
a=[l.replace('sound = () => ({})','sound = () => ({ _sfx: [] })').replace("['wisedata.sg']","['Start wisedata.sg']") for l in open('../instagram-wisedata/body.js').read().split('\n') if l.startswith(('const TEXT','const head','let SOL','const DARK'))]
open('body.js','w').write('\n'.join(['//NAME Covers for the real cases //ACTS',*a,open('designs.js').read()]))
