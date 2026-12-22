def pure(s):
    """The character is always black and always the same shape: no tints, no blob, no outline, almost no squash; the eyes turn like on a ball."""
    def n(a,b):
        nonlocal s
        assert a in s,a[:60]; s=s.replace(a,b)
    n("const TINT = {","const TINT = {}, TINT_OFF = {")
    n("if (st === 'disabled') {","if (false) {"); n("else if (st === 'thinking') {","else if (false) {")
    n("if (st !== 'thinking' && st !== 'disabled') { squir(1); x.clip(); }","squir(1); x.clip();")
    n("thinking: t => bar(.04 * Math.sin(t * 2), 0, .84, .13, CYAN)","thinking: t => [-1, 0, 1].forEach(i => { x.beginPath(); x.arc(i * .34, -.1 * Math.max(0, Math.sin(t * 5 - i * .9)), .12, 0, 7); x.fillStyle = INK; x.fill(); })")
    n("disabled: () => bar(0, 0, 1.08, .11, GREY)","disabled: () => bar(0, 0, .9, .11, INK)")
    n("sq = (o.sq || 0) + .11 * hit + (ex ? .06 * (jp - .3) : 0)","sq = 0")
    n("fl - .3 * jp","fl - .16 * jp"); n("Math.sin(t * 4.6 + sd)) : 0, fl","Math.sin(t * 3.4 + sd)) : 0, fl")
    n("listening: (t, o) => eyes({ lx: o.lx, ly: o.ly, sy: o.bl })","listening: (t, o) => { const k = cl(o.lx, -1.2, 1.2); x.translate(.2 * k, .1 * cl(o.ly, -1.5, 1.2)); eyes({ lx: o.lx, ly: o.ly, sy: o.bl, kl: 1 - .2 * Math.max(0, -k), kr: 1 - .2 * Math.max(0, k), d: .247 - .02 * Math.abs(k) }); }")
    n("rgba(10,20,30,${.24 - .12 * h})","rgba(20,20,16,${.12 - .06 * h})")
    return s
