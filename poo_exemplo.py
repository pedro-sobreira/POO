"""
Exemplo de Programação Orientada a Objetos (POO) em Python.
Este script demonstra os quatro pilares da POO:
1. Abstração
2. Encapsulamento
3. Herança
4. Polimorfismo
"""

from abc import ABC, abstractmethod

# 1. ABSTRAÇÃO: Definindo uma classe abstrata que serve como modelo
class Animal(ABC):
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def emitir_som(self):
        """Método abstrato que deve ser implementado pelas subclasses"""
        pass

    def descrever(self):
        return f"Este é um animal chamado {self.nome}."

# 2. HERANÇA: Criando subclasses que herdam de Animal
class Cachorro(Animal):
    def __init__(self, nome, raca):
        # Chamando o construtor da classe pai
        super().__init__(nome)
        self.raca = raca

    # Implementação do método abstrato
    def emitir_som(self):
        return "Au Au!"

    # Sobrescrita de método (Polimorfismo)
    def descrever(self):
        return f"{super().descrever()} Ele é um cachorro da raça {self.raca}."

class Gato(Animal):
    def __init__(self, nome, cor):
        super().__init__(nome)
        # 3. ENCAPSULAMENTO: Atributo privado (__humor)
        self.__humor = "calmo"
        self.cor = cor

    def emitir_som(self):
        return "Miau!"

    # Método para acessar atributo privado (Getter)
    def get_humor(self):
        return self.__humor

    # Método para modificar atributo privado (Setter)
    def set_humor(self, novo_humor):
        self.__humor = novo_humor

# 4. POLIMORFISMO: Uma função que trata diferentes objetos da mesma forma
def fazer_animal_falar(animal):
    print(f"{animal.nome} diz: {animal.emitir_som()}")

def main():
    # Instanciando objetos
    meu_dog = Cachorro("Rex", "Labrador")
    meu_cat = Gato("Whiskers", "Branco")

    print("--- Demonstração de POO ---")
    
    # Testando Herança e Polimorfismo
    print(meu_dog.descrever())
    fazer_animal_falar(meu_dog)
    
    print("\n" + meu_cat.descrever())
    fazer_animal_falar(meu_cat)

    # Testando Encapsulamento
    print(f"\nHumor inicial do gato: {meu_cat.get_humor()}")
    meu_cat.set_humor("agitado")
    print(f"Novo humor do gato: {meu_cat.get_humor()}")

    # Tentativa de acesso direto ao atributo privado (causaria erro se não tratado)
    try:
        print(meu_cat.__humor)
    except AttributeError:
        print("\nNão é possível acessar '__humor' diretamente devido ao encapsulamento.")

if __name__ == "__main__":
    main()
