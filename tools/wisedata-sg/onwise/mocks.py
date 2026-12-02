"""Static, drawn OnWise app screens in the wisedata.sg style (no motion).
Each screen mirrors a screen of the OnWise app prototype: same function, same kind of content.
apply_onwise.py fills every <figure class="mk" data-mock="NAME" ...></figure> in main.html with MOCKS[NAME]."""

def ic(name):
    P = {
        'search': '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
        'inbox': '<path d="M4 13l2.5-7h11L20 13v6H4z"/><path d="M4 13h4.5l1 2h5l1-2H20"/>',
        'cal': '<rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M9 3.5v4M15 3.5v4"/>',
        'org': '<path d="M4 20h16M6 20V10M10 20V10M14 20V10M18 20V10M3.5 10L12 4l8.5 6z"/>',
        'back': '<path d="M14.5 5.5L8 12l6.5 6.5"/>',
        'video': '<rect x="3.5" y="7" width="11.5" height="10" rx="2.5"/><path d="M15 11l5.5-3v8L15 13"/>',
        'phone': '<path d="M6 4h3l1.6 4-2 1.2a10 10 0 0 0 4.2 4.2l1.2-2 4 1.6v3a2 2 0 0 1-2 2A14 14 0 0 1 4 6a2 2 0 0 1 2-2"/>',
        'more': '<circle cx="12" cy="5.5" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="12" cy="18.5" r="1.2"/>',
        'mic': '<rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5"/>',
        'up': '<path d="M12 19V6M6.5 11.5L12 6l5.5 5.5"/>',
        'plus': '<path d="M12 5v14M5 12h14"/>',
        'sliders': '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
        'chat': '<path d="M4.5 5.5h15v10h-10l-5 4z"/>',
        'call': '<path d="M6 4h3l1.6 4-2 1.2a10 10 0 0 0 4.2 4.2l1.2-2 4 1.6v3a2 2 0 0 1-2 2A14 14 0 0 1 4 6a2 2 0 0 1 2-2"/>',
        'ask': '<path d="M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9L12 17.5l-1.9-5.1L5 10.5l5.1-1.9z"/><path d="M18.5 16l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/>',
        'radar': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.2"/><path d="M12 12l5.5-4.5"/>',
        'check': '<path d="M5.5 12.5l4 4 9-9"/>',
        'lock': '<rect x="5.5" y="11" width="13" height="9" rx="2"/><path d="M8.5 11V8a3.5 3.5 0 0 1 7 0v3"/>',
        'shield': '<path d="M12 3.5l7 3v5.5c0 4-3 7.3-7 8.5-4-1.2-7-4.5-7-8.5V6.5z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/>',
        'file': '<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4"/>',
        'dollar': '<circle cx="12" cy="12" r="8.5"/><path d="M14.8 9.2c-.5-1-1.6-1.6-2.8-1.6-1.6 0-2.8.9-2.8 2.2 0 3 5.6 1.6 5.6 4.5 0 1.3-1.2 2.2-2.8 2.2-1.3 0-2.4-.6-2.9-1.7M12 6v1.6M12 16.4V18"/>',
        'cycle': '<path d="M19 9a7.5 7.5 0 0 0-13.4-1.6M5 15a7.5 7.5 0 0 0 13.4 1.6"/><path d="M5.2 4.5v3.4h3.4M18.8 19.5v-3.4h-3.4"/>',
        'trend': '<path d="M4 17l5.5-5.5 3.5 3.5L20 8"/><path d="M15 8h5v5"/>',
        'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>',
        'people': '<circle cx="9" cy="9" r="3.2"/><path d="M3.5 19c.6-3 2.8-4.8 5.5-4.8s4.9 1.8 5.5 4.8"/><circle cx="16.5" cy="9.5" r="2.6"/><path d="M15.8 14.3c2.2.2 3.9 1.8 4.4 4.7"/>',
        'scale': '<path d="M12 4v16M7 20h10M5 8h14"/><path d="M5 8l-2.5 6h5zM19 8l-2.5 6h5z"/>',
        'face': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="M9 9.5v1M15 9.5v1M12 10v3h-1M9.5 15.5c1.4 1 3.6 1 5 0"/>',
        'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 2.5 14.4 0 17M12 3.5c-2.5 2.6-2.5 14.4 0 17"/>',
        'apple': '<path d="M15.5 3.5c0 1.6-1.2 3-2.8 3 0-1.6 1.3-3 2.8-3zM18.5 15.6c-.6 1.6-1.9 4.4-3.6 4.4-1.4 0-1.8-.8-3.1-.8s-1.8.8-3.1.8c-1.8 0-3.9-3.7-3.9-7 0-3 1.9-4.6 3.7-4.6 1.3 0 2.2.8 3.3.8 1 0 1.9-.8 3.3-.8 1.1 0 2.4.6 3.2 1.7-2.8 1.5-2.4 5.6.2 6.5z"/>',
        'g': '<path d="M19.5 12.2c0-.6-.1-1.1-.2-1.6H12v3.1h4.2a3.6 3.6 0 0 1-1.6 2.3v1.9h2.6c1.5-1.4 2.3-3.4 2.3-5.7z"/><path d="M12 20c2.2 0 4-.7 5.2-1.9l-2.6-1.9c-.7.5-1.6.8-2.6.8-2 0-3.7-1.4-4.3-3.2H5.1v2c1.3 2.6 4 4.2 6.9 4.2z"/><path d="M7.7 13.8a4.6 4.6 0 0 1 0-3V8.8H5.1a8 8 0 0 0 0 7.1z"/><path d="M12 7.3c1.1 0 2.1.4 2.9 1.1l2.2-2.2A7.6 7.6 0 0 0 12 4a8 8 0 0 0-6.9 4.8l2.6 2c.6-1.8 2.3-3.5 4.3-3.5z"/>',
    }
    return '<svg viewBox="0 0 24 24">%s</svg>' % P[name]


