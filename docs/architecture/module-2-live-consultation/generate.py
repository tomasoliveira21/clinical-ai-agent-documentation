"""Generate the consultation diagrams as SVG and the overview as a high-resolution PNG."""

from html import escape
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory


W, H = 1620, 1150
NAVY, TEXT = '#14243A', '#30435A'
PALETTE = {
    'ui': ('#2256A2', '#EAF2FF', '#CBDCF2'),
    'model': ('#6446A3', '#F1ECFC', '#DDD4F0'),
    'data': ('#1A756E', '#E7F5F1', '#CCE3DE'),
    'care': ('#28734F', '#E6F4EA', '#CFE5D5'),
    'output': ('#8C5A21', '#FBF0DD', '#EADBC2'),
    'test': ('#6446A3', '#F1ECFC', '#DDD4F0'),
}
ICONS = {
    'browser': '<rect x="3" y="4.5" width="26" height="23" rx="4"/><path d="M3 11h26m-19 9 3 3 7-7"/><path d="M7 8h.1m3.3 0h.1"/>',
    'tunnel': '<path d="M9 23a6 6 0 0 1-1-12 8 8 0 0 1 15-1 6.5 6.5 0 0 1 0 13H9z"/><path d="M11 17h10m-3-3 3 3-3 3"/>',
    'audio': '<rect x="12" y="4" width="8" height="16" rx="4"/><path d="M8 16v1a8 8 0 0 0 16 0v-1m-8 9v4m-5 0h10m-9-18h4m-4 4h4"/>',
    'speech': '<path d="M8 5h16a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-7l-6 5v-5H8a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4z"/><path d="M9 13h2l2-4 3 8 3-5 2 1h2"/>',
    'chip': '<rect x="7" y="7" width="18" height="18" rx="3"/><rect x="12" y="12" width="8" height="8" rx="1"/><path d="M11 3v4m5-4v4m5-4v4M3 11h4m-4 5h4m-4 5h4m18-10h4m-4 5h4m-4 5h4m-18 4v4m5-4v4m5-4v4"/>',
    'track': '<path d="M5 26V6m0 20h23M9 20l5-6 5 3 7-8"/><circle cx="14" cy="14" r="1.5"/><circle cx="19" cy="17" r="1.5"/><circle cx="26" cy="9" r="1.5"/>',
    'history': '<path d="M5 9h8l3 3h10a2 2 0 0 1 2 2v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V11a2 2 0 0 1 1-2z"/><path d="M8 9V5h15v7m-13 6h12m-12 4h9"/>',
    'graph': '<circle cx="16" cy="6" r="3"/><circle cx="6" cy="24" r="3"/><circle cx="26" cy="24" r="3"/><path d="m14.4 8.6-6.8 12.8m10-12.8 6.8 12.8M9 24h14"/>',
    'search': '<circle cx="14" cy="14" r="9"/><path d="m21 21 7 7M10 14h8m-4-4v8"/>',
    'review': '<rect x="7" y="7" width="18" height="22" rx="3"/><rect x="11" y="3.5" width="10" height="6" rx="2"/><path d="m11 18 3.2 3.2L21 14"/>',
    'storage': '<ellipse cx="16" cy="7" rx="10" ry="4"/><path d="M6 7v17c0 2.2 4.5 4 10 4s10-1.8 10-4V7M6 13c0 2.2 4.5 4 10 4s10-1.8 10-4M6 19c0 2.2 4.5 4 10 4s10-1.8 10-4"/>',
    'document': '<path d="M8 4h12l6 6v15a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z"/><path d="M19 4v7h7m-15 7-3 2 3 2m9-4 3 2-3 2m-5 2 2-8"/>',
    'owl': '<path d="M8 7 4 11v9l12 8 12-8v-9l-4-4-8 3-8-3z"/><circle cx="11" cy="16" r="2.6"/><circle cx="21" cy="16" r="2.6"/><path d="m14 21 2 2 2-2"/>',
}


