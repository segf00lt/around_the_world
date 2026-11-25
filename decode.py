#!/usr/bin/env python3

import argparse
import re
import sys




PADRAO_DIRETO = re.compile(
    rf"<d({NUMERO})({NUMERO})"
)

PADRAO_CONEXAO = re.compile(
    rf"<r({NUMERO})({NUMERO})({NUMERO})({NUMERO})"
)



NUMERO = r"(?:1+0*|0)?[+-]?\$"


def decode_number(numero: str) -> int:
    if numero == "$":
        return 0

    match = re.fullmatch(r"(1+0*|0)?([+-])?\$", numero)

    if not match:
        raise ValueError(f"Numero invalido: {numero}")

    magnitude = (match.group(1) or "0").count("1")
    sinal = match.group(2) or "+"

    return magnitude if sinal == "+" else -magnitude


def decode_fita(fita: str) -> dict:
    fita = fita.strip()

    match = PADRAO_DIRETO.fullmatch(fita)

    if match:
        dias_depois = decode_number(match.group(1))
        horario_chegada = decode_number(match.group(2))

        return {
            "modo": "direto",
            "dias_depois": dias_depois,
            "horario_chegada": horario_chegada,
        }

    match = PADRAO_CONEXAO.fullmatch(fita)

    if match:
        dias_depois_destino = decode_number(match.group(1))
        horario_chegada_destino = decode_number(match.group(2))
        dias_depois_hub = decode_number(match.group(3))
        horario_chegada_hub = decode_number(match.group(4))

        return {
            "modo": "conexao",
            "dias_depois_destino": dias_depois_destino,
            "horario_chegada_destino": horario_chegada_destino,
            "dias_depois_hub": dias_depois_hub,
            "horario_chegada_hub": horario_chegada_hub,
        }

    raise ValueError("Formato de fita invalido.")


def main():
    parser = argparse.ArgumentParser(
        description="Decodifica os dados de uma fita."
    )

    parser.add_argument(
        "fita",
        nargs="?",
        help="Fita codificada. Se omitida, le stdin.",
    )

    args = parser.parse_args()

    fita = args.fita if args.fita is not None else sys.stdin.read()

    try:
        resultado = decode_fita(fita)
    except ValueError as erro:
        parser.error(str(erro))

    for chave, valor in resultado.items():
        print(f"{chave}: {valor}")


if __name__ == "__main__":
    main()
