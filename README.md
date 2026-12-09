# Criptografia RSA — Python + Tkinter

Projeto da faculdade (Faculdade Vanguarda): um aplicativo de criptografia RSA
com interface gráfica, feito para demonstrar na prática como o RSA funciona —
geração de chaves, cifra e decifra.

## O que faz

- Gera um par de chaves RSA a cada abertura do programa.
- Criptografa texto caractere a caractere e exibe o resultado como números
  separados por vírgula.
- Descriptografa o texto criptografado com a chave privada da sessão.
- Interface com abas de criptografar/descriptografar, botões de copiar e colar
  e exibição da chave pública.

## Como rodar

```bash
python criptografia_rsa.py
```

Requer apenas Python 3 com `tkinter` (já vem na instalação padrão na maioria
dos sistemas). O arquivo `logo.png` é opcional: sem ele, a tela inicial mostra
o nome da faculdade em texto.

## Como funciona

1. Dois primos `p` e `q` são sorteados entre 100 e 300.
2. `n = p * q` e `phi = (p - 1) * (q - 1)`.
3. O expoente público `e` começa em 65537 e é ajustado até ser coprimo com `phi`.
4. O expoente privado `d` é o inverso modular de `e` em relação a `phi`.
5. Cada caractere `c` é cifrado como `pow(ord(c), e, n)` e decifrado como
   `chr(pow(num, d, n))`.

## Limitações conhecidas

Este é um projeto didático, não uma implementação segura para uso real:

- **Primos minúsculos** (100–300): o `n` tem no máximo 5 dígitos e pode ser
  fatorado trivialmente.
- **Sem padding**: a cifra é determinística e caractere a caractere.
- **Chaves efêmeras**: as chaves são geradas a cada abertura e nunca salvas —
  fechou o programa, os textos cifrados antes não podem mais ser decifrados.
- **Emoji e caracteres altos quebram**: qualquer caractere com código maior que
  `n` decifra para outro caractere errado.
