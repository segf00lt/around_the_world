#!/usr/bin/env python3


import argparse
import sys


def encode_number(n: int) -> str:
    if n == 0:
        return "0+$"

    sinal = "+" if n > 0 else "-"
    return "1" * abs(n) + sinal + "$"


def converter_horario(horario: str) -> int:
    try:
        horas, minutos = map(int, horario.split(":"))
    except ValueError:
        raise argparse.ArgumentTypeError("Use HH:MM.")

    if not (0 <= horas < 24 and 0 <= minutos < 60):
        raise argparse.ArgumentTypeError("Horario invalido.")

    return horas


def converter_duracao(horas: float) -> int:
    return round(horas)


def converter_offset(graus: float, direcao: str) -> int:
    offset = round(graus / 15)

    if direcao == "oeste":
        return -offset

    return offset


def ler_offset(graus: float, direcao: str) -> int:
    return converter_offset(graus, direcao)


def encode_direto(
    hora_partida,
    duracao_1,
    offset_origem,
    offset_destino,
):
    parametros = [
        hora_partida,
        duracao_1,
        offset_origem,
        offset_destino,
    ]

    return "d" + "".join(encode_number(n) for n in parametros)


def encode_conexao(
    hora_partida,
    duracao_1,
    offset_origem,
    offset_hub,
    offset_destino,
    tempo_espera,
    duracao_2,
):
    parametros = [
        hora_partida,
        duracao_1,
        offset_origem,
        offset_hub,
        offset_destino,
        tempo_espera,
        duracao_2,
    ]

    return "c" + "".join(encode_number(n) for n in parametros)



def main():
    parser = argparse.ArgumentParser(
        description="Codifica os parametros de uma viagem na fita."
    )

    parser.add_argument(
        "modo",
        choices=["direto", "conexao"],
        help="Modo de viagem: direto ou conexao",
    )

    parser.add_argument("--horario-partida", required=True, type=converter_horario)
    parser.add_argument("--duracao-1", required=True, type=float)

    parser.add_argument("--offset-origem", nargs=2, required=True,
                        metavar=("GRAUS", "DIRECAO"))

    parser.add_argument("--offset-destino", nargs=2, required=True,
                        metavar=("GRAUS", "DIRECAO"))

    parser.add_argument("--offset-hub", nargs=2,
                        metavar=("GRAUS", "DIRECAO"))

    parser.add_argument("--tempo-espera", type=float)
    parser.add_argument("--duracao-2", type=float)

    args = parser.parse_args()

    def validar_direcao(offset):
        if offset is None:
            return None

        graus, direcao = offset
        direcao = direcao.lower()

        if direcao not in ("leste", "oeste"):
            parser.error("Direcao deve ser leste ou oeste.")

        try:
            graus = float(graus)
        except ValueError:
            parser.error("Graus devem ser numericos.")

        if graus % 15 != 0 or graus == 0:
            parser.error("Offsets devem ser multiplos de 15 não nulos")

        return ler_offset(graus, direcao)

    hora_partida = args.horario_partida
    duracao_1 = converter_duracao(args.duracao_1)
    offset_origem = validar_direcao(args.offset_origem)
    offset_destino = validar_direcao(args.offset_destino)

    if args.modo == "direto":
        fita = encode_direto(
            hora_partida,
            duracao_1,
            offset_origem,
            offset_destino,
        )
    else:
        if args.offset_hub is None or args.tempo_espera is None or args.duracao_2 is None:
            parser.error(
                "O modo conexao exige --offset-hub, "
                "--tempo-espera e --duracao-2."
            )

        fita = encode_conexao(
            hora_partida,
            duracao_1,
            offset_origem,
            validar_direcao(args.offset_hub),
            offset_destino,
            converter_duracao(args.tempo_espera),
            converter_duracao(args.duracao_2),
        )

    sys.stdout.write(fita + "\n")


if __name__ == "__main__":
    main()
