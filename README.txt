Este projeto implementa um sistema simples de criptografia e descriptografia baseado na Cifra de César, uma técnica clássica que desloca as letras do alfabeto em um número fixo de posições.
No código, cada letra é deslocada 4 posições para gerar o texto criptografado.
O programa oferece três opções ao usuário: Criptografar um texto, Descriptografar um texto e Sair.
Ele utiliza um menu interativo no terminal, permitindo que o usuário insira qualquer texto para que seja convertido em sua versão criptografada ou restaurado para sua forma original.

A função encrypt() aplica a Cifra de César da seguinte forma: desloca cada letra 4 posições para frente no alfabeto, mantém espaços inalterados, Funciona com letras maiúsculas e minúsculas e após ultrapassar o final do alfabeto, 
o processo volta para o início (ex: z → d).
Exemplo:
Entrada: ola mundo
Saída: spe qyrhs

A função decrypt() realiza o processo inverso: Desloca cada letra 4 posições para trás e reconstrói o texto original a partir da mensagem criptografada.

A tecnologias utilizada foi Python 3 e funções nativas: ord(), chr(), .isupper(), laços for, operadores matemáticos e condicionais.
