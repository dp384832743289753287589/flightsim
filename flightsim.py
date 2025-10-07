import pygame, sys, time
pygame.init()
screen=pygame.display.set_mode((800,400))
run=True
clock=pygame.time.Clock()
pygame.display.set_caption("Flight simulator V1.0")
pygame.display.set_icon(pygame.image.load('airplane.png'))
ground=pygame.rect.Rect(0,275,800,400)
image=pygame.image.load('airplane.png')
cloud1=pygame.rect.Rect(100,50,200,100)
cloud2=pygame.rect.Rect(400,200,200,100)
post=pygame.rect.Rect(750,ground.y-20,20,20)
throttle=0
x_speed=0
y_speed=0
john=image.get_rect()
john.topleft=(50, ground.y-35)
y=john.y
throttle=0
font=pygame.font.SysFont("Arial",15,bold=True)
status="stop"
altitude=0
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                throttle = 1 
            elif event.key == pygame.K_0:
                throttle = 0
    screen.fill((135,206,235))
    pygame.draw.rect(screen,(0,255,0),ground)
    screen.blit(image,john.topleft)
    screen.blit(font.render(f"Speed: {x_speed} mph",True,(0,0,0)),(600,20))
    screen.blit(font.render(f"Throttle: {throttle}",True,(0,0,0)),(600,50)) 
    screen.blit(font.render(f"altitude:{altitude}",True,(0,0,0)),(600,80))  
    if throttle==1:
        x_speed+=2.5
        cloud1.x-=x_speed/10
        post.x-=x_speed/10
        status="go"
        x_speed=min(x_speed,300)
        if cloud1.right<0:
            cloud1.x=800
        if post.right<0:
            post.x=800
    elif throttle==0:
        x_speed-=2.5
        cloud1.x-=x_speed/10
        post.x-=x_speed/10
        x_speed=max(x_speed,0)
        if cloud1.right<0:
            cloud1.x=800
        if post.right<0:
            post.x=800
        status="stop"

    if pygame.key.get_pressed()[pygame.K_UP] and throttle==1:
        y_speed-=0.1
        john.y+=y_speed
        y_speed=max(y_speed,-10)
        if john.y>=-15:
            altitude+=10

    else:
        y_speed+=1.8
        john.y+=y_speed
        y_speed=min(y_speed,0)
        john.y=min(john.y,ground.y-40)
        altitude-=7.5
        altitude=max(altitude-100,0)
    if john.y<=-15:
        john.y=0
        y_speed=0
        altitude=24000

    
    pygame.draw.ellipse(screen,(255,255,255),cloud1)
    pygame.draw.ellipse(screen,(255,255,255),cloud1)
    pygame.draw.rect(screen,(255,255,255),post)
    pygame.display.update()
    clock.tick(60)

pygame.quit()