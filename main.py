#!/usr/bin/env python3
"""Demonstração em linha de comando do sistema especialista."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from triagem_ofertas import ConfiguracaoTriagem, SistemaTriagemOfertas


EXEMPLOS = [
    (
        "Notebook https://www.amazon.com.br/dp/B0EXAMPLE",
        ConfiguracaoTriagem(),
    ),
    (
        "50% OFF https://www.amazon.com.br/dp/B0EXAMPLE",
        ConfiguracaoTriagem(),
    ),
    (
        "Magalu https://www.magazineluiza.com.br/produto/123",
        ConfiguracaoTriagem(),
    ),
    (
        "70% OFF bit.ly/oferta",
        ConfiguracaoTriagem(),
    ),
]


def main() -> int:
    if len(sys.argv) > 1:
        texto = " ".join(sys.argv[1:])
        sistema = SistemaTriagemOfertas()
        resultado = sistema.avaliar(texto)
        _imprimir(texto, resultado)
        return 0

    for texto, config in EXEMPLOS:
        resultado = SistemaTriagemOfertas(config).avaliar(texto)
        _imprimir(texto, resultado)
        print("-" * 60)
    return 0


def _imprimir(texto: str, resultado) -> None:
    print("Mensagem:")
    print(texto)
    print(f"Ação: {resultado.acao.value}")
    if resultado.motivos:
        print("Motivos:")
        for motivo in resultado.motivos:
            print(f"  - {motivo}")
    if resultado.regras_disparadas:
        print(f"Regras: {', '.join(resultado.regras_disparadas)}")


if __name__ == "__main__":
    raise SystemExit(main())