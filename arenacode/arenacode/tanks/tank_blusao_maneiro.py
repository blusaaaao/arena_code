from core.tank import Tank
from core.action import Action

class blusao_junior(Tank):
    def __init__(self):
        super().__init__(nome="blusao_junior", cor=(0, 0, 255))
    
    def programar(self):
    
        self.configurar_gatilhos(vida=30, municao=1, alerta=3.5)

        self.patrulhar([
            Action.MOVER_FRENTE(60),
            Action.VARREDURA_RADAR (180),
            Action.MOVER_FRENTE (40),
            Action.GIRAR_ALEATORIO
        ])

        self.inimigo_encontrado([
            Action.MIRAR,
            Action.ATIRAR_FRACA,
        ])

        self.recebendo_ataque([
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO,
            Action.ESQUIVA_SMART
            
        ])

        self.fugir([
            Action.PERSEGUIR(50),
            Action.ESQUIVA_SMART,
            Action.MIRAR,
            Action.ATIRAR_MEDIA
        ])