def ib(name, n=None, cls=''):
    badge = '<i class="mk-n">%s</i>' % n if n else ''
    return '<span class="mk-ib %s">%s%s</span>' % (cls, ic(name), badge)


def row(av, title, sub, time='', count=None, agent=False, avcls=''):
    a = '<span class="mk-av %s%s">%s</span>' % (avcls, ' ag' if agent else '', av)
    c = '<i class="mk-c">%s</i>' % count if count else ''
    return ('<div class="mk-row">%s<div class="mk-rt"><b>%s</b><span>%s</span></div>'
            '<div class="mk-tm"><i>%s</i>%s</div></div>') % (a, title, sub, time, c)


def tabbar(active):
    items = [('call', '3'), ('chat', '21'), ('ask', None), ('radar', '4')]
    keys = ['call', 'chat', 'ask', 'radar']
    return '<div class="mk-tab">%s</div>' % ''.join(ib(k, n, 'on' if k == active else '') for k, n in items)


def composer(text, left=True):
    l = ib('plus', cls='mk-s') + ib('sliders', cls='mk-s') if left else ib('plus', cls='mk-s')
    return '<div class="mk-cmp">%s<span>%s</span>%s<span class="mk-send">%s</span></div>' % (l, text, ic('mic'), ic('up'))


T = lambda s: '<span>%s</span>' % s

HOME = ('<div class="mk-hd"><h4>Chiefs <small>⌄</small></h4>%s%s%s%s</div>' % (ib('search'), ib('inbox', '24'), ib('cal', '3'), ib('org'))
        + '<div class="mk-rings">' + ''.join('<span class="mk-ring %s"><span>%s</span></span>' % (c, t) for t, c in
                                               [('CEO', 'on'), ('CFO', 'b'), ('COO', 'on'), ('CRO', 'b'), ('CMO', '')]) + '</div>'
        + '<div class="mk-seg"><span class="on">Wise Office</span><span>Team</span><span>People</span><span>Companies</span></div>'
        + '<div class="mk-list">'
        + row(T('CEO'), 'Chief Executive Officer', 'Access request', '10:20', '2', True)
        + row(ic('dollar'), 'Finance', 'Started: matches payments to invoices', '08:10', None, True, 'ico')
        + row(ic('cycle'), 'Operations', 'Started: plans meetings and agendas', '08:10', None, True, 'ico')
        + row(ic('trend'), 'Revenue', 'Started: drafts pitches and renewals', '08:10', None, True, 'ico')
        + row(ic('target'), 'Marketing', 'Started: drafts posts for your page', '08:10', None, True, 'ico')
        + '</div>' + composer('What do you need?') + tabbar('chat'))

CEO = ('<div class="mk-hd">%s<span class="mk-av ag mk-s"><span>CEO</span></span><div class="mk-ht"><b>Chief Executive Officer</b><span>1 person, 1 agent</span></div>%s%s</div>' % (ib('back', cls='bare'), ib('video', cls='bare'), ib('phone', cls='bare'))
       + '<div class="mk-msg">I run your agent company and its departments. Tell me the goal. I route it, check the work and report back here.<i>09:00</i></div>'
       + '<div class="mk-card"><div class="mk-cr"><span class="mk-k">Access request</span><span class="mk-pill">Waiting for you</span></div><b>Anna</b><p>Asks for Revenue · Finance lead</p><div class="mk-bt"><span class="p">Accept</span><span>Decline</span></div></div>'
       + '<div class="mk-card"><div class="mk-cr"><span class="mk-k">Access request</span><span class="mk-pill">Waiting for you</span></div><b>Siti</b><p>Asks for Operations · Accounts payable</p><div class="mk-bt"><span class="p">Accept</span><span>Decline</span></div></div>'
       + composer('Message the room or an agent', left=False))