def label(x, y, value, size=20, color=TEXT, weight=500, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')


def icon(x, y, name, category):
    main, soft, _ = PALETTE[category]
    return (f'<rect x="{x}" y="{y}" width="46" height="46" rx="13" fill="{soft}"/>'
            f'<g transform="translate({x+7} {y+7})" fill="none" stroke="{main}" '
            f'stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def card(x, y, w, h, title, lines, symbol, category, *, dashed=False):
    _, _, border = PALETTE[category]
    dash = ' stroke-dasharray="6 5"' if dashed else ''
    pieces = [
        f'<rect x="{x}" y="{y+4}" width="{w}" height="{h}" rx="17" fill="#EDF1F6"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="17" fill="#FFFFFF" stroke="{border}" stroke-width="1.65"{dash}/>',
        icon(x+16, y+15, symbol, category),
        label(x+16, y+91, title, 23, NAVY, 700),
    ]
    pieces += [label(x+16, y+117 + 24 * i, line, 19, TEXT) for i, line in enumerate(lines)]
    return '<g>' + ''.join(pieces) + '</g>'


ROUTES = {'main': '#536D90', 'history': '#328780', 'record': '#9C7041', 'eval': '#8361B2'}


def route(points, category='main', *, dashed=False, tip=True):
    coords = ' '.join(f'{x},{y}' for x, y in points)
    dash = ' stroke-dasharray="6 6"' if dashed else ''
    marker = f' marker-end="url(#{category}-arrow)"' if tip else ''
    return (f'<polyline points="{coords}" fill="none" stroke="{ROUTES[category]}" '
            f'stroke-width="2.35" stroke-linejoin="round" stroke-linecap="round"{dash}{marker}/>')


def tag(cx, cy, width, value, category='main'):
    return (f'<rect x="{cx-width/2}" y="{cy-15}" width="{width}" height="29" rx="9" fill="#F7FAFD"/>'
            + label(cx, cy+5.5, value, 16, ROUTES[category], 650, 'middle'))


defs = '<defs>' + ''.join(
    f'<marker id="{name}-arrow" viewBox="0 0 10 10" refX="9.2" refY="5" '
    f'markerWidth="8.5" markerHeight="8.5" markerUnits="userSpaceOnUse" orient="auto">'
    f'<path d="M0 0 10 5 0 10z" fill="{color}"/></marker>'
    for name, color in ROUTES.items()) + '</defs>'

ARCHITECTURE_DESCRIPTION = (
    "O navegador acede ao servidor no Mac via Cloudflare Tunnel. O áudio é transcrito pelo Whisper "
    "large-v3-turbo e a informação é extraída pelo Qwen. O médico revê o estado temporal, que pode ser "
    "guardado e exportado."
)
EXAMPLE_DESCRIPTION = (
    "Caso sintético de um utente que diz «Já não tomo omeprazol». As mesmas caixas do diagrama de "
    "arquitetura mostram como a aplicação recupera notas, calcula o estado a 10, apresenta as fontes "
    "ao médico e permite guardar e exportar o registo revisto."
)
EXAMPLE_TEXT = {
    'Navegador': [
        'O médico abre a ficha.',
        'O utente diz «Já não',
        'tomo omeprazol.»',
    ],
    'Cloudflare Tunnel': [
        'O pedido HTTPS chega',
        'à aplicação no Mac.',
    ],
    'Áudio e vozes': [
        'Whisper transcreve:',
        '«Já não tomo omeprazol.»',
        'Sherpa-ONNX e CAM++',
        'ajudam a seguir as vozes',
        'nos blocos de áudio.',
    ],
    'Turnos de fala': [
        'A frase é atribuída ao',
        'utente e fica ligada ao',
        'momento em que falou.',
    ],
    'Extração clínica': [
        'Qwen extrai em JSON:',
        'omeprazol · já não toma.',
        'O facto fica ligado à',
        'frase original.',
    ],
    'Estado temporal': [
        'Dia 10 · O utente diz que',
        'já não toma omeprazol.',
        'O Python cruza a fala',
        'com os eventos elegíveis.',
        'A toma do dia 8 fica',
        'como contexto.',
    ],
    'Histórico do utente': [
        'Nota do dia 8:',
        '«Toma omeprazol.»',
        'Outra nota só fica',
        'disponível no dia 12.',
    ],
    'RDF e SPARQL': [
        'RDF liga utente, fármaco',
        'e nota ao registo.',
        'SPARQL filtra até ao dia 10.',
        'A nota do dia 12 fica fora.',
    ],
    'RAG híbrido': [
        'Palavras: omeprazol/Losec.',
        'Sentido: «Já não tomo»',
        '≈ «Deixou de tomar».',
        'Junta os dois rankings.',
    ],
    'Revisão médica': [
        'O médico revê a fala',
        'e a nota do dia 8.',
        'Corrige se necessário',
        'e aprova o registo.',
    ],
    'Histórico em SQLite': [
        'Guarda o relato revisto',
        'para a próxima consulta.',
    ],
    'FHIR R4 · JSON': [
        'Omeprazol: not-taken,',
        'com as fontes no registo.',
    ],
    'RDF · Turtle': [
        'Omeprazol · dia 10',
        'Estado: not_current.',
        'Ligações às fontes.',
    ],
    'Avaliação OWL RL': [
        'Uma pergunta SPARQL',
        'sobre evidência clínica',
        'encontra toma e alergia.',
    ],
}


def render_svg(description, example_text):
    def box(x, y, w, h, title, lines, symbol, category, *, dashed=False):
        return card(x, y, w, h, title, example_text.get(title, lines), symbol, category, dashed=dashed)

    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif">',
        f'<desc>{escape(description)}</desc>',
        defs,
        f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
        '<rect x="315" y="76" width="1270" height="1041" rx="26" fill="#F7FAFD" stroke="#9EADBF" stroke-width="1.75" stroke-dasharray="7 6"/>',
        # Fluxo principal e entrada escrita.
        route([(162, 412), (162, 478)]),
        route([(282, 563), (301, 563), (301, 112), (805, 112), (805, 142)]),
        route([(301, 274), (354, 274)]),
        '<circle cx="301" cy="274" r="3.75" fill="#536D90"/>',
        route([(627, 272), (665, 272)]),
        route([(937, 272), (975, 272)]),
        route([(1247, 272), (1285, 272)]),
        # Seleção de fontes, contexto para o modelo e dados estruturados para o acompanhamento.
        route([(627, 610), (665, 610)], 'history'),
        route([(937, 610), (975, 610)], 'history'),
        route([(805, 389), (805, 447), (1034, 447), (1034, 520)], 'history'),
        route([(1188, 520), (1188, 389)], 'history'),
        route([(791, 722), (791, 762), (1266, 762), (1266, 326), (1285, 326)], 'history'),
        route([(1415, 389), (1415, 520)]),
        # Aprovação, persistência e exportação.
        route([(1445, 722), (1445, 804), (495, 804), (495, 897)], 'record'),
        route([(801, 804), (801, 897)], 'record'),
        '<circle cx="801" cy="804" r="4" fill="#9C7041"/>',
        route([(1545, 330), (1566, 330), (1566, 853), (1121, 853), (1121, 897)], 'eval'),
        route([(1247, 979), (1285, 979)], 'eval', dashed=True),
        route([(354, 982), (335, 982), (335, 643), (354, 643)], 'history', dashed=True),
        tag(162, 445, 71, 'HTTPS'),
        tag(328, 252, 50, 'Áudio'),
        tag(500, 112, 253, 'Texto livre · Médico / Utente'),
        tag(908, 447, 171, 'Conversa recente', 'history'),
        tag(1123, 482, 122, 'Até 6 notas', 'history'),
        tag(1038, 762, 167, 'Eventos elegíveis', 'history'),
        tag(1415, 455, 131, 'Estado e fontes'),
        tag(1123, 804, 149, 'Após aprovação', 'record'),
        tag(1402, 853, 84, 'A pedido', 'eval'),
        box(42, 194, 240, 218, 'Navegador', [
            'Login na beta', 'Seleção do utente', 'Microfone ou texto livre',
        ], 'browser', 'ui'),
        box(42, 478, 240, 180, 'Cloudflare Tunnel', [
            'Encaminha o acesso', 'para a aplicação no Mac.',
        ], 'tunnel', 'ui'),
        box(354, 142, 273, 247, 'Áudio e vozes', [
            'Captação em blocos de 12 s', 'FFmpeg · áudio a 16 kHz', 'Whisper large-v3-turbo', 'transcreve em português.', 'Sherpa-ONNX e CAM++', 'separam e associam vozes.',
        ], 'audio', 'model'),
        box(665, 142, 272, 247, 'Turnos de fala', [
            'Texto e tempos por turno.', 'Qwen infere o papel na', 'conversa por áudio.', 'Papéis ambíguos ficam', 'por confirmar.',
        ], 'speech', 'model'),
        box(975, 142, 272, 247, 'Extração clínica', [
            'Qwen 2.5 7B Instruct', 'MLX · quantização de 4 bits', 'Filtra e valida citações.',
            'JSON com datas, fontes', 'e revisões.', 'SNOMED CT · 5 conceitos',
        ], 'chip', 'model'),
        box(1285, 142, 260, 247, 'Estado temporal', [
            'Python cruza as falas', 'com eventos do histórico.', 'Normaliza nomes e segue', 'medicação e alergias.', 'Mostra dúvidas e conflitos.',
        ], 'track', 'care'),
        box(354, 520, 273, 202, 'Histórico do utente', [
            'Synthea e notas em PT.', 'Consultas aprovadas em', 'visitas anteriores.',
        ], 'history', 'data'),
        box(665, 520, 272, 202, 'RDF e SPARQL', [
            'Filtra registos por utente,', 'data clínica e data de', 'disponibilidade da fonte.',
        ], 'graph', 'data'),
        box(975, 520, 272, 202, 'RAG híbrido', [
            'Pesquisa por palavras', 'e nomes equivalentes.', 'Embeddings do Qwen.', 'Combina os rankings.',
        ], 'search', 'data'),
        box(1285, 520, 260, 202, 'Revisão médica', [
            'Revê falas e notas.', 'Corrige texto e papéis.', 'Revê e corrige factos.', 'Aprova o registo revisto.',
        ], 'review', 'care'),
        box(354, 897, 273, 180, 'Histórico em SQLite', [
            'Guarda notas e eventos', 'para consultas seguintes.',
        ], 'storage', 'output'),
        box(665, 897, 272, 180, 'FHIR R4 · JSON', [
            'Documento com o registo', 'aprovado e as fontes.',
        ], 'document', 'output'),
        box(975, 897, 272, 180, 'RDF · Turtle', [
            'Exporta o estado, datas', 'e fontes para SPARQL.',
        ], 'graph', 'output'),
        box(1285, 897, 260, 180, 'Avaliação OWL RL', [
            'Com e sem inferência.', 'Classes ATC e fontes', 'dos conflitos.',
        ], 'owl', 'test', dashed=True),
        '</svg>',
    ]


def main():
    rasterizer = which('rsvg-convert')
    if rasterizer is None:
        raise SystemExit('Instale librsvg para regenerar o PNG.')

    output = Path(__file__).resolve().parent
    with TemporaryDirectory(dir=output) as directory:
        svg_path = Path(directory) / 'implemented-architecture.svg'
        png_path = svg_path.with_suffix('.png')
        example_path = Path(directory) / 'exemplo-omeprazol.svg'
        svg_path.write_text('\n'.join(render_svg(ARCHITECTURE_DESCRIPTION, {})) + '\n', encoding='utf-8')
        example_path.write_text('\n'.join(render_svg(EXAMPLE_DESCRIPTION, EXAMPLE_TEXT)) + '\n', encoding='utf-8')
        subprocess.run(
            [rasterizer, '-z', '2', str(svg_path), '-o', str(png_path)],
            check=True,
        )
        svg_path.replace(output / svg_path.name)
        png_path.replace(output / png_path.name)
        example_path.replace(output / example_path.name)


if __name__ == '__main__':
    main()
