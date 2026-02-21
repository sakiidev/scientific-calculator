#!/usr/bin/env python3
import math
import sys

class ScientificCalculator:
    def __init__(self):
        self.history = []
        self.memory = 0
        self.angle_mode = 'rad'  # rad ou deg
    
    def clear_screen(self):
        print("\n" * 2)
    
    def to_radians(self, angle):
        if self.angle_mode == 'deg':
            return math.radians(angle)
        return angle
    
    def to_degrees(self, angle):
        if self.angle_mode == 'rad':
            return math.degrees(angle)
        return angle
    
    def add_to_history(self, expression, result):
        self.history.append(f"{expression} = {result}")
        if len(self.history) > 10:
            self.history.pop(0)
    
    def show_history(self):
        if not self.history:
            print("📜 Histórico vazio")
        else:
            print("\n📜 HISTÓRICO:")
            for i, item in enumerate(self.history, 1):
                print(f"  {i}. {item}")
    
    def basic_operations(self):
        print("\n🔢 OPERAÇÕES BÁSICAS")
        print("1. Adição (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (×)")
        print("4. Divisão (÷)")
        print("5. Potência (^)")
        print("6. Raiz quadrada (√)")
        print("7. Porcentagem (%)")
        
        try:
            choice = input("\nEscolha: ")
            
            if choice == '1':
                a = float(input("Primeiro número: "))
                b = float(input("Segundo número: "))
                result = a + b
                print(f"\n✅ {a} + {b} = {result}")
                self.add_to_history(f"{a} + {b}", result)
            
            elif choice == '2':
                a = float(input("Primeiro número: "))
                b = float(input("Segundo número: "))
                result = a - b
                print(f"\n✅ {a} - {b} = {result}")
                self.add_to_history(f"{a} - {b}", result)
            
            elif choice == '3':
                a = float(input("Primeiro número: "))
                b = float(input("Segundo número: "))
                result = a * b
                print(f"\n✅ {a} × {b} = {result}")
                self.add_to_history(f"{a} × {b}", result)
            
            elif choice == '4':
                a = float(input("Primeiro número: "))
                b = float(input("Segundo número: "))
                if b == 0:
                    print("❌ Erro: Divisão por zero!")
                else:
                    result = a / b
                    print(f"\n✅ {a} ÷ {b} = {result}")
                    self.add_to_history(f"{a} ÷ {b}", result)
            
            elif choice == '5':
                a = float(input("Base: "))
                b = float(input("Expoente: "))
                result = a ** b
                print(f"\n✅ {a} ^ {b} = {result}")
                self.add_to_history(f"{a} ^ {b}", result)
            
            elif choice == '6':
                a = float(input("Número: "))
                if a < 0:
                    print("❌ Erro: Raiz quadrada de número negativo!")
                else:
                    result = math.sqrt(a)
                    print(f"\n✅ √{a} = {result}")
                    self.add_to_history(f"√{a}", result)
            
            elif choice == '7':
                a = float(input("Valor: "))
                b = float(input("Porcentagem: "))
                result = (a * b) / 100
                print(f"\n✅ {b}% de {a} = {result}")
                self.add_to_history(f"{b}% de {a}", result)
            
        except ValueError:
            print("❌ Erro: Digite números válidos!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def trigonometric_functions(self):
        print("\n📐 FUNÇÕES TRIGONOMÉTRICAS")
        print(f"Modo atual: {self.angle_mode.upper()}")
        print("1. Seno (sin)")
        print("2. Cosseno (cos)")
        print("3. Tangente (tan)")
        print("4. Seno inverso (arcsin)")
        print("5. Cosseno inverso (arccos)")
        print("6. Tangente inversa (arctan)")
        print("7. Mudar modo (rad/deg)")
        
        try:
            choice = input("\nEscolha: ")
            
            if choice == '7':
                self.angle_mode = 'deg' if self.angle_mode == 'rad' else 'rad'
                print(f"✅ Modo alterado para: {self.angle_mode.upper()}")
                return
            
            angle = float(input("Ângulo: "))
            rad_angle = self.to_radians(angle)
            
            if choice == '1':
                result = math.sin(rad_angle)
                print(f"\n✅ sin({angle}° if deg else rad) = {result}")
                self.add_to_history(f"sin({angle})", result)
            
            elif choice == '2':
                result = math.cos(rad_angle)
                print(f"\n✅ cos({angle}) = {result}")
                self.add_to_history(f"cos({angle})", result)
            
            elif choice == '3':
                result = math.tan(rad_angle)
                print(f"\n✅ tan({angle}) = {result}")
                self.add_to_history(f"tan({angle})", result)
            
            elif choice == '4':
                if -1 <= angle <= 1:
                    result = math.asin(angle)
                    if self.angle_mode == 'deg':
                        result = math.degrees(result)
                    print(f"\n✅ arcsin({angle}) = {result} {self.angle_mode}")
                    self.add_to_history(f"arcsin({angle})", result)
                else:
                    print("❌ Erro: arcsin apenas para valores entre -1 e 1")
            
            elif choice == '5':
                if -1 <= angle <= 1:
                    result = math.acos(angle)
                    if self.angle_mode == 'deg':
                        result = math.degrees(result)
                    print(f"\n✅ arccos({angle}) = {result} {self.angle_mode}")
                    self.add_to_history(f"arccos({angle})", result)
                else:
                    print("❌ Erro: arccos apenas para valores entre -1 e 1")
            
            elif choice == '6':
                result = math.atan(angle)
                if self.angle_mode == 'deg':
                    result = math.degrees(result)
                print(f"\n✅ arctan({angle}) = {result} {self.angle_mode}")
                self.add_to_history(f"arctan({angle})", result)
            
        except ValueError:
            print("❌ Erro: Digite números válidos!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def logarithmic_functions(self):
        print("\n📊 FUNÇÕES LOGARÍTMICAS")
        print("1. Logaritmo natural (ln)")
        print("2. Logaritmo base 10 (log10)")
        print("3. Logaritmo base 2 (log2)")
        print("4. Logaritmo personalizado (logₐb)")
        print("5. Exponencial (e^x)")
        print("6. 10^x")
        print("7. 2^x")
        
        try:
            choice = input("\nEscolha: ")
            
            if choice == '1':
                a = float(input("Número: "))
                if a <= 0:
                    print("❌ Erro: ln apenas para números positivos!")
                else:
                    result = math.log(a)
                    print(f"\n✅ ln({a}) = {result}")
                    self.add_to_history(f"ln({a})", result)
            
            elif choice == '2':
                a = float(input("Número: "))
                if a <= 0:
                    print("❌ Erro: log10 apenas para números positivos!")
                else:
                    result = math.log10(a)
                    print(f"\n✅ log10({a}) = {result}")
                    self.add_to_history(f"log10({a})", result)
            
            elif choice == '3':
                a = float(input("Número: "))
                if a <= 0:
                    print("❌ Erro: log2 apenas para números positivos!")
                else:
                    result = math.log2(a)
                    print(f"\n✅ log2({a}) = {result}")
                    self.add_to_history(f"log2({a})", result)
            
            elif choice == '4':
                a = float(input("Número (a): "))
                b = float(input("Base (b): "))
                if a <= 0 or b <= 0 or b == 1:
                    print("❌ Erro: Valores inválidos!")
                else:
                    result = math.log(a, b)
                    print(f"\n✅ log{b}({a}) = {result}")
                    self.add_to_history(f"log{b}({a})", result)
            
            elif choice == '5':
                a = float(input("Expoente: "))
                result = math.exp(a)
                print(f"\n✅ e^{a} = {result}")
                self.add_to_history(f"e^{a}", result)
            
            elif choice == '6':
                a = float(input("Expoente: "))
                result = 10 ** a
                print(f"\n✅ 10^{a} = {result}")
                self.add_to_history(f"10^{a}", result)
            
            elif choice == '7':
                a = float(input("Expoente: "))
                result = 2 ** a
                print(f"\n✅ 2^{a} = {result}")
                self.add_to_history(f"2^{a}", result)
            
        except ValueError:
            print("❌ Erro: Digite números válidos!")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    def memory_functions(self):
        print("\n💾 FUNÇÕES DE MEMÓRIA")
        print(f"Memória atual: {self.memory}")
        print("1. MS (Memory Store) - Guardar na memória")
        print("2. MR (Memory Recall) - Recuperar da memória")
        print("3. M+ (Memory Add) - Adicionar à memória")
        print("4. MC (Memory Clear) - Limpar memória")
        
        try:
            choice = input("\nEscolha: ")
            
            if choice == '1':
                value = float(input("Valor para guardar: "))
                self.memory = value
                print(f"✅ Valor {value} guardado na memória")
            
            elif choice == '2':
                print(f"✅ Memória: {self.memory}")
            
            elif choice == '3':
                value = float(input("Valor para adicionar: "))
                self.memory += value
                print(f"✅ Memória atualizada: {self.memory}")
            
            elif choice == '4':
                self.memory = 0
                print("✅ Memória limpa")
            
        except ValueError:
            print("❌ Erro: Digite números válidos!")
    
    def constants(self):
        print("\n🔢 CONSTANTES MATEMÁTICAS")
        print("1. π (pi)")
        print("2. e (número de Euler)")
        print("3. τ (tau = 2π)")
        print("4. φ (phi - razão áurea)")
        
        choice = input("\nEscolha: ")
        
        if choice == '1':
            print(f"\n✅ π = {math.pi}")
            self.add_to_history("π", math.pi)
        elif choice == '2':
            print(f"\n✅ e = {math.e}")
            self.add_to_history("e", math.e)
        elif choice == '3':
            print(f"\n✅ τ = {2 * math.pi}")
            self.add_to_history("τ", 2 * math.pi)
        elif choice == '4':
            phi = (1 + math.sqrt(5)) / 2
            print(f"\n✅ φ = {phi}")
            self.add_to_history("φ", phi)
    
    def run(self):
        while True:
            self.clear_screen()
            print("\n" + "╔" + "═"*50 + "╗")
            print("║" + " "*15 + "CALCULADORA CIENTÍFICA" + " "*15 + "║")
            print("╚" + "═"*50 + "╝")
            
            print("\n📌 MENU PRINCIPAL:")
            print("1. 🔢 Operações Básicas")
            print("2. 📐 Funções Trigonométricas")
            print("3. 📊 Funções Logarítmicas")
            print("4. 💾 Funções de Memória")
            print("5. 🔢 Constantes")
            print("6. 📜 Histórico")
            print("7. 🚪 Sair")
            
            choice = input("\nEscolha: ")
            
            if choice == '1':
                self.basic_operations()
            elif choice == '2':
                self.trigonometric_functions()
            elif choice == '3':
                self.logarithmic_functions()
            elif choice == '4':
                self.memory_functions()
            elif choice == '5':
                self.constants()
            elif choice == '6':
                self.show_history()
            elif choice == '7':
                print("\n👋 Até logo!")
                break
            else:
                print("❌ Opção inválida!")
            
            input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    calc = ScientificCalculator()
    calc.run()
