# alc-p2-Q5-Leandro
Prova 2 - Algebra Linear Computacional - Questão 5

# Imagem espelhada de um vetor em um plano

Solução em Python da 5ª questão de Álgebra Linear Computacional: refletir um vetor de $\mathbb{R}^n$ no plano gerado por outros dois vetores, passando pela origem.

**O algoritmo original está matematicamente correto e os dois resultados apresentados estão corretos.** A versão revisada mantém Gram–Schmidt e a fórmula $v'=2p-v$, com melhorias na validação das entradas e na estabilidade numérica. O arquivo original foi preservado para comparação.

## Enunciado

### 5ª Questão (2,0pt)

(Para casa. Entrega até 23:59h)

Implemente uma função em Python chamada `imagem_espelhada()` que retorne a imagem de um vetor *n*-dimensional, admitindo-se a existência de um “espelho” em um plano gerado por dois outros vetores (i.e., um plano qualquer que contenha a origem do sistema de coordenadas). A função deve receber como argumentos três vetores coluna de *n* dimensões. O primeiro argumento deverá ser o vetor a ser espelhado. Os outros dois argumentos deverão ser os vetores cujo espaço gerado será o plano em que se situa o espelho.

A Figura 1 mostra um exemplo em que $v'$ é a imagem espelhada de $v$.

![Figura 1: Exemplo tri-dimensional — extraída da fotografia original](assets/figura_1_extraida.png)

**Legenda original:** Figura 1 : Exemplo tri-dimensional

[Texto em Markdown](docs/enunciado.md) · [Texto simples](docs/enunciado.txt) · [Fotografia original](assets/enunciado_original.webp)

## Como a solução funciona

O espelho é o plano $P=\operatorname{span}\{u,w\}$. Os geradores devem ser linearmente independentes para formar um plano bidimensional.

Podemos separar o vetor em duas partes:

$$
v=p+r,
\qquad p\in P,
\qquad r\in P^\perp.
$$

$p$ é a projeção ortogonal de $v$ no plano e $r=v-p$ é a componente perpendicular. Refletir o vetor mantém a parte no plano e troca o sinal da parte perpendicular:

$$
v'=p-r=p-(v-p)=2p-v.
$$

### 1. Construir uma base ortonormal do plano

Em aritmética exata, Gram–Schmidt calcula:

$$
e_1=\frac{u}{\|u\|},
\qquad
\widetilde w=w-\langle w,e_1\rangle e_1,
\qquad
e_2=\frac{\widetilde w}{\|\widetilde w\|}.
$$

Assim, $e_1$ e $e_2$ têm comprimento 1 e são perpendiculares. Essa base permite calcular a projeção com uma soma de produtos internos, mesmo que os geradores originais não sejam perpendiculares.

### 2. Projetar o vetor no plano

$$
p=\langle v,e_1\rangle e_1+\langle v,e_2\rangle e_2.
$$

### 3. Aplicar a reflexão

