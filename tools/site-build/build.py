"""Gera as páginas do site a partir dos módulos p_*.py.
Uso (na raiz do repositório):  python3 tools/site-build/build.py
"""
import importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import comp
for m in sys.argv[1:] or ['p_site', 'p_comunidade', 'p_admin']:
    mod = importlib.import_module(m)
    for path, html in mod.pages():
        comp._sid[0] = 0
        with open(os.path.join(OUT, path), 'w', encoding='utf-8') as f:
            f.write(html)
        print('gerado', path, len(html))
