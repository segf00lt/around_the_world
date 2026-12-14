#!/bin/sh



echo example 1
./encode.py --horario-partida 22 --duracao-1 11 --tempo-espera 3 --duracao-2 12 --offset-origem 45 oeste --offset-hub 0 oeste --offset-destino 135 leste conexao

echo
echo example 2

./encode.py --horario-partida 15 --duracao-1 4 --offset-origem 75 oeste --offset-destino 15 leste direto

echo
echo example 3
./encode.py --horario-partida 5 --duracao-1 7 --tempo-espera 7 --duracao-2 3 --offset-origem 0 leste --offset-hub 60 leste --offset-destino 15 oeste conexao

echo
echo example 4

./encode.py --horario-partida 9 --duracao-1 6 --offset-origem 75 leste --offset-destino 45 leste direto

echo
echo example 5
./encode.py --horario-partida 5 --duracao-1 4 --tempo-espera 2 --duracao-2 3 --offset-origem 0 leste --offset-hub 15 leste --offset-destino 15 oeste conexao

echo
echo example 6

./encode.py --horario-partida 5 --duracao-1 6 --offset-origem 15 leste --offset-destino 30 leste direto
