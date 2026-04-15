import pygame
import sys
from constants import *
from logger import log_state,log_event
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
	print("Starting Asteroids with pygame: 2.6.1")
	print("Screen width:",SCREEN_WIDTH,"\nScreen height:",SCREEN_HEIGHT)
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Shot.containers = (shots,drawable,updatable)
	Player.containers = (updatable,drawable)
	Asteroid.containers = (asteroids,updatable,drawable)
	AsteroidField.containers = (updatable)
	user = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
	field = AsteroidField()
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black", rect=None, special_flags=0)
		updatable.update(dt)
		for a in asteroids:
			if a.collides_with(user) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()

			for s in shots: 
				if a.collides_with(s):
					log_event("asteroid_shot")
					s.kill()
					a.split()

		for p in drawable:
			p.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
