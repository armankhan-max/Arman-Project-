def mk(tp, **kw): kw['type'] = tp; return kw
NS = dict(
 mapv=lambda view, **kw: mk('mapv', view=view, **kw), sat=lambda name, **kw: mk('sat', name=name, **kw),
 quote=lambda text, **kw: mk('quote', text=text, **kw), big=lambda text, **kw: mk('big', text=text, **kw),
 stat=lambda value, suffix='', **kw: mk('stat', value=value, suffix=suffix, **kw), chap=lambda num, title, sub='': mk('chap', num=num, title=title, sub=sub),
 title=lambda t1, t2, bg='natanz': mk('title', t1=t1, t2=t2, bg=bg), timeline=lambda events, **kw: mk('timeline', events=events, **kw),
 bars=lambda title, kicker, rows, **kw: mk('bars', title=title, kicker=kicker, rows=rows, **kw), check=lambda title, items, **kw: mk('check', title=title, items=items, **kw),
 terrain=lambda name, **kw: mk('terrain', name=name, **kw), bomb=lambda kind: mk('bomb', kind=kind), icons=lambda n, **kw: mk('icons', n=n, **kw),
 photo=lambda key, name, role, **kw: mk('photo', key=key, name=name, role=role, **kw), roster=lambda rows, title='': mk('roster', rows=rows, title=title),
 doc=lambda title, sub, lines, **kw: mk('doc', title=title, sub=sub, lines=lines, **kw), docfile=lambda title, sub, lines=(): mk('docfile', title=title, sub=sub, lines=list(lines)),
 night=lambda text, tag=None: mk('night', text=text, tag=tag), split2=lambda a, b, **kw: mk('split2', a=a, b=b, **kw), toon=lambda kind: mk('toon', kind=kind),
 endcard=lambda: mk('endcard'), True_=True)
