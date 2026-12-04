"""Verifica los casos de cada ejercicio: la solución, con la entrada de `tests/NN_*.in`, tiene que dar
`tests/NN_*.out`. Los mensajes de `input()` no cuentan (la semántica de deckard-python §3), y la
comparación es por líneas, sin los espacios del final. Lo reemplaza `deckard-python casos`."""

import subprocess
import sys
from pathlib import Path

CORRER = ("import builtins, sys\n"
          "builtins.input = lambda _='': sys.stdin.readline().rstrip('\\n')\n"
          "exec(compile(open(sys.argv[1], encoding='utf-8').read(), sys.argv[1], 'exec'))\n")


def lineas(texto: str) -> list:
    return [l.rstrip() for l in texto.rstrip("\n").split("\n")]


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent / "banco"
    fallas = 0
    casos = 0
    for solucion in sorted(raiz.rglob("solucion.py")):
        for entrada in sorted((solucion.parent / "tests").glob("*.in")):
            casos += 1
            esperada = entrada.with_suffix(".out").read_text(encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", "-c", CORRER, str(solucion)],
                               input=entrada.read_text(encoding="utf-8"), capture_output=True, text=True, timeout=10)
            if r.returncode != 0 or lineas(r.stdout) != lineas(esperada):
                fallas += 1
                print(f"✗ {entrada.relative_to(raiz)}\n{r.stderr or r.stdout}")
    print(f"{casos - fallas}/{casos} casos bien")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
