'''Desenvolva um codificador e decodificaor para código Morse. São duas partes: (i) encoder: receba uma frase escrita em texto
comum, converta cada letra para seu equivalente em código Morse, utilizando um dicionário de mapeamento. Separe cada símbolo
Morse por espaço e cada palavra por barra /. (ii) decoder: faça o processo inverso: receba uma sequência em Morse e converta
para texto. Para isso, crie o dicionário reverso programaticamente a partir do primeiro dicionário (invertendo as chaves e valores).
Observação: história e código em https://en.wikipedia.org/wiki/Morse_code''' 

morse_para_texto = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',   'E': '.',
    'F': '..-.',  'G': '--.',   'H': '....',  'I': '..',    'J': '.---',
    'K': '-.-',   'L': '.-..',  'M': '--',    'N': '-.',    'O': '---',
    'P': '.--.',  'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',  'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.'
}

texto_para_morse = {}
for letra, codigo in morse_para_texto.items():
    texto_para_morse[codigo] = letra


def codificar(frase):
    frase = frase.upper()  
    palavras = frase.split(" ")  
    frase_codificada = []

    for palavra in palavras:
        letras_codificadas = []
        for letra in palavra:
            codigo = morse_para_texto.get(letra, "?")
            letras_codificadas.append(codigo)

        palavra_em_morse = " ".join(letras_codificadas)
        frase_codificada.append(palavra_em_morse)

    return " / ".join(frase_codificada)


def decodificar(mensagem_morse):
    mensagem_morse = mensagem_morse.strip()
    if not mensagem_morse:
        return ""

    palavras_morse = mensagem_morse.split("/")  
    frase_decodificada = []

    for palavra in palavras_morse:
        codigos_letras = palavra.strip().split(" ")
        letras = []

        for codigo in codigos_letras:
            if codigo:
                letra = texto_para_morse.get(codigo, "?")
                letras.append(letra)

        frase_decodificada.append("".join(letras))

    return " ".join(frase_decodificada)


texto_inicial = input("Digite o texto a ser codificado: ")
codigo_resultado = codificar(texto_inicial)
texto_final = decodificar(codigo_resultado)

print("Original:   ", texto_inicial)
print("Codificado: ", codigo_resultado)
print("Decodificado:", texto_final)