$$
\boxed{v'=2p-v}
$$

Na implementação revisada, os vetores são reescalados antes dos cálculos para reduzir riscos de overflow/underflow. Uma segunda passagem de ortogonalização melhora a precisão da base. Essas medidas preservam a transformação matemática.

## Conferência dos exemplos

### Exemplo 1 — plano xy

$$
v=\begin{pmatrix}1\\2\\3\end{pmatrix},\qquad
u=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad
w=\begin{pmatrix}0\\1\\0\end{pmatrix}.
$$

A projeção é $p=(1,2,0)^T$. Portanto:

$$
v'=2\begin{pmatrix}1\\2\\0\end{pmatrix}
-\begin{pmatrix}1\\2\\3\end{pmatrix}
=\begin{pmatrix}1\\2\\-3\end{pmatrix}.
$$

Somente a coordenada perpendicular ao plano, $z$, troca de sinal.

### Exemplo 2 — plano x = z

$$
v=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad
u=\begin{pmatrix}1\\0\\1\end{pmatrix},\qquad
w=\begin{pmatrix}1\\1\\1\end{pmatrix}.
$$

Os geradores formam o plano $x=z$, pois $a\,u+b\,w=(a+b,b,a+b)^T$. A projeção de $v$ é $p=(1/2,0,1/2)^T$, então:

$$
v'=2\begin{pmatrix}1/2\\0\\1/2\end{pmatrix}
-\begin{pmatrix}1\\0\\0\end{pmatrix}
=\begin{pmatrix}0\\0\\1\end{pmatrix}.
$$

O programa original produz:

```text
[[-2.22044605e-16]
 [ 4.44089210e-16]
 [ 1.00000000e+00]]
```

Os dois primeiros números são resíduos de arredondamento, compatíveis com zero na escala deste exemplo. Em `float64`, o espaçamento entre 1 e o próximo número maior representável é aproximadamente $2{,}22\times10^{-16}$; isso não é um limite universal para o erro de qualquer cálculo. Consulte a documentação de [`numpy.finfo`](https://numpy.org/doc/stable/reference/generated/numpy.finfo.html).

A verificação considera a precisão esperada e usa tolerâncias explícitas:

```python
np.allclose(resultado, [[0], [0], [1]], rtol=1e-12, atol=1e-12)
```

O valor esperado também tem formato `(3, 1)`, evitando comparações com formatos incompatíveis. A documentação de [`numpy.allclose`](https://numpy.org/doc/stable/reference/generated/numpy.allclose.html) explica as tolerâncias e o comportamento de broadcasting.

O vetor retornado pela função conserva a precisão calculada. Somente a impressão dos exemplos usa seis casas decimais.

## Requisitos e execução

Requisitos: **Python 3.11 ou superior** e **NumPy 2.3.5**, versão fixada em `requirements.txt` para reproduzir o ambiente da revisão. A execução foi validada com Python 3.12.16.

Na pasta do projeto, execute:

```bash
python -m pip install -r requirements.txt
python imagem_espelhada.py
```

Saída da versão revisada:

```text
Exemplo 1 — plano xy
v' =
[[1.000000]
 [2.000000]
 [-3.000000]]
Confere com o esperado: True

Exemplo 2 — plano x = z
v' =
[[0.000000]
 [0.000000]
 [1.000000]]
Confere com o esperado: True

Exemplo 3 — plano gerado pelos dois primeiros eixos de R^4
v' =
[[1.000000]
 [2.000000]
 [-3.000000]
 [-4.000000]]
Confere com o esperado: True
```

Para usar a função em outro arquivo:

```python
import numpy as np
from imagem_espelhada import imagem_espelhada

v = np.array([[1], [2], [3]])
u = np.array([[1], [0], [0]])
w = np.array([[0], [1], [0]])

resultado = imagem_espelhada(v, u, w)
print(resultado)
```

## Contrato da função e limites numéricos

| Item | Comportamento |
|---|---|
| Argumentos | `imagem_espelhada(v, u, w)`, nessa ordem |
| Valores | Reais e finitos |
| Formatos aceitos | Vetor coluna `(n, 1)`; lista ou array `(n,)` por conveniência |
| Saída | Array `float64` de formato `(n, 1)` |
| Dimensão | A mesma para os três vetores, com $n\geq2$ |
| Vetor a espelhar nulo | Permitido; devolve o vetor nulo |
| Geradores nulos ou dependentes | Rejeitados com `ValueError` |
| Matrizes gerais e vetores linha | Rejeitados com `ValueError` |
| `NaN`, infinito e complexos | Rejeitados com `ValueError` |
| Retorno | Sem arredondamento para apresentação |

Dois geradores independentes em $\mathbb{R}^2$ abrangem todo o espaço, então a reflexão é a identidade. Para $n>3$, o plano continua bidimensional: a fórmula inverte toda a componente no complemento ortogonal, mesmo quando esse complemento tem mais de uma dimensão.

A tolerância `1e-12` é aplicada ao componente perpendicular de um gerador unitário; em aritmética exata, seu comprimento corresponde ao seno do ângulo entre as direções. Geradores quase paralelos podem ser matematicamente independentes e ainda assim não definir um plano confiável na precisão usada. A função rejeita os casos abaixo desse limiar. A reortogonalização reduz erros do cálculo, mas não remove a sensibilidade de dados quase dependentes.

Os testes não constituem garantia de exatidão para toda entrada possível. Permanecem os limites de representação e condicionamento de ponto flutuante; caso o resultado ultrapasse a faixa representável, a função sinaliza `ValueError`.

## Validação

```bash
python -m unittest discover -s tests -v
```

**Resultado da revisão: 13 métodos de teste, todos aprovados, abrangendo 320 cenários.**

| Grupo | Cenários | O que verifica |
|---|---:|---|
| Casos aleatórios | 250 | Dimensões 2, 3, 4, 8 e 20; comparação com SVD independente |
| Escalas dos geradores | 25 | Invariância ao reescalar de $10^{-200}$ a $10^{200}$, incluindo sinais negativos |
| Entradas inválidas | 33 | Formatos, dimensões, números não finitos, complexos e geradores degenerados |
| Casos específicos | 12 | Exemplos originais, formato de saída, plano em 2D e 4D, vetor no plano/perpendicular/nulo e quase colinearidade resolúvel |

Cada caso aleatório também verifica conservação da norma, recuperação de $v$ após duas reflexões, ponto médio no plano, deslocamento perpendicular ao plano e invariância sob mudança de geradores.

A SVD é usada **apenas como referência nos testes**. A função da solução implementa Gram–Schmidt com produtos internos explícitos.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [imagem_espelhada.py](imagem_espelhada.py) | Implementação revisada e exemplos executáveis |
| [requirements.txt](requirements.txt) | Dependência utilizada na validação |
| [tests/test_imagem_espelhada.py](tests/test_imagem_espelhada.py) | Testes geométricos, numéricos e de entrada |
| [docs/enunciado.md](docs/enunciado.md) | Enunciado e figura em Markdown |
| [docs/enunciado.txt](docs/enunciado.txt) | Texto transcrito sem formatação |
| [docs/revisao.md](docs/revisao.md) | Parecer detalhado e justificativa dos ajustes |
| [assets/figura_1_extraida.png](assets/figura_1_extraida.png) | Figura e legenda extraídas da fotografia |
| [assets/enunciado_original.webp](assets/enunciado_original.webp) | Fotografia original fornecida |
| [original/imagem_espelhada_original.py](original/imagem_espelhada_original.py) | Código recebido, preservado sem alterações |
| [resultados/saida_original.txt](resultados/saida_original.txt) | Saída obtida ao executar o original |
| [resultados/saida_revisada.txt](resultados/saida_revisada.txt) | Saída obtida ao executar a revisão |
| [resultados/validacao.txt](resultados/validacao.txt) | Registro do ambiente e resultado da suíte |

Para colocar no GitHub, envie o **conteúdo desta pasta**, preservando as subpastas. Os links e a figura do README usam caminhos relativos. O projeto foi preparado para publicação; nenhuma publicação remota faz parte deste pacote.

## Fontes da revisão

- Enunciado, figura, código e captura de resultado fornecidos pelo autor da solicitação; o texto foi conferido com a fotografia.
- Derivação algébrica apresentada neste README e testes reproduzíveis incluídos no projeto.
- NumPy: [limites de ponto flutuante (`finfo`)](https://numpy.org/doc/stable/reference/generated/numpy.finfo.html) e [comparação por tolerância (`allclose`)](https://numpy.org/doc/stable/reference/generated/numpy.allclose.html), consultados em 03/12/2026.
