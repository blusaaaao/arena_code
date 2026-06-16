from core.tank import Tank
from core.action import Action

#Criação da classe Tanque
class Tanque_Tony (Tank):
    def __init__(self):
        super().__init__(nome = "Tony Ferreira", cor = (0, 0 ,255))
    def programar(self):
        self.patrulhar([
            Action.VARREDURA_RADAR,
            Action.MOVER_SEGURO(50),
            Action.MOVER_FRENTE(100)

        ])
        self.inimigo_encontrado([
            #Action.PERSEGUIR(100),
            Action.MANTER_DISTANCIA(100),
            Action.MIRAR,
            Action.ATIRAR_MEDIA,
            Action.ATIRAR_FORTE
        
        ])
        self.recebendo_ataque([
            
            Action.VARREDURA_RADAR,
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO,
            Action.ATIRAR_FORTE,
            Action.MANTER_DISTANCIA(100)
            
        ])
        self.fugir([
            Action.ESQUIVA_SMART
        ])

    