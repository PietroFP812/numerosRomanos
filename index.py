class Solution:
    def intToRoman(self, num: int) -> str:
        """
        Converte um número inteiro para numeral romano.
        
        Args:
            num: Número inteiro entre 1 e 3999
            
        Returns:
            String representando o numeral romano
        """
        value_symbols = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]
        
        result = ""
        
        for value, symbol in value_symbols:
            count = num // value
            result += symbol * count
            num %= value
            
            if num == 0:
                break
        
        return result


class RomanNumeralDemo:
    """Classe para demonstração e testes do conversor"""
    
    @staticmethod
    def demonstrate_conversion(num: int):
        """Demonstra a conversão passo a passo"""
        solution = Solution()
        roman = solution.intToRoman(num)
        
        print(f"{num} -> {roman}")
        
        RomanNumeralDemo._show_conversion_steps(num)
        print("-" * 40)
    
    @staticmethod
    def _show_conversion_steps(num: int):
        """Mostra os passos detalhados da conversão"""
        value_symbols = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        
        print("Passos da conversão:")
        result = ""
        remaining = num
        
        for value, symbol in value_symbols:
            count = remaining // value
            if count > 0:
                print(f"  {remaining} ÷ {value} = {count} -> adicionar {count}x'{symbol}'")
                
                result += symbol * count
                remaining %= value
                
                print(f"  Resultado parcial: {result}, Restante: {remaining}")


class RomanValidator:
    """Classe para validar numerais romanos"""
    
    @staticmethod
    def is_valid_roman(roman: str) -> bool:
        """
        Valida se uma string é um numeral romano válido
        
        Args:
            roman: String a ser validada
            
        Returns:
            True se for válido, False caso contrário
        """
        if not roman:
            return False
        
        char_values = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50,
            'C': 100, 'D': 500, 'M': 1000
        }
        
        prev = 0
        total = 0
        
        for char in reversed(roman):
            if char not in char_values:
                return False
            
            current = char_values[char]
            
            if current < prev:
                total -= current
            else:
                total += current
            
            prev = current
        
        return total > 0
    
    @staticmethod
    def roman_to_int(roman: str) -> int:
        """
        Converte numeral romano para inteiro (função bônus)
        
        Args:
            roman: String do numeral romano
            
        Returns:
            Valor inteiro correspondente
        """
        if not RomanValidator.is_valid_roman(roman):
            raise ValueError(f"'{roman}' não é um numeral romano válido")
        
        char_values = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50,
            'C': 100, 'D': 500, 'M': 1000
        }
        
        total = 0
        prev = 0
        
        for char in reversed(roman):
            current = char_values[char]
            if current < prev:
                total -= current
            else:
                total += current
            prev = current
        
        return total


def run_comprehensive_tests():
    """Executa testes abrangentes do conversor"""
    print("=== CONVERSOR DE NÚMEROS ROMANOS ===\n")
    
    test_cases = [3, 4, 9, 58, 1994, 27, 49, 444, 999, 3749]
    
    for num in test_cases:
        RomanNumeralDemo.demonstrate_conversion(num)
    
    print("\n=== CASOS ESPECIAIS (FORMAS SUBTRATIVAS) ===")
    special_cases = [4, 9, 40, 90, 400, 900]
    
    solution = Solution()
    for num in special_cases:
        roman = solution.intToRoman(num)
        print(f"{num} (forma subtrativa) -> {roman}")
    
    print("\n=== TESTE DE VALIDAÇÃO ===")
    test_romans = ["IV", "IX", "MCMXC", "MMCD", "INVALID", "IIII"]
    
    for roman in test_romans:
        is_valid = RomanValidator.is_valid_roman(roman)
        status = "✓ Válido" if is_valid else "✗ Inválido"
        print(f"{roman:<8} -> {status}")
    
    print("\n=== TESTE BIDIRECIONAL ===")
    test_numbers = [1, 5, 10, 27, 444, 1994, 3999]
    
    for num in test_numbers:
        roman = solution.intToRoman(num)
        back_to_int = RomanValidator.roman_to_int(roman)
        status = "✓" if num == back_to_int else "✗"
        print(f"{num} -> {roman} -> {back_to_int} {status}")


class SolutionOptimized:
    def __init__(self):
        """Inicializa com mapeamento pré-definido"""
        self.value_symbols = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
    
    def intToRoman(self, num: int) -> str:
        """Versão otimizada com validação de entrada"""
        if not (1 <= num <= 3999):
            raise ValueError("Número deve estar entre 1 e 3999")
        
        result = []
        
        for value, symbol in self.value_symbols:
            count, num = divmod(num, value)
            result.append(symbol * count)
            
            if num == 0:
                break
        
        return ''.join(result)


if __name__ == "__main__":
    run_comprehensive_tests()
    
    print("\n=== EXEMPLO DE USO ===")
    solution = Solution()
    
    examples = [1776, 2024, 3999, 1]
    for num in examples:
        print(f"intToRoman({num}) = '{solution.intToRoman(num)}'")