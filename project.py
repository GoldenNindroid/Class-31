import pygame 
pygame.init()
width = 500
height = 500


screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("my first game screen")
screen.fill((58,58,58))


goober_image = pygame.transform.scale(
    pygame.image.load("goober.png").convert_alpha(),(200,200))
goober_rect = goober_image.get_rect(center=(width//2, height//2-30))


done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    pygame.display.flip()
    screen.blit(goober_image, goober_rect)