DECISIONS = ('<div class="mk-hd"><div class="mk-seg mk-s"><span class="on">Decisions</span><span>Promises</span><span>History</span></div>%s</div>' % ib('inbox', '24', 'on')
             + '<div class="mk-big"><b>24 decisions</b><span>Approve, or open to look first.</span></div>'
             + '<div class="mk-card"><span class="mk-src">Digest · CEO · Weekly digest</span><b>Your week in one page</b><p>56 tasks, 68% without a person stepping in.</p><div class="mk-bt"><span class="w">Open</span><span>Details</span></div></div>'
             + '<div class="mk-card"><span class="mk-src">Chats · Agent 1 · Q4 close</span><b>Approve the Q4 forecast</b><p>Margin 31%, two points above Q3. The board pack waits on this.</p><div class="mk-bt"><span class="w">Approve</span><span>Details</span></div></div>'
             + '<div class="mk-card"><span class="mk-src">Finance · Agent 1 · Invoices</span><b>Pay Kinto Cloud %s</b><p>GPU credits, November invoice. Due Friday.</p><div class="mk-bt"><span class="w">Review</span><span>Details</span></div></div>' % ('<em class="mk-face">%s Face ID</em>' % ic('face'))
             + tabbar('chat'))

CLIENT = ('<div class="mk-hd">%s<span class="mk-av mk-s alt"><span>CX</span></span><div class="mk-ht"><b>Client X renewal</b><span>4 people, 2 agents</span></div>%s%s</div>' % (ib('back', cls='bare'), ib('video', cls='bare'), ib('phone', cls='bare'))
          + '<div class="mk-prw"><span>Drafting renewal v3</span><b>34%</b></div><div class="mk-pr"><i></i></div>'
          + '<div class="mk-card mk-r">%s<div><span class="mk-k">Deal</span><b>Renewal, S$157k a year</b><p>Pricing, due Mon · 3 days</p></div></div>' % ('<span class="mk-av ico mk-s">%s</span>' % ic('trend'))
          + '<div class="mk-who">Rina · Partner</div><div class="mk-msg">Our legal team can review the draft on Tuesday. Please send the final numbers by Monday.<u>%s Show original · Bahasa Indonesia</u></div>' % ic('globe')
          + '<div class="mk-who">Partner office <span class="mk-ver">%s Verified, Client X Pte. Ltd.</span></div>' % ic('check')
          + '<div class="mk-card hl"><span class="mk-k">%s Data request</span><p>Partner office asks for <b>Q3 margin</b>. You decide what leaves.</p><div class="mk-bt"><span class="p">Review what leaves</span></div></div>' % ic('lock')
          + '<div class="mk-chips"><span>Summarise the renewal</span><span>Draft a reply to Rina</span><span>Review the request</span></div>'
          + composer('Message the room or an agent', left=False))

def radar():
    dots = [(64, 34, 'KL', 1), (46, 23, 'DL', 0), (30, 34, 'MC', 0), (22, 50, 'TP', 0), (34, 58, 'HL', 0), (31, 67, 'MK', 0),
            (73, 57, 'KC', 0), (80, 70, 'CP', 0), (56, 84, 'LL', 0)]
    d = ''.join('<span class="mk-dot%s" style="left:%d%%;top:%d%%">%s</span>' % (' hi' if h else '', x, y, t) for x, y, t, h in dots)
    return ('<div class="mk-radar"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><circle cx="50" cy="50" r="48"/><circle cx="50" cy="50" r="33"/>'
            '<circle cx="50" cy="50" r="18"/><path d="M50 2V98M2 50H98"/><path class="sw" d="M50 50L50 2A48 48 0 0 1 91.6 26z"/></svg>'
            '%s<span class="mk-you">You</span></div>') % d

MARKET = ('<div class="mk-top3">%s%s%s</div>' % (ib('people', cls='bare'), ib('scale', cls='bare'), ib('mic', cls='bare'))
          + '<div class="mk-seg"><span class="on">Market</span><span>Replies <em>6</em></span><span>Offers</span></div>'
          + '<div class="mk-card mk-rcard"><div class="mk-cr">%s%s<span class="mk-tg"><span class="on">Active</span><span>Paused</span></span></div>%s'
            '<div class="mk-found"><b>46</b><span>potential partners found</span></div></div>' % (ib('sliders', cls='mk-s'), ib('search', cls='mk-s'), radar())
          + composer('Ask Scout to find someone') + tabbar('radar'))

