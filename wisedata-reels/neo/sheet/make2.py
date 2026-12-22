"""People: the options side by side and the moods. python make2.py -> scene.js"""
R=lambda f: open('../'+f).read(); st=R('stage.js'); st=st[:st.index('function captions')]
open('scene.js','w').write(R('core.js')+R('cast.js')+R('people.js')+open('detailed.js').read()+open('strokes.js').read()+st+open('sheet2.js').read())
