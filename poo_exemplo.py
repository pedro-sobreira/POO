"""
Exemplo de Programacao Orientada a Objetos (POO) em Python.
Este script demonstra os quatro pilares da POO:
1. Abstracao
2. Encapsulamento
3. Heranca
4. Polimorfismo
"""

import os
import platform
from abc import ABC, abstractmethod

def limpar_tela():
    """Limpa o terminal de acordo com o sistema operacional"""
    if platform.system().lower() == "windows":
        os.system("cls")
    else:
        os.system("clear")

# 1. ABSTRACAO: Definindo uma classe abstrata que serve como modelo
class Animal(ABC):
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def emitir_som(self):
        """Metodo abstrato que deve ser implementado pelas subclasses"""
        pass

    def descrever(self):
        return f"Este e um animal chamado {self.nome}."

# 2. HERANCA: Criando subclasses que herdam de Animal
class Cachorro(Animal):
    def __init__(self, nome, raca):
        # Chamando o construtor da classe pai
        super().__init__(nome)
        self.raca = raca

    # Implementacao do metodo abstrato
    def emitir_som(self):
        return "Au Au!"

    # Sobrescrita de metodo (Polimorfismo)
    def descrever(self):
        return f"{super().descrever()} Ele e um cachorro da raca {self.raca}."

class Gato(Animal):
    def __init__(self, nome, cor):
        super().__init__(nome)
        # 3. ENCAPSULAMENTO: Atributo privado (__humor)
        self.__humor = "calmo"
        self.cor = cor

    def emitir_som(self):
        return "Miau!"

    # Metodo para acessar atributo privado (Getter)
    def get_humor(self):
        return self.__humor

    # Metodo para modificar atributo privado (Setter)
    def set_humor(self, novo_humor):
        self.__humor = novo_humor

# 4. POLIMORFISMO: Uma funcao que trata diferentes objetos da mesma forma
def fazer_animal_falar(animal):
    print(f"{animal.nome} diz: {animal.emitir_som()}")

def main():
    # Limpa a tela no inicio do programa
    limpar_tela()

    # Instanciando objetos
    meu_dog = Cachorro("Rex", "Labrador")
    meu_cat = Gato("Whiskers", "Branco")

    print("--- Demonstracao de POO ---")
    
    # Testando Heranca e Polimorfismo
    print(meu_dog.descrever())
    fazer_animal_falar(meu_dog)
    
    print("\n" + meu_cat.descrever())
    fazer_animal_falar(meu_cat)

    # Testando Encapsulamento
    print(f"\nHumor inicial do gato: {meu_cat.get_humor()}")
    meu_cat.set_humor("agitado")
    print(f"Novo humor do gato: {meu_cat.get_humor()}")

    # Tentativa de acesso direto ao atributo privado
    try:
        print(meu_cat.__humor)
    except AttributeError:
        print("\nNao e possivel acessar '__humor' diretamente devido ao encapsulamento.")

if __name__ == "__main__":
    main()
