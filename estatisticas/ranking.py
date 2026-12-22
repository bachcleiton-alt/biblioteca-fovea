#!/usr/bin/env python3
"""Ranking anônimo da Biblioteca Fóvea.

Conta quantas vezes cada livro foi baixado pelo jsDelivr (a rede que entrega
os arquivos ao app). Não identifica ninguém: são só totais por arquivo.
Roda todo dia pelo GitHub Actions e grava:
  estatisticas/diario.json  -> downloads por dia e por livro (histórico)
  ranking.json              -> o que o app lê (posição de cada livro)
"""
import json, re, sys, urllib.request, datetime, pathlib

REPO = 'bachcleiton-alt/biblioteca-fovea'
API = 'https://data.jsdelivr.com/v1/stats/packages/gh/' + REPO
RAIZ = pathlib.Path(__file__).resolve().parent.parent
DIARIO = RAIZ / 'estatisticas' / 'diario.json'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'biblioteca-fovea-ranking'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def base(nome):
    """/livros/medicina-e-fe-v7.fovea -> medicina-e-fe"""
    m = re.match(r'^/?livros/(.+?)(?:-v\d+)?\.fovea$', nome)
    return m.group(1) if m else None


def main():
    cat = json.loads((RAIZ / 'catalogo.json').read_text('utf-8'))
    livros = cat['livros']
    por_base = {base('/' + l['arquivo']): l['id'] for l in livros}

    diario = json.loads(DIARIO.read_text('utf-8')) if DIARIO.exists() else {}
    periodo = 'quarter' if diario else 'year'   # 1ª vez: busca o ano inteiro

    # o app pede os livros em @main; o jsDelivr pode registrar como "main" ou pelo commit
    versoes = set(['main'])
    try:
        for p in range(1, 6):
            vs = get(f'{API}/versions?period={periodo}&limit=100&page={p}')
            if not vs:
                break
            versoes.update(v.get('version') for v in vs if v.get('version'))
    except Exception as e:
        print('versões: ', e, file=sys.stderr)

    novo = {}
    for v in sorted(versoes):
        try:
            arqs = get(f'{API}@{v}/files?period={periodo}&limit=100')
        except Exception as e:
            print(f'{v}: {e}', file=sys.stderr)
            continue
        for a in arqs:
            b = base(a.get('name', ''))
            lid = por_base.get(b)
            if not lid:
                continue
            for dia, n in (a.get('hits', {}).get('dates') or {}).items():
                if n:
                    d = novo.setdefault(dia, {})
                    d[lid] = d.get(lid, 0) + n

    # os dias que a API devolveu substituem os gravados (números se acertam em 1–2 dias)
    for dia, contas in novo.items():
        diario[dia] = contas
    diario = dict(sorted(diario.items()))
    DIARIO.write_text(json.dumps(diario, ensure_ascii=False, indent=0, sort_keys=True) + '\n', 'utf-8')

    hoje = datetime.date.today()
    def soma(dias=None):
        t = {}
        for dia, contas in diario.items():
            if dias is not None and (hoje - datetime.date.fromisoformat(dia)).days > dias:
                continue
            for lid, n in contas.items():
                t[lid] = t.get(lid, 0) + n
        return t
    sem, mes, tot = soma(7), soma(30), soma()

    tabela = []
    for l in livros:
        i = l['id']
        tabela.append({'id': i, 'titulo': l['titulo'], 'colecao': l.get('colecao', ''),
                       'semana': sem.get(i, 0), 'mes': mes.get(i, 0), 'total': tot.get(i, 0)})
    # ordem: mais baixados nos últimos 30 dias; empate pelo total
    tabela.sort(key=lambda r: (-r['mes'], -r['total'], r['titulo']))
    pos = 0
    for r in tabela:
        if r['mes'] or r['total']:
            pos += 1
            r['posicao'] = pos
        else:
            r['posicao'] = None

    saida = {
        'atualizado': hoje.isoformat(),
        'fonte': 'downloads anônimos pelo jsDelivr (inclui downloads repetidos e atualizações)',
        'criterio': 'downloads nos últimos 30 dias; empate pelo total',
        'livros': tabela,
    }
    (RAIZ / 'ranking.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    painel(saida, diario)
    for r in tabela:
        print(f"{r['posicao'] or '-':>3}  {r['mes']:>6}  {r['total']:>7}  {r['titulo']}")


MESES = 'jan fev mar abr mai jun jul ago set out nov dez'.split()


def barra(n, maior, larg=20):
    if not n or not maior:
        return ''
    return '█' * max(1, round(n / maior * larg))


def painel(saida, diario):
    """Página de acompanhamento: estatisticas/README.md (o GitHub mostra formatada)."""
    t = saida['livros']
    maior = max([r['mes'] for r in t] + [1])
    L = ['# Livros mais procurados da Biblioteca Fóvea', '',
         f"Atualizado em {saida['atualizado']} (todo dia, sozinho). "
         'Números de downloads pelo jsDelivr, sem identificar ninguém. '
         'Incluem downloads repetidos (livro apagado e baixado de novo), edições novas enviadas a quem já tem o livro e testes da editora; '
         'servem para comparar os livros entre si, não para contar leitores. '
         'O jsDelivr leva 1 a 2 dias para registrar.', '',
         '| # | Livro | 7 dias | 30 dias | Total | |', '|--:|---|--:|--:|--:|---|']
    for r in t:
        L.append(f"| {r['posicao'] or ''} | {r['titulo']} <sub>{r['colecao']}</sub> | {r['semana']} | {r['mes']} | {r['total']} | {barra(r['mes'], maior)} |")
    # todos os livros juntos, por mês
    por_mes = {}
    for dia, contas in diario.items():
        por_mes[dia[:7]] = por_mes.get(dia[:7], 0) + sum(contas.values())
    if por_mes:
        mm = max(por_mes.values())
        L += ['', '## Todos os livros, mês a mês', '', '| Mês | Downloads | |', '|---|--:|---|']
        for ym in sorted(por_mes)[-12:]:
            a, m = ym.split('-')
            L.append(f"| {MESES[int(m) - 1]}/{a} | {por_mes[ym]} | {barra(por_mes[ym], mm)} |")
    L += ['', 'Dados: [ranking.json](../ranking.json) (o que o app lê) e [diario.json](diario.json) (downloads por dia e por livro).', '']
    (RAIZ / 'estatisticas' / 'README.md').write_text('\n'.join(L), 'utf-8')


if __name__ == '__main__':
    main()
