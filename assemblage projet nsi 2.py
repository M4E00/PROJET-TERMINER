import pygame
import sys
import time
import random
import tkinter as tk
from tkinter import messagebox

# Ajoutez une variable pour suivre si le jeu est en cours ou non
jeu_en_cours = False

# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Instructions du jeu")

# Création d'une zone de texte pour les instructions
texte = """
Bienvenue dans le jeu Lasers Espace!

Instructions:
- Utilisez les flèches gauche et droite pour déplacer votre personnage.
- Évitez de toucher les étoiles pour ne pas perdre.
- Répondez correctement aux questions du quiz pour continuer le jeu.
- Vous devez obtenir au moins la moitié des réponses correctes pour continuer.
- Fermer la page pour commencer le jeu.

Bonne chance!
"""

# Création d'un label pour afficher les instructions
label = tk.Label(fenetre, text=texte, font=("Helvetica", 14), justify="left", wraplength=400, padx=20, pady=20)
label.pack()

# Lancement de la boucle principale de la fenêtre
fenetre.mainloop()

# Initialisation de Pygame
pygame.init()

# Définition des couleurs
BLANC = (255, 255, 255)

# Dimensions de la fenêtre
LARGEUR, HAUTEUR = 800, 600
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Sélection du personnage")

# Chargement des images de sélection
image_masculin = pygame.image.load('imagepro/mascu.png')
image_feminin = pygame.image.load('imagepro/fem.png')
image_fond = pygame.image.load('imagepro/selection.jpg')  # Chemin de l'image de fond

# Redimensionner les images si nécessaire
LARGEUR_PERSONNAGE, HAUTEUR_PERSONNAGE = 200, 200
image_masculin = pygame.transform.scale(image_masculin, (LARGEUR_PERSONNAGE, HAUTEUR_PERSONNAGE))
image_feminin = pygame.transform.scale(image_feminin, (LARGEUR_PERSONNAGE, HAUTEUR_PERSONNAGE))
image_fond = pygame.transform.scale(image_fond, (LARGEUR, HAUTEUR))

