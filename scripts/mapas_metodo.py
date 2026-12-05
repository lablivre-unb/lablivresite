#!/usr/bin/env python3
"""Mapas conceituais da página Método (theme/metodo.html).

Redesenha em português e em inglês as figuras 8 a 11 do artigo "Developing Professional
SE Competencies in an Open Source Research Lab" (Gomes, Bittencourt, Alves e Rocha):
os quatro mapas socio-técnicos do modelo do Lab Livre.

Para cada mapa e idioma gera dois arquivos em theme/partials/metodo/:
  mapa-<chave>-<pt|en>.svg.html     o desenho em SVG, incluído direto no HTML (usa as fontes do site)
  mapa-<chave>-<pt|en>-lista.html  as mesmas relações em texto, para quem não vê o desenho

Rodar depois de mudar um rótulo ou uma posição:  python3 scripts/mapas_metodo.py
"""
import html
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'theme' / 'partials' / 'metodo'

FS, FS_SUB, FS_EDGE, FS_ROOT = 20, 14, 14, 30
CW, CW_B, CW_SUB = 0.58, 0.62, 0.56   # largura média de um caractere da Lexend, em em
PADX, PADY, LH = 16, 10, 1.25


def esc(s):
    return html.escape(s, quote=True)


class Node:
    def __init__(self, key, x, y, pt, en, sub_pt=None, sub_en=None, kind='node'):
        self.key, self.x, self.y, self.kind = key, x, y, kind
        self.label = {'pt': pt, 'en': en}
        self.sub = {'pt': sub_pt, 'en': sub_en}

    def lines(self, lang):
        return self.label[lang].split('\n'), (self.sub[lang].split('\n') if self.sub[lang] else [])

    def size(self, lang):
        main, sub = self.lines(lang)
        if self.kind == 'root':
            return len(main[0]) * FS_ROOT * 0.5 + 2 * 22, FS_ROOT + 2 * 12
        cw = CW_B if self.kind == 'key' else CW
        w = max([len(s) * FS * cw for s in main] + [len(s) * FS_SUB * CW_SUB for s in sub])
        h = len(main) * FS * LH + (len(sub) * FS_SUB * LH + 4 if sub else 0)
        return w + 2 * PADX, h + 2 * PADY

    def svg(self, lang):
        w, h = self.size(lang)
        x0, y0 = self.x - w / 2, self.y - h / 2
        main, sub = self.lines(lang)
        out = [f'<g class="cm-n cm-n--{self.kind}">',
               f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{min(h / 2, 22):.1f}"/>']
        if self.kind == 'root':
            out.append(f'<text class="cm-root" x="{self.x:.1f}" y="{self.y + FS_ROOT * 0.36:.1f}" font-size="{FS_ROOT}">{esc(main[0])}</text>')
        else:
            y = y0 + PADY + FS * 0.92
            for s in main:
                out.append(f'<text x="{self.x:.1f}" y="{y:.1f}" font-size="{FS}">{esc(s)}</text>')
                y += FS * LH
            y += 4 - FS * LH + FS_SUB * LH
            for s in sub:
                out.append(f'<text class="cm-sub" x="{self.x:.1f}" y="{y:.1f}" font-size="{FS_SUB}">{esc(s)}</text>')
                y += FS_SUB * LH
        out.append('</g>')
        return ''.join(out)


def edge_point(node, lang, toward, gap):
    """Ponto onde a linha que sai do centro do nó, em direção a `toward`, cruza a borda da caixa."""
    w, h = node.size(lang)
    hw, hh = w / 2 + gap, h / 2 + gap
    dx, dy = toward[0] - node.x, toward[1] - node.y
    if dx == 0 and dy == 0:
        return node.x, node.y
    t = min(hw / abs(dx) if dx else math.inf, hh / abs(dy) if dy else math.inf)
    return node.x + dx * t, node.y + dy * t


def edge_svg(nodes, e, lang, mid):
    a, b = nodes[e['de']], nodes[e['para']]
    bend = e.get('curva', 0)
    mx, my = (a.x + b.x) / 2, (a.y + b.y) / 2
    if bend:
        dx, dy = b.x - a.x, b.y - a.y
        n = math.hypot(dx, dy)
        cx, cy = mx - dy / n * bend, my + dx / n * bend
        s = edge_point(a, lang, (cx, cy), 5)
        t = edge_point(b, lang, (cx, cy), 7)
        d = f'M{s[0]:.1f},{s[1]:.1f} Q{cx:.1f},{cy:.1f} {t[0]:.1f},{t[1]:.1f}'
        lx, ly = 0.25 * s[0] + 0.5 * cx + 0.25 * t[0], 0.25 * s[1] + 0.5 * cy + 0.25 * t[1]
    else:
        s = edge_point(a, lang, (b.x, b.y), 5)
        t = edge_point(b, lang, (a.x, a.y), 7)
        d = f'M{s[0]:.1f},{s[1]:.1f} L{t[0]:.1f},{t[1]:.1f}'
        k = e.get('pos', 0.5)
        lx, ly = s[0] + (t[0] - s[0]) * k, s[1] + (t[1] - s[1]) * k
    dash = ' stroke-dasharray="4 6"' if e.get('tracejada') else ''
    path = f'<path d="{d}" marker-end="url(#{mid})"{dash}/>'
    label, box = '', None
    if e.get(lang):
        ox, oy = e.get('desloc', (0, 0))
        lx, ly = lx + ox, ly + oy
        label = f'<text class="cm-el" x="{lx:.1f}" y="{ly + FS_EDGE * 0.35:.1f}" font-size="{FS_EDGE}">{esc(e[lang])}</text>'
        hw = len(e[lang]) * FS_EDGE * CW_SUB / 2 + 4
        box = (lx - hw, ly - FS_EDGE, lx + hw, ly + FS_EDGE)
    return path, label, box


def build(m, lang):
    nodes = {n.key: n for n in m['nos']}
    mid = f'cm-ah-{m["chave"]}'
    boxes = []
    for n in nodes.values():
        w, h = n.size(lang)
        boxes.append((n.x - w / 2, n.y - h / 2, n.x + w / 2, n.y + h / 2))
    paths, labels = [], []
    for e in m['arestas']:
        p, l, box = edge_svg(nodes, e, lang, mid)
        paths.append(p)
        labels.append(l)
        if box:
            boxes.append(box)
    x0 = min(b[0] for b in boxes) - 12
    y0 = min(b[1] for b in boxes) - 12
    x1 = max(b[2] for b in boxes) + 12
    y1 = max(b[3] for b in boxes) + 12
    title = m['titulo'][lang]
    tid = f'cm-t-{m["chave"]}'
    svg = (f'<svg class="cmap__svg" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" '
           f'width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
           f'<title id="{tid}">{esc(title)}</title>'
           f'<defs><marker id="{mid}" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="12" markerHeight="12" '
           f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M2 2 L10 6 L2 10" class="cm-ah"/></marker></defs>'
           f'<g class="cm-e">{"".join(paths)}</g><g class="cm-els">{"".join(labels)}</g>'
           f'{"".join(n.svg(lang) for n in nodes.values())}</svg>\n')
    flat = lambda n: n.label[lang].replace('\n', ' ')
    leva = 'leva a' if lang == 'pt' else 'leads to'
    items = []
    for e in m['arestas']:
        a, b = nodes[e['de']], nodes[e['para']]
        verbo = e.get(lang) or leva
        items.append(f'<li><strong>{esc(flat(a))}</strong> <span>{esc(verbo)}</span> <strong>{esc(flat(b))}</strong></li>')
    lista = '<ul class="cmap__list">' + ''.join(items) + '</ul>\n'
    return svg, lista


def N(*a, **k):
    return Node(*a, **k)


ROOT = lambda x, y: N('lab', x, y, 'Lab Livre', 'Lab Livre', kind='root')

MAPAS = [
    {  # figura 8
        'chave': 'real',
        'titulo': {'pt': 'Mapa: trabalhar num projeto real', 'en': 'Map: working on a real-world project'},
        'nos': [
            ROOT(600, 780),
            N('pv', 200, 60, 'Validação profissional', 'Professional validation'),
            N('cr', 830, 60, 'Crescimento e ação', 'Growth and action', 'responsabilidade cívica', 'civic responsibility'),
            N('ie', 520, 190, 'Experiência de mercado', 'Industry-like experience',
              'espaço colaborativo · cultura de desenvolvimento\ncolaboração entre times',
              'collaborative workspace · development culture\ncross-team collaboration', kind='key'),
            N('si', 830, 210, 'Impacto social', 'Social impact'),
            N('bt', 170, 330, 'Ponte entre teoria\ne prática de mercado', 'Bridging theory and\nindustry practice'),
            N('ag', 500, 320, 'Métodos ágeis', 'Agile methods'),
            N('dl', 500, 385, 'Prazos e entregas', 'Deadlines and deliverables'),
            N('sc', 520, 470, 'Escalabilidade', 'Scalability'),
            N('sp', 830, 470, 'Participação social', 'Social participation'),
            N('ma', 580, 570, 'Arquitetura madura', 'Mature architecture'),
            N('cq', 580, 640, 'Qualidade de código', 'Code quality'),
            N('pip', 850, 650, 'Projetos de\ninteresse público', 'Public-interest\nprojects'),
            N('tr', 300, 560, 'Rigor técnico', 'Technical rigor', 'cenário real', 'real-world scenario'),
            N('cf', 300, 700, 'Liberdade criativa', 'Creative freedom', 'ambiente experimental', 'experimental environment'),
            N('ino', 70, 620, 'Inovação', 'Innovation'),
            N('own', 80, 800, 'Senso de dono', 'Ownership'),
        ],
        'arestas': [
            {'de': 'lab', 'para': 'tr', 'pt': 'alia', 'en': 'allies'},
            {'de': 'lab', 'para': 'cf', 'pt': 'alia', 'en': 'allies'},
            {'de': 'lab', 'para': 'pip', 'pt': 'voltado a', 'en': 'directed to', 'curva': 40},
            {'de': 'pip', 'para': 'sp'},
            {'de': 'tr', 'para': 'ma', 'curva': -20},
            {'de': 'tr', 'para': 'cq', 'curva': 10},
            {'de': 'ma', 'para': 'sp', 'pt': 'viabiliza', 'en': 'enables'},
            {'de': 'sp', 'para': 'sc', 'pt': 'exige', 'en': 'requires'},
            {'de': 'sp', 'para': 'si', 'pt': 'impulsiona', 'en': 'drives'},
            {'de': 'si', 'para': 'cr', 'pt': 'estimula', 'en': 'encourages'},
            {'de': 'sp', 'para': 'ie', 'pt': 'com propósito', 'en': 'purpose-driven', 'curva': -50},
            {'de': 'cf', 'para': 'ino', 'pt': 'favorece', 'en': 'fosters'},
            {'de': 'cf', 'para': 'own', 'pt': 'dá autonomia', 'en': 'gives agency'},
            {'de': 'tr', 'para': 'bt', 'pt': 'transforma', 'en': 'transforms'},
            {'de': 'cf', 'para': 'bt', 'curva': -70},
            {'de': 'bt', 'para': 'ag', 'pt': 'usando', 'en': 'using'},
            {'de': 'bt', 'para': 'dl'},
            {'de': 'bt', 'para': 'ie', 'pt': 'promove', 'en': 'promotes'},
            {'de': 'bt', 'para': 'pv', 'pt': 'reforça', 'en': 'reinforces'},
            {'de': 'ie', 'para': 'pv', 'pt': 'feedback', 'en': 'feedback'},
        ],
    },
    {  # figura 9
        'chave': 'autonomia',
        'titulo': {'pt': 'Mapa: autonomia e desenvolvimento profissional', 'en': 'Map: student autonomy and professional development'},
        'nos': [
            ROOT(500, 50),
            N('aut', 840, 70, 'Autonomia', 'Autonomy', 'escolher issues · propor mudanças\nexplorar livremente',
              'picking issues · proposing changes\nfree exploration', kind='key'),
            N('lead', 690, 240, 'Liderança', 'Leadership', kind='key'),
            N('pro', 900, 240, 'Proatividade', 'Proactivity', kind='key'),
            N('own', 900, 390, 'Senso de dono', 'Ownership', 'protagonismo', 'agency'),
            N('resp', 760, 560, 'Responsabilidade', 'Responsibility',
              'decisões · negociação com o cliente\nescopo e prazos', 'decision-making · client negotiation\nscope and deadlines'),
            N('lo', 480, 340, 'Oportunidade\nde aprendizado', 'Learning\nopportunity', kind='key'),
            N('ac', 480, 520, 'Catalisador\nacadêmico', 'Academic\ncatalyst'),
            N('rwp', 780, 760, 'Projeto real', 'Real-world project', 'produto em produção', 'deployed product'),
            N('ca', 480, 700, 'Aplicação\nde conceitos', 'Applying\nconcepts'),
            N('shc', 150, 170, 'Cultura de\ncompartilhar', 'Sharing\nculture'),
            N('hk', 180, 360, 'Conhecimento horizontal', 'Horizontal knowledge',
              'professores e estudantes\nensinam juntos', 'teachers and students\nco-teach'),
            N('conf', 110, 520, 'Conferências', 'Conferences', 'internas e externas', 'internal and external'),
            N('ke', 200, 650, 'Troca de conhecimento', 'Knowledge exchange'),
            N('ntp', 260, 770, 'Novos times e pessoas', 'New teams and people'),
            N('net', 260, 870, 'Rede de contatos', 'Networking'),
        ],
        'arestas': [
            {'de': 'lab', 'para': 'aut', 'pt': 'possibilita', 'en': 'enables'},
            {'de': 'aut', 'para': 'lead', 'pt': 'gera', 'en': 'generates'},
            {'de': 'aut', 'para': 'pro', 'pt': 'gera', 'en': 'generates'},
            {'de': 'pro', 'para': 'own', 'pt': 'aumenta', 'en': 'increases'},
            {'de': 'lead', 'para': 'resp', 'pt': 'constrói', 'en': 'builds'},
            {'de': 'lab', 'para': 'lo', 'pt': 'oferece', 'en': 'offers'},
            {'de': 'lo', 'para': 'shc', 'pt': 'vem da', 'en': 'comes from', 'curva': 30},
            {'de': 'lo', 'para': 'ac', 'pt': 'como', 'en': 'as'},
            {'de': 'lo', 'para': 'ntp', 'pt': 'para conhecer', 'en': 'to meet', 'curva': -40, 'pos': 0.5},
            {'de': 'ac', 'para': 'ca'},
            {'de': 'ac', 'para': 'rwp', 'pt': 'aprende em', 'en': 'learn in', 'curva': -40},
            {'de': 'rwp', 'para': 'resp', 'pt': 'exige', 'en': 'requires'},
            {'de': 'shc', 'para': 'conf', 'pt': 'protagonismo', 'en': 'agency', 'curva': 50},
            {'de': 'shc', 'para': 'hk'},
            {'de': 'hk', 'para': 'ke', 'curva': -30},
            {'de': 'conf', 'para': 'ke'},
            {'de': 'ntp', 'para': 'ke'},
            {'de': 'ntp', 'para': 'net'},
        ],
    },
    {  # figura 10
        'chave': 'cultura',
        'titulo': {'pt': 'Mapa: ambiente e cultura', 'en': 'Map: environment and culture'},
        'nos': [
            ROOT(470, 860),
            N('pp', 110, 70, 'Pressão prática', 'Practical pressure', kind='key'),
            N('ks', 590, 50, 'Silos de\nconhecimento', 'Knowledge\nsilos'),
            N('cn', 860, 60, 'Rede\ncolaborativa', 'Collaborative\nnetwork', kind='key'),
            N('iw', 380, 170, 'Ritmo intenso', 'Intense workflow'),
            N('ke', 600, 190, 'Troca de\nconhecimento', 'Knowledge\nexchange', kind='key'),
            N('me', 300, 300, 'Experiência\nde mercado', 'Market\nexperience'),
            N('chr', 560, 330, 'Responsabilidade\nem cadeia', 'Chained\nresponsibility', kind='key'),
            N('div', 760, 270, 'Diversidade', 'Diversity', kind='key'),
            N('ue', 860, 410, 'Ambiente\nuniversitário', 'University\nenvironment'),
            N('ahs', 440, 470, 'Estrutura acadêmica\nhorizontal', 'Horizontal academic\nstructure'),
            N('net', 690, 460, 'Rede de contatos', 'Networking'),
            N('ss', 560, 540, 'Soft skills', 'Soft skills'),
            N('td', 100, 450, 'Prazos\napertados', 'Tight\ndeadlines'),
            N('rta', 870, 580, 'Adoção rápida\nde tecnologia', 'Rapid technology\nadoption', kind='key'),
            N('vr', 100, 640, 'Requisitos\nvoláteis', 'Volatile\nrequirements'),
            N('cwp', 380, 680, 'Proximidade com\nprofessores', 'Closeness to\nprofessors', kind='key'),
            N('ic', 630, 680, 'Conexões\ninterpessoais', 'Interpersonal\nconnections', kind='key'),
            N('onb', 860, 740, 'Onboarding', 'Onboarding'),
            N('cp', 250, 800, 'Projetos\ndesafiadores', 'Challenging\nprojects', kind='key'),
            N('cu', 860, 880, 'Entendimento\nconceitual', 'Conceptual\nunderstanding'),
        ],
        'arestas': [
            {'de': 'lab', 'para': 'cp', 'pt': 'oferece', 'en': 'offers', 'pos': 0.4},
            {'de': 'lab', 'para': 'cwp', 'pt': 'estimula', 'en': 'stimulates'},
            {'de': 'lab', 'para': 'ic', 'pt': 'favorece', 'en': 'fosters'},
            {'de': 'lab', 'para': 'ue', 'pt': 'possibilita', 'en': 'enables', 'curva': 60, 'pos': 0.5},
            {'de': 'lab', 'para': 'onb', 'pt': 'estrutura', 'en': 'structures', 'curva': 30},
            {'de': 'cp', 'para': 'vr', 'pt': 'têm', 'en': 'have'},
            {'de': 'cp', 'para': 'td', 'pt': 'mantêm', 'en': 'hold', 'pos': 0.6},
            {'de': 'cp', 'para': 'me', 'pt': 'simulam', 'en': 'simulate', 'pos': 0.3},
            {'de': 'me', 'para': 'pp', 'pt': 'leva a', 'en': 'leads to'},
            {'de': 'me', 'para': 'iw', 'pt': 'exige', 'en': 'demands', 'curva': -20},
            {'de': 'me', 'para': 'chr', 'pt': 'requer', 'en': 'requires'},
            {'de': 'pp', 'para': 'td', 'pt': 'reforça', 'en': 'reinforces'},
            {'de': 'pp', 'para': 'vr', 'pt': 'lida com', 'en': 'deals with', 'curva': 170},
            {'de': 'chr', 'para': 'ke', 'pt': 'gera', 'en': 'generates'},
            {'de': 'ke', 'para': 'ks', 'pt': 'reduz', 'en': 'minimizes'},
            {'de': 'cn', 'para': 'ke', 'pt': 'alimenta', 'en': 'accretes'},
            {'de': 'ue', 'para': 'cn', 'pt': 'facilita', 'en': 'facilitates'},
            {'de': 'ue', 'para': 'div', 'pt': 'oferece', 'en': 'provides'},
            {'de': 'ue', 'para': 'rta', 'pt': 'favorece', 'en': 'fosters'},
            {'de': 'onb', 'para': 'rta', 'pt': 'favorece', 'en': 'fosters'},
            {'de': 'onb', 'para': 'cu', 'pt': 'oferece', 'en': 'provides'},
            {'de': 'cwp', 'para': 'ahs', 'pt': 'gera', 'en': 'generates'},
            {'de': 'ic', 'para': 'ss', 'pt': 'desenvolve', 'en': 'develops'},
            {'de': 'ic', 'para': 'net', 'pt': 'amplia', 'en': 'expands'},
        ],
    },
    {  # figura 11
        'chave': 'metodologias',
        'titulo': {'pt': 'Mapa: metodologias e dinâmicas de trabalho', 'en': 'Map: work methodologies and dynamics'},
        'nos': [
            ROOT(330, 840),
            N('agile', 90, 560, 'Ágil', 'Agile', kind='key'),
            N('pd', 190, 180, 'Práticas e dinâmicas', 'Practices and dynamics', 'Kanban · planejamento · daily',
              'Kanban · planning · stand-ups', kind='key'),
            N('ci', 440, 50, 'Contato com o cliente', 'Client interaction'),
            N('fr', 820, 50, 'Requisitos funcionais', 'Functional requirements'),
            N('int', 680, 180, 'Integração', 'Integration', 'níveis de experiência e técnicos\ne times diferentes',
              'different experience and technical\nlevels and teams'),
            N('cd', 250, 340, 'Entrega contínua', 'Continuous delivery'),
            N('cfb', 560, 290, 'Feedback constante', 'Constant feedback'),
            N('tools', 560, 390, 'Ferramentas', 'Tools', 'linters · CI/CD', 'linters · CI/CD'),
            N('sq', 870, 390, 'Qualidade de software', 'Software quality'),
            N('hvr', 260, 500, 'Requisitos muito\nvoláteis', 'Highly volatile\nrequirements'),
            N('bp', 720, 510, 'Brasil Participativo', 'Brasil Participativo', kind='key'),
            N('est', 720, 640, 'Estudante', 'Student', kind='key'),
            N('mt', 380, 640, 'Ferramentas modernas', 'Modern tools', kind='key'),
            N('exp', 380, 750, 'Ambiente experimental', 'Experimental environment', kind='key'),
            N('safe', 750, 760, 'Ambiente seguro\npara testar', 'A safe environment\nfor testing'),
        ],
        'arestas': [
            {'de': 'lab', 'para': 'agile', 'pt': 'usa', 'en': 'uses', 'curva': -60},
            {'de': 'agile', 'para': 'pd', 'pt': 'inclui', 'en': 'includes'},
            {'de': 'pd', 'para': 'ci', 'pt': 'aproxima', 'en': 'brings closer', 'curva': 40},
            {'de': 'ci', 'para': 'fr', 'pt': 'elicitação', 'en': 'elicitation'},
            {'de': 'pd', 'para': 'int', 'pt': 'favorece', 'en': 'fosters'},
            {'de': 'pd', 'para': 'cd', 'pt': 'aplica', 'en': 'applies'},
            {'de': 'cd', 'para': 'cfb', 'pt': 'possibilita', 'en': 'enables', 'curva': 20},
            {'de': 'cd', 'para': 'tools', 'pt': 'usa', 'en': 'uses'},
            {'de': 'cd', 'para': 'hvr', 'pt': 'ajuda a entender', 'en': 'helps understand'},
            {'de': 'cfb', 'para': 'sq', 'pt': 'aumenta', 'en': 'increases', 'curva': 20},
            {'de': 'tools', 'para': 'sq'},
            {'de': 'sq', 'para': 'bp', 'pt': 'impacta', 'en': 'impacts', 'curva': -20},
            {'de': 'bp', 'para': 'hvr', 'pt': 'tem', 'en': 'has'},
            {'de': 'est', 'para': 'bp', 'pt': 'atua no', 'en': 'works in'},
            {'de': 'safe', 'para': 'est', 'pt': 'beneficia', 'en': 'benefits'},
            {'de': 'exp', 'para': 'safe', 'pt': 'é', 'en': 'is'},
            {'de': 'exp', 'para': 'mt', 'pt': 'favorece o uso de', 'en': 'fosters use of'},
            {'de': 'lab', 'para': 'exp', 'pt': 'é', 'en': 'is', 'tracejada': True},
        ],
    },
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for m in MAPAS:
        for lang in ('pt', 'en'):
            svg, lista = build(m, lang)
            (OUT / f'mapa-{m["chave"]}-{lang}.svg.html').write_text(svg, encoding='utf-8')
            (OUT / f'mapa-{m["chave"]}-{lang}-lista.html').write_text(lista, encoding='utf-8')
            print('ok', m['chave'], lang)


if __name__ == '__main__':
    main()
