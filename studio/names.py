"""python3 names.py audio_ep48.py: which names a script uses that nobody has defined. The scripts live on star imports, so a missing one only shows when its line runs; this finds all of them in a second."""
import ast, sys, builtins
f = sys.argv[1]; src = open(f, encoding='utf8').read(); tree = ast.parse(src); ns = {}; sys.argv = ['x']
for n in tree.body:
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        try: exec(compile(ast.Module([n], []), f, 'exec'), ns)
        except Exception as e: print('import fails, line', n.lineno, e)
known = set(ns) | set(dir(builtins)) | {'__file__', '__name__'} | {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)} | {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))} | {a.arg for n in ast.walk(tree) if isinstance(n, ast.arguments) for a in n.args + n.kwonlyargs + ([n.vararg] if n.vararg else []) + ([n.kwarg] if n.kwarg else [])}
bad = {}
for n in ast.walk(tree):
    if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id not in known: bad.setdefault(n.id, []).append(n.lineno)
print('\n'.join(f'{k}: line {", ".join(map(str, sorted(set(v))))}' for k, v in bad.items()) or 'all names are known')