# Positions des images
rect_masculin = image_masculin.get_rect(center=(200, HAUTEUR // 2))
rect_feminin = image_feminin.get_rect(center=(600, HAUTEUR // 2))

# Liste des questions et des réponses
questions = [
    ("La capitale de la France est Paris.", True),
    ("L'Empire romain est tombé en 476 après J.-C.", True),
    ("La muraille de Chine est visible depuis la lune.", False),
    ("La Terre a 4 lunes.", False),
    ("L'Afrique est le plus grand continent du monde.", False),
    ("L'éléphant est le plus grand animal terrestre.", True),
    ("L'électricité a été découverte par Thomas Edison.", False),
    ("La Joconde a été peinte par Léonard de Vinci.", True),
    ("La première guerre mondiale a commencé en 1914.", True),
    ("Le Mont Everest est la plus haute montagne du monde.", True)
]

question_actuelle = 0
score = 0

def verifier_reponse(reponse_utilisateur, fenetre_quiz, joueur, temps_ecoule, etoiles, chemin_image_personnage):
    global question_actuelle, score, jeu_en_cours
    reponse_correcte = questions[question_actuelle][1]
    if reponse_utilisateur == reponse_correcte:
        score += 1
        messagebox.showinfo("Résultat", "Correct!")
    else:
        messagebox.showinfo("Résultat", "Faux!")
    
    question_actuelle += 1
    if question_actuelle < len(questions):
        afficher_question()
    else:
        fenetre_quiz.destroy()
        if score >= len(questions) / 2:
            relancer_jeu(joueur, temps_ecoule, etoiles, chemin_image_personnage)
        else:
            afficher_fin_de_jeu()

def afficher_question():
    label_question.config(text=questions[question_actuelle][0])

def lancer_quiz(joueur, temps_ecoule, etoiles, chemin_image_personnage):
    global question_actuelle, score
    question_actuelle = 0
    score = 0

    fenetre_quiz = tk.Tk()
    fenetre_quiz.title("Quiz de Culture Générale - Vrai ou Faux")
    fenetre_quiz.config(bg="dark grey")

    global label_question
    label_question = tk.Label(fenetre_quiz, text="", font=("Helvetica", 16), wraplength=300, bg="dark grey", fg="white")
    label_question.pack(pady=20)

    bouton_vrai = tk.Button(fenetre_quiz, text="Vrai", command=lambda: verifier_reponse(True, fenetre_quiz, joueur, temps_ecoule, etoiles, chemin_image_personnage), width=10, height=2, bg="grey", fg="white")
    bouton_vrai.pack(side="left", padx=20, pady=20)

    bouton_faux = tk.Button(fenetre_quiz, text="Faux", command=lambda: verifier_reponse(False, fenetre_quiz, joueur, temps_ecoule, etoiles, chemin_image_personnage), width=10, height=2, bg="grey", fg="white")
    bouton_faux.pack(side="right", padx=20, pady=20)

    afficher_question()
    fenetre_quiz.mainloop()

def afficher_fin_de_jeu():
    if messagebox.askyesno("Game Over", "Vous avez perdu. Le jeu est terminé. Voulez-vous rejouer?"):
        main()
    else:
        pygame.quit()
        sys.exit()

def relancer_jeu(joueur, temps_ecoule, etoiles, chemin_image_personnage):
    global jeu_en_cours
    jeu_en_cours = True
    jeu_principal(chemin_image_personnage, joueur, temps_ecoule, etoiles, relance=True)

    

def jeu_principal(chemin_image_personnage, joueur=None, temps_ecoule=0, etoiles=None, relance=False):
    global jeu_en_cours
    pygame.font.init()
    FENETRE = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Lasers Espace")

    LARGEUR_JOUEUR = 100
    HAUTEUR_JOUEUR = 110

    FOND = pygame.transform.scale(pygame.image.load("imagepro/galaxie.jpg"), (LARGEUR, HAUTEUR))
    IMAGE_JOUEUR = pygame.transform.scale(pygame.image.load(chemin_image_personnage), (LARGEUR_JOUEUR, HAUTEUR_JOUEUR))
    VITESSE_JOUEUR = 5
    LARGEUR_ETOILE = 20
    HAUTEUR_ETOILE = 20
    VITESSE_ETOILE = 5

    IMAGE_ETOILE = pygame.transform.scale(pygame.image.load("imagepro/star.png"), (LARGEUR_ETOILE, HAUTEUR_ETOILE))

    POLICE = pygame.font.SysFont("comicsans", 30)

    def dessiner(joueur, temps_ecoule, etoiles):
        FENETRE.blit(FOND, (0, 0))

        texte_temps = POLICE.render(f"Temps: {round(temps_ecoule)}s", 1, (255, 255, 255))
        FENETRE.blit(texte_temps, (10, 10))

        FENETRE.blit(IMAGE_JOUEUR, (joueur.x, joueur.y))

        for etoile in etoiles:
            FENETRE.blit(IMAGE_ETOILE, etoile)

        pygame.display.update()

    if not joueur:
        joueur = pygame.Rect(200, HAUTEUR - HAUTEUR_JOUEUR, LARGEUR_JOUEUR, HAUTEUR_JOUEUR)
    if not etoiles:
        etoiles = []
    horloge = pygame.time.Clock()
    heure_debut = time.time() - temps_ecoule

    increment_ajout_etoile = 2000
    compteur_etoile = 0

    en_cours = True
    game_over_affiche = False

    while en_cours:
        compteur_etoile += horloge.tick(60)

        temps_ecoule = time.time() - heure_debut

        if compteur_etoile > increment_ajout_etoile:
            for _ in range(3):
                x_etoile = random.randint(0, LARGEUR - LARGEUR_ETOILE)
                etoile = pygame.Rect(x_etoile, -HAUTEUR_ETOILE, LARGEUR_ETOILE, HAUTEUR_ETOILE)
                etoiles.append(etoile)

            increment_ajout_etoile = max(200, increment_ajout_etoile - 50)
            compteur_etoile = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                en_cours = False
                jeu_en_cours = False
                break

        touches = pygame.key.get_pressed()
        if touches[pygame.K_LEFT] and joueur.x - VITESSE_JOUEUR >= 0:
            joueur.x -= VITESSE_JOUEUR
        if touches[pygame.K_RIGHT] and joueur.x + VITESSE_JOUEUR + joueur.width <= LARGEUR:
            joueur.x += VITESSE_JOUEUR

        dessiner(joueur, temps_ecoule, etoiles)
        
        for etoile in etoiles[:]:
            etoile.y += VITESSE_ETOILE
            if etoile.y > HAUTEUR:
                etoiles.remove(etoile)
            elif etoile.colliderect(joueur):
                en_cours = False
                game_over_affiche = not relance
                break

        

    if game_over_affiche:
        etoiles.remove(etoile)
        texte_perdu = POLICE.render("GAME OVER!", 1, (255, 255, 255))
        FENETRE.blit(texte_perdu, (LARGEUR / 2 - texte_perdu.get_width() / 2, HAUTEUR / 2 - texte_perdu.get_height() / 2))
        pygame.display.update()
        pygame.time.delay(2000)

    lancer_quiz(joueur, temps_ecoule, etoiles, chemin_image_personnage)

    pygame.quit()

def main():
    en_cours = True
    chemin_image_personnage = ""

    while en_cours:
        ecran.blit(image_fond, (0, 0))
        
        ecran.blit(image_masculin, rect_masculin.topleft)
        ecran.blit(image_feminin, rect_feminin.topleft)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect_masculin.collidepoint(event.pos):
                    chemin_image_personnage = 'imagepro/mascu.png'
                    print("Lancement du jeu avec un personnage masculin.")
                    en_cours = False  # Fermer la fenêtre de sélection et démarrer le jeu
                if rect_feminin.collidepoint(event.pos):
                    chemin_image_personnage = 'imagepro/fem.png'
                    print("Lancement du jeu avec un personnage féminin.")
                    en_cours = False  # Fermer la fenêtre de sélection et démarrer le jeu

        pygame.display.flip()

    # Lancer le jeu après la sélection du personnage
    if chemin_image_personnage:
        jeu_principal(chemin_image_personnage, 0)
        
# Démarrer le jeu
if __name__ == "__main__":
    main()
