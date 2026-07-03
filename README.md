# Bamby Scape

![Bamby Scape](https://img.shields.io/badge/Status-Conclu%C3%ADdo-success)
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-green)

**Bamby Scape** é um jogo de sobrevivência em estilo plataforma desenvolvido em Python com a biblioteca **Pygame**. 

## 📖 A História do Jogo
Em um mundo consumido por um apocalipse sombrio e misterioso, a floresta outrora segura tornou-se um pesadelo vivo. As forças das trevas e criaturas monstruosas espreitam nas sombras, consumindo tudo o que encontram pela frente.

Bamby, um jovem e ágil cervo, encontra-se isolado em um deserto desolado sob a luz pálida de uma lua sinistra. Ele é o último sobrevivente de sua espécie e a sua única chance de sobrevivência é correr o mais rápido possível, desviando de perigos mortais espalhados pelo caminho.

Com o som perturbador dos monstros se aproximando a cada segundo, Bamby tem exatamente **3 minutos (180 segundos)** para escapar desta terra amaldiçoada. Mas o caminho não será fácil: a velocidade do inimigo aumenta progressivamente à medida que o tempo passa, e o menor erro pode colocá-lo cara a cara com o terror.

Será você capaz de guiar Bamby em segurança através deste labirinto de espinhos e pesadelos, ou ele se tornará apenas mais uma vítima da escuridão eterna?

## 🎯 Objetivo do Jogo
* **Sobreviver por 180 segundos (3 minutos)** até o amanhecer ou até alcançar a zona de fuga segura (Vitória).
* **Evitar os obstáculos** que surgem no caminho. Colidir com eles reduz a vida de Bamby (começa com 1000 pontos de vida).
* **Gerenciar a barra de vida.** Se a vida chegar a 0, uma terrível criatura irá capturá-lo, resultando em Fim de Jogo (*Game Over com Jumpscare*).
* **Mecânica de Regeneração:** Se você passar mais de 1 segundo (1000ms) sem sofrer dano, Bamby começará a regenerar 10 pontos de vida por segundo. Aproveite os momentos de calmaria para recuperar as suas forças!

## 🎮 Comandos de Gameplay (Controles)

### Menu Principal
* `Seta para Cima / UP` - Navegar para a opção anterior do menu.
* `Seta para Baixo / DOWN` - Navegar para a próxima opção do menu.
* `ENTER` - Confirmar/Selecionar a opção em destaque.
* `ESC` - Voltar para o menu principal (nas telas de "Objetivo" ou "Controles").

### Durante a Partida (Gameplay)
* `ESPAÇO` (Jogo Inativo) - Inicia a corrida após entrar no modo de jogo.
* `ESPAÇO` (Jogo Ativo) - Salta sobre obstáculos terrestres.
* `ESPAÇO` (Duas Vezes / Ar) - Executa o Pulo Duplo (*Double Jump*), permitindo desviar de obstáculos maiores ou mais altos.
* `ESC` - Cancela a corrida atual e retorna imediatamente ao Menu Principal.

### Telas Finais (Game Over / Vitória)
* `ENTER` ou `ESPAÇO` - Volta imediatamente ao Menu Principal.
  *(Nota: Se nenhuma tecla for pressionada, o jogo retornará automaticamente ao Menu Principal após 5 segundos na tela de derrota ou 10 segundos na tela de vitória).*

## 🚀 Como Executar o Jogo

1. Certifique-se de ter o **Python** instalado em sua máquina.
2. Clone este repositório.
3. Instale as dependências executando:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicie o jogo:
   ```bash
   python main.py
   ```

---
> **Desvie dos obstáculos. Não deixe que eles te alcancem.**
