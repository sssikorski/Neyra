s=open('../09-onwise-ui/scene.js').read()
def cut(a,b): i=s.index(a); return s[i:s.index(b,i)]
kit=cut("await Promise.all","const TAPS = []")
kit=kit[:kit.index("window.layoutIssues")]+kit[kit.index("window.layoutIssues"):]
btn=cut("const TAPS = []","// ---------- shared app chrome")
back=cut("function backdrop","const HD = ()")
caps=cut("const cf = s =>","function endType"); post=cut("let grain = null","function draw(t)")
i=caps.index('function build()'); caps=caps[:i]+caps[caps.index('function captions(t)'):]
caps=caps.replace("['intro', 'decisions', 'client', 'share', 'times', 'deal', 'ask', 'secure', 'brand']","['hook', 'page', 'ask', 'read', 'choose', 'private', 'result', 'brand']")
open('scene.js','w').write("""// Reel 10 — The Contract That Renewed Itself (Wise Office). Interface redrawn as vectors in the house style.
// Deterministic: draw(t) is a pure function of t. The drawing kit is shared with 09-onwise-ui.
"""+kit+btn+"//@@BODY@@\n"+back+"const KEY = /^(renewed|cancel|year|fourteen|folder|question|ninety|days|every|contract|list|supplier|date|notice|clause|leave|reminds|no|encrypted|private|inside|decision|diagnosis|free|wisedatasg)$/i;\n"+caps+post+"//@@END@@\n")
b=open('body.js').read(); x=open('scene.js').read(); m,e=b.split("//==END==")
open('scene.js','w').write(x.replace("//@@BODY@@",m).replace("//@@END@@",e))
