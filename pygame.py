import pygame
import random
import sys



pygame.init()



LARGURA_TELA = 800
ALTURA_TELA = 600

tela = pygame.display.set_mode(
    (LARGURA_TELA, ALTURA_TELA)
)

pygame.display.set_caption("Desviador de Meteoros")

FPS = 60
relogio = pygame.time.Clock()


PRETO = (10, 10, 25)
BRANCO = (255, 255, 255)

AZUL_NAVE = (60, 180, 255)
AZUL_CLARO = (150, 230, 255)

VERMELHO = (220, 50, 50)
VERMELHO_CLARO = (255, 100, 70)

LARANJA = (255, 120, 30)
AMARELO = (255, 220, 60)

CINZA = (120, 120, 120)



fonte_hud = pygame.font.SysFont("arial", 28)
fonte_game_over = pygame.font.SysFont(
    "arial",
    60,
    bold=True
)
fonte_mensagem = pygame.font.SysFont("arial", 26)


def gerar_estrelas(quantidade):

    estrelas = []

    for i in range(quantidade):

        x = random.randint(0, LARGURA_TELA)
        y = random.randint(0, ALTURA_TELA)
        tamanho = random.randint(1, 2)

        estrelas.append(
            (x, y, tamanho)
        )

    return estrelas


def desenhar_fundo_estrelado(
    superficie,
    estrelas
):

    superficie.fill(PRETO)

    for ex, ey, tamanho in estrelas:

        pygame.draw.circle(
            superficie,
            BRANCO,
            (ex, ey),
            tamanho
        )


def desenhar_texto_centralizado(
    superficie,
    texto,
    fonte,
    cor,
    y
):

    imagem = fonte.render(
        texto,
        True,
        cor
    )

    x = (
        LARGURA_TELA -
        imagem.get_width()
    ) // 2

    superficie.blit(
        imagem,
        (x, y)
    )




class Jogador:

    def __init__(self):

        self.largura = 70
        self.altura = 50

        self.x = (
            LARGURA_TELA -
            self.largura
        ) // 2

        self.y = ALTURA_TELA - 90

        self.velocidade = 7

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura
        )

    def mover(self, teclas):

        if (
            teclas[pygame.K_LEFT]
            or teclas[pygame.K_a]
        ):
            self.x -= self.velocidade

        if (
            teclas[pygame.K_RIGHT]
            or teclas[pygame.K_d]
        ):
            self.x += self.velocidade


        
        if self.x < 0:
            self.x = 0

        if (
            self.x + self.largura
            > LARGURA_TELA
        ):
            self.x = (
                LARGURA_TELA -
                self.largura
            )

        

        self.rect.x = self.x
        self.rect.y = self.y

    def desenhar(self, superficie):

    

        pontos = [
            (
                self.x + self.largura // 2,
                self.y
            ),
            (
                self.x,
                self.y + self.altura
            ),
            (
                self.x + self.largura,
                self.y + self.altura
            )
        ]

        pygame.draw.polygon(
            superficie,
            AZUL_NAVE,
            pontos
        )



        pygame.draw.circle(
            superficie,
            AZUL_CLARO,
            (
                self.x + self.largura // 2,
                self.y + 20
            ),
            10
        )

        

        chama = [
            (
                self.x + 25,
                self.y + self.altura
            ),
            (
                self.x + 35,
                self.y + self.altura + 20
            ),
            (
                self.x + 45,
                self.y + self.altura
            )
        ]

        pygame.draw.polygon(
            superficie,
            LARANJA,
            chama
        )


#
class Meteoro:

    def __init__(self):

        self.raio = random.randint(
            15,
            35
        )

        self.x = random.randint(
            self.raio,
            LARGURA_TELA - self.raio
        )

        

        self.y = -self.raio

        self.velocidade = random.uniform(
            3,
            7
        )

    def mover(self):

        self.y += self.velocidade

    def desenhar(self, superficie):

    

        pygame.draw.circle(
            superficie,
            VERMELHO,
            (
                int(self.x),
                int(self.y)
            ),
            self.raio
        )

        

        pygame.draw.circle(
            superficie,
            CINZA,
            (
                int(
                    self.x -
                    self.raio * 0.3
                ),
                int(
                    self.y -
                    self.raio * 0.2
                )
            ),
            max(2, self.raio // 5)
        )

        pygame.draw.circle(
            superficie,
            CINZA,
            (
                int(
                    self.x +
                    self.raio * 0.3
                ),
                int(
                    self.y +
                    self.raio * 0.2
                )
            ),
            max(2, self.raio // 6)
        )

    def get_hitbox(self):

        return pygame.Rect(
            int(self.x - self.raio),
            int(self.y - self.raio),
            self.raio * 2,
            self.raio * 2
        )

    def saiu_da_tela(self):

        return (
            self.y - self.raio
            > ALTURA_TELA
        )




def main():

    jogador = Jogador()

    meteoros = []

    estrelas = gerar_estrelas(100)

    pontuacao = 0

    contador_meteoro = 0

    intervalo_meteoro = 35

    jogo_ativo = True

    rodando = True

   

    while rodando:

   

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:

                rodando = False

            if evento.type == pygame.KEYDOWN:

                

                if evento.key == pygame.K_ESCAPE:

                    rodando = False

                
                if (
                    evento.key == pygame.K_r
                    and not jogo_ativo
                ):

                    jogador = Jogador()

                    meteoros = []

                    pontuacao = 0

                    contador_meteoro = 0

                    jogo_ativo = True

    

        if jogo_ativo:

            teclas = pygame.key.get_pressed()


            jogador.mover(teclas)

        

            contador_meteoro += 1

            if (
                contador_meteoro
                >= intervalo_meteoro
            ):

                meteoros.append(
                    Meteoro()
                )

                contador_meteoro = 0

    

            for meteoro in meteoros[:]:

                meteoro.mover()

                

                if meteoro.get_hitbox().colliderect(
                    jogador.rect
                ):

                    jogo_ativo = False

                    break

            

                if meteoro.saiu_da_tela():

                    meteoros.remove(
                        meteoro
                    )

                    pontuacao += 1



        desenhar_fundo_estrelado(
            tela,
            estrelas
        )

        # Meteoros

        for meteoro in meteoros:

            meteoro.desenhar(tela)

        # Nave

        jogador.desenhar(tela)

        
     

        texto_pontuacao = fonte_hud.render(
            "Pontuação: " + str(pontuacao),
            True,
            BRANCO
        )

        tela.blit(
            texto_pontuacao,
            (20, 20)
        )

    

        if not jogo_ativo:

            overlay = pygame.Surface(
                (
                    LARGURA_TELA,
                    ALTURA_TELA
                )
            )

            overlay.set_alpha(180)

            overlay.fill(
                (0, 0, 0)
            )

            tela.blit(
                overlay,
                (0, 0)
            )

            desenhar_texto_centralizado(
                tela,
                "GAME OVER",
                fonte_game_over,
                VERMELHO_CLARO,
                200
            )

            desenhar_texto_centralizado(
                tela,
                "Pontuação: "
                + str(pontuacao),
                fonte_mensagem,
                BRANCO,
                300
            )

            desenhar_texto_centralizado(
                tela,
                "Pressione R para jogar novamente",
                fonte_mensagem,
                AMARELO,
                350
            )

            desenhar_texto_centralizado(
                tela,
                "Pressione ESC para sair",
                fonte_mensagem,
                BRANCO,
                400
            )


        pygame.display.flip()

       
        relogio.tick(FPS)

  

    pygame.quit()

    sys.exit()



if __name__ == "__main__":
    main()