COMPANY = ('<div class="mk-hd">%s<h4 class="mk-s">Your company</h4>%s%s</div>' % (ib('back', cls='bare'), ib('trend', cls='bare'), ib('plus', cls='bare'))
           + '<div class="mk-card mk-co"><b class="mk-cn">Wise Data</b><span class="mk-cs">Alex Rivera, Co-founder</span><div class="mk-cr c"><span class="mk-pill">New</span><span class="mk-pill b">48 · Reputation, Contributor</span></div>'
             '<div class="mk-stats"><div><b>S$64k</b><span>Deal value</span></div><div><b>990 h</b><span>Hours saved</span></div><div><b>100%</b><span>On time</span></div></div>'
             '<div class="mk-wins"><b>Wins</b><span>7 collected</span></div></div>'
           + '<div class="mk-card mk-r"><span class="mk-av mk-s"><span>CEO</span></span><div><b>Highlights for you</b><p>3 new highlights from CEO</p></div><i class="mk-c">3</i></div>'
           + '<div class="mk-sh"><b>Departments</b><span>4 of 8 on</span></div>'
           + '<div class="mk-g2"><div class="mk-dp"><span>Solo</span><i>2 departments</i></div><div class="mk-dp on"><span>Team</span><i>4 departments</i></div><div class="mk-dp"><span>Business</span><i>6 departments</i></div><div class="mk-dp"><span>Enterprise</span><i>8 departments</i></div></div>'
           + '<div class="mk-g2"><div class="mk-dc">%s<b>Finance</b><i class="mk-sw on"></i></div><div class="mk-dc">%s<b>Operations</b><i class="mk-sw on"></i></div></div>' % ('<span class="mk-av ico mk-s">%s</span>' % ic('dollar'), '<span class="mk-av ico mk-s">%s</span>' % ic('cycle')))

def dcard(code, name, sub, on):
    return '<div class="mk-dc%s"><div class="mk-cr"><span class="mk-av mk-s"><span>%s</span></span>%s</div><b>%s</b><i>%s</i></div>' % (
        ' on' if on else '', code, '<span class="mk-tick">%s</span>' % ic('check') if on else '<span class="mk-tick off"></span>', name, sub)

DEPTS = ('<div class="mk-steps"><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i><span>Skip</span></div>'
         + '<div class="mk-big"><b>Build your core workforce.</b><span>Pick departments to start with. Each has a C-level lead and its own agents.</span></div>'
         + '<div class="mk-g2"><div class="mk-dp"><span>Solo</span><i>2 departments</i></div><div class="mk-dp on"><span>Team</span><i>4 departments</i></div><div class="mk-dp"><span>Business</span><i>6 departments</i></div><div class="mk-dp"><span>Enterprise</span><i>8 departments</i></div></div>'
         + '<div class="mk-g2">' + dcard('CFO', 'Finance', 'Invoices, payments, close', True) + dcard('COO', 'Operations', 'Meetings, travel, events', True)
         + dcard('CRO', 'Revenue', 'Clients, renewals, deals', True) + dcard('CMO', 'Marketing', 'Profile, content, reach', True)
         + dcard('CHRO', 'People', 'Hiring and onboarding', False) + dcard('CLO', 'Legal', 'Contracts and risk', False) + '</div>'
         + '<div class="mk-cta">Start with 4 departments</div>')

WELCOME = ('<div class="mk-wl"><span class="mk-logo"></span><b>You talk.<br>Your agents talk.<br><em>Work moves.</em></b>'
           '<span>One messenger for your team, your AI workforce and the companies you work with.</span></div>'
           + '<div class="mk-cta w">%s Continue with Apple</div><div class="mk-cta o">%s Continue with Google</div><div class="mk-alt">Use work email instead</div>' % (ic('apple'), ic('g')))

MOCKS = {'home': HOME, 'ceo': CEO, 'decisions': DECISIONS, 'client': CLIENT, 'market': MARKET,
         'company': COMPANY, 'depts': DEPTS, 'welcome': WELCOME}


def fill(html_text):
    import re
    def sub(m):
        name = m.group(2)
        return '%s<div class="mk-scr" aria-hidden="true"><span class="mk-isl"></span>%s</div></figure>' % (m.group(1), MOCKS[name])
    return re.sub(r'(<figure class="mk[^"]*" data-mock="(\w+)"[^>]*>).*?</figure>', sub, html_text, flags=re.S)
