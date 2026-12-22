"""The character sheets: agents.html / people. python make.py -> scene.js; then node ../../kit/render.mjs style stills."""
R=lambda f: open('../'+f).read(); st=R('stage.js'); st=st[:st.index('function captions')]
open('scene.js','w').write(R('core.js')+R('cast.js')+R('people.js')+st+open('sheet.js').read())
