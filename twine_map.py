"""Read a Twine HTML export, report its structure and language, and draw its map.
Usage: python3 twine_map.py terms_and_conditions.html
"""
import re, sys, html, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

src = sys.argv[1]
s = open(src, encoding='utf8').read()
story = re.search(r'<tw-storydata name="(.*?)"', s).group(1)
P = {}
for m in re.finditer(r'<tw-passagedata([^>]*)>(.*?)</tw-passagedata>', s, re.S):
    a = m.group(1)
    P[html.unescape(re.search(r'name="(.*?)"', a).group(1))] = (
        re.search(r'tags="(.*?)"', a).group(1).split(), html.unescape(m.group(2)))
pid = re.search(r'startnode="(\d+)"', s).group(1)
start = html.unescape(re.search(r'<tw-passagedata pid="%s" name="(.*?)"' % pid, s).group(1))

# --- structure ---
E = {n: re.findall(r'\[\[(?:.*?->|.*?\|)?(.*?)\]\]', t[1]) for n, t in P.items()}
links = sum(len(v) for v in E.values())
endings = [n for n, v in E.items() if not v]
def paths(n, p=()):
    p = p + (n,)
    if not E[n]:
        yield p; return
    for m in E[n]:
        if m not in p: yield from paths(m, p)
routes = list(paths(start))
by_end = collections.Counter(r[-1] for r in routes)
print(f'Story: {story}\nPassages: {len(P)}  Links: {links}  Endings: {endings}')
print(f'Routes from {start}: {len(routes)}', dict(by_end))
broken = [m for v in E.values() for m in v if m not in P]
print('Broken links:', broken or 'none')

# --- language (links removed) ---
prose = ' '.join(re.sub(r'\[\[.*?\]\]', '', t[1]) for t in P.values()).lower()
for w in ['you may', 'you can', 'you must', 'choose|chosen|choice', 'decide', 'control', 'freely|entirely up to you']:
    print(f'  {w:28s}', len(re.findall(w, prose)))

# --- map: layers by shortest distance from start ---
depth = {n: 0 for n in P}
for _ in range(len(P)):                      # longest-path layering (the story has no loops)
    for u, vs in E.items():
        for v in vs:
            if depth[v] < depth[u] + 1: depth[v] = depth[u] + 1
cols = collections.defaultdict(list)
for n in P: cols[depth[n]].append(n)
pos = {}
for d, ns in cols.items():
    ns.sort(key=lambda x: (x in endings, x))
    for i, n in enumerate(ns): pos[n] = (d * 2.4, (len(ns) - 1) / 2 * 1.5 - i * 1.5)
fig, ax = plt.subplots(figsize=(7.6, 5.0))
for u, vs in E.items():
    for v in vs:
        rad = -0.8 if (u, v) == (start, 'Accepted') else (0.75 if (u, v) == ('Terms', 'Accepted') else 0)
        ax.annotate('', xy=pos[v], xytext=pos[u], arrowprops=dict(arrowstyle='-|>', color='#c0392b' if v == 'Exit' else '#1f3b5c', shrinkA=24, shrinkB=24, lw=1.3, connectionstyle=f'arc3,rad={rad}'))
for n, (x, y) in pos.items():
    col = '#f6d5d0' if n == 'Exit' else ('#cfe8d5' if n == 'Accepted' else '#dbe7f3')
    ax.scatter([x], [y], s=2600, c=col, edgecolors='#1f3b5c', zorder=3)
    ax.text(x, y, n, ha='center', va='center', fontsize=7, zorder=4)
ax.set_title(story, fontsize=10, fontweight='bold'); ax.axis('off'); ax.margins(0.12); ax.set_ylim(-4.2, 5.2)
plt.tight_layout(); plt.savefig('terms_map.png', dpi=200)
