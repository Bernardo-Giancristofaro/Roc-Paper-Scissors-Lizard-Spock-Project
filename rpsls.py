import time

def print_lento(text, delay=0.05): 
  """
  Função para o testo sair lento.
  """

  for caractere in text:
    print(caractere, end='', flush=True)
    time.sleep(delay)
  
titulo_lento = """================================
Rock Paper Scissors Lizard Spock
================================ """
print_lento(titulo_lento, delay=0.05)
time.sleep(0.5)


import random

options = {
  1: "✊",  # Rock
  2: "✋",  # Paper
  3: "✌️",  # Scissors
  4: "🦎",  # Lizard
  5: "🖖"   # Spock
}

regras = {
  1: [3, 4],  # Rock vence Scissors e Lizard
  2: [1, 5],  # Paper vence Rock e Spock
  3: [2, 4],  # Scissors vence Paper e Lizard
  4: [2, 5],  # Lizard vence Paper e Spock
  5: [1, 3]   # Spock vence Rock e Scissors
}

player_score = 0
computer_score = 0

print(" 1) ✊ ")
time.sleep(0.5)
print(" 2) ✋ ")
time.sleep(0.5)
print(" 3) ✌️ ")
time.sleep(0.5)
print(" 4) 🦎 ")
time.sleep(0.5)
print(" 5) 🖖 ")
time.sleep(0.5)


try: 
  time.sleep(0.5)
  player = int(input("Pick a number: "))
  if player not in options:
    print("Error,try again")
    time.sleep(0.5)
    
except ValueError:
  print("Please, choose a valid number")
  time.sleep(0.5)
  

computer_choose = random.randint(1, 5)

time.sleep(0.5)
print(f"\nYou chose: {options[player]}")
time.sleep(0.5)
print(f"The computer chose: {options[computer_choose]}")
time.sleep(0.5)


if player == computer_choose:
  time.sleep(0.5)
  print("Draw!")
  time.sleep(0.5)
elif computer_choose in regras[player]:
  print("The player won!")
  player_score += 1
  time.sleep(0.5)
else:
  print("The computer won!")
  computer_score += 1
  time.sleep(0.5)

time.sleep(0.5)
print(f"\nScore: Player {player_score} x {computer_score} Computer")
time.sleep(0.5)

continuar = input("\nPlya again? (y/n): ").lower()
if continuar != "y":
  time.sleep(0.5)
  print("\nFinal Score:")
  time.sleep(0.5)
  print(f"Player: {player_score} | Computer: {computer_score}")
  time.sleep(0.5)
  print("Thanks for playing")
  time.sleep(0.5)