import random
import pygame

pygame.init()
words = {
    "java": "A popular programming language",
    "apple": "A famous fruit",
    "television": "An electronic machine",
    "library": "A place to study",
    "kerala": "name of an indian state",
    "oxygen": "one thing you cannot live without",
    "carrom": "The name a indoor game"
}
word=random.choice(list(words.keys()))
hint=words[word]
guessed_word=["_"]*len(word)
guessed_letter=[]
incorrect_guesses=0
max_incorrect=6

#window
width,height=900,600
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("HANGMAN GAME")

#font
title_font = pygame.font.SysFont("arial", 40, bold=True)
word_font = pygame.font.SysFont("arial", 50)
text_font = pygame.font.SysFont("arial", 28)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (52, 152, 219)
RED = (231, 76, 60)
GREEN = (46, 204, 113)

#FUNCTIONS 
def reset_game():
    global word, hint, guessed_letter, incorrect_guesses

    word = random.choice(list(words.keys()))
    hint = words[word]
    guessed_letter = []
    incorrect_guesses = 0
def draw_hangman(stage):
    pygame.draw.line(screen, BLACK, (150, 500), (350, 500), 5)
    pygame.draw.line(screen, BLACK, (250, 500), (250, 100), 5)
    pygame.draw.line(screen, BLACK, (250, 100), (450, 100), 5)
    pygame.draw.line(screen, BLACK, (450, 100), (450, 150), 5)

    if stage >= 1:
        pygame.draw.circle(screen, BLACK, (450, 180), 30, 3)
    if stage >= 2:
        pygame.draw.line(screen, BLACK, (450, 210), (450, 320), 3)
    if stage >= 3:
        pygame.draw.line(screen, BLACK, (450, 240), (400, 280), 3)
    if stage >= 4:
        pygame.draw.line(screen, BLACK, (450, 240), (500, 280), 3)
    if stage >= 5:
        pygame.draw.line(screen, BLACK, (450, 320), (400, 390), 3)
    if stage >= 6:
        pygame.draw.line(screen, BLACK, (450, 320), (500, 390), 3)

def get_display_word():
    display=""
    for letter in word :
        if letter in guessed_letter:
            display +=letter +" "
        else:
            display +="_ "
    return display

#game loop
running=True
while running :
    screen.fill(WHITE)

    #title 
    title=title_font.render("hangman",True,BLUE)
    screen.blit(title, (350, 20))

    # Word
    word_surface = word_font.render(get_display_word(), True, BLACK)
    screen.blit(word_surface, (500, 250))

    # Chances
    chances = text_font.render(
            f"Wrong Guesses: {incorrect_guesses}/{max_incorrect}",
            True,
            RED
        )
    screen.blit(chances, (500, 350))
        # Hint
    hint_text = text_font.render(
        f"Hint: {hint}",
        True,
        BLUE
    )
    screen.blit(hint_text, (500, 180))

    button_rect = pygame.Rect(350, 520, 200, 50)

    pygame.draw.rect(screen, BLUE, button_rect)
    button_text = text_font.render("Play Again", True, WHITE)
    screen.blit(button_text, (390, 532))
    # Word
    word_surface = word_font.render(
        get_display_word(),
        True,
        BLACK
    )
    screen.blit(word_surface, (500, 250))

    draw_hangman(incorrect_guesses)


    # Win condition
    if all(letter in guessed_letter for letter in word):
            win_text = title_font.render("YOU WIN! 🎉", True, GREEN)
            screen.blit(win_text, (500, 450))

        # Lose condition
    elif incorrect_guesses >= max_incorrect:
            lose_text = title_font.render(
                f"GAME OVER! Word: {word}",
                True,
                RED
            )
            screen.blit(lose_text, (350, 450))

    pygame.display.update()

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
              if button_rect.collidepoint(event.pos):
                 reset_game()
            if event.type == pygame.KEYDOWN:
                if incorrect_guesses < max_incorrect and not all(
                    letter in guessed_letter for letter in word
                ):
                    guess = event.unicode.lower()

                    if guess.isalpha() and len(guess) == 1:
                        if guess not in guessed_letter:
                            guessed_letter.append(guess)

                            if guess not in word:
                             incorrect_guesses += 1
                    

pygame.quit()

