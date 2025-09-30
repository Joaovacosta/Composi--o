class Processador:
    def __init__(self, modelo, velocidade):
        self.__modelo = modelo
        self.__velocidade = velocidade
    
    def getModelo(self):
        return self.__modelo

    def getVelocidade(self):
        return self.__velocidade

    def __str__(self):
        return f"Processador: {self.__modelo}, {self.__velocidade} GHz"

class RAM:
    def __init__(self, tipo, capacidade):
        self.__capacidade = capacidade
        self.__tipo = tipo
        
    
    def getTipo(self):
        return self.__tipo
    
    def getCapacidade(self):
        return self.__capacidade
    
    def __str__(self):
        return f"TIpo da Memória RAM: {self.__tipo}\n{self.__capacidade} GB RAM"
        

class Armazenamento:
    def __init__(self, tipo, capacidade):
        self.__tipo = tipo
        self.__capacidade = capacidade
    
    def getTipo(self):
        return self.__tipo
    
    def getCapacidade(self):
        return self.__capacidade
    
    def __str__(self):
        return f"Tipo do Armazenamento: {self.__tipo}\n{self.__capacidade} GB de Armazenamento"
class Computador:
    def __init__(self, marca, modelo, marca_pro, velocidade_pro, capacidade_ram, tipo_ram, tipo_arm, capacidade_arm):
        self.__marca = marca
        self.__modelo = modelo
        self.__processador = Processador(marca_pro, velocidade_pro)
        self.__ram = RAM(capacidade_ram, tipo_ram)
        self.__armazenamento = Armazenamento(tipo_arm, capacidade_arm)
        
    def getProcessador(self):
        return self.__processador

    def getRAM(self):
        return self.__ram

    def getArmazenamento(self):
        return self.__armazenamento

    def __str__(self):
        return f"{self.__processador}\n{self.__ram}\n{self.__armazenamento}"
    
pc = Computador("Ryzen", "AMD", "Ryzen AMD 5 5300", "3.5", "DDR5", "32", "SSD", "2TB")

print(pc)