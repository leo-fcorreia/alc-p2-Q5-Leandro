# Prova 2 - Algebra Linear Computacional
# 5ª Questão - Imagem espelhada de um vetor n-dimensional

## Enunciado

Implemente uma função em Python chamada `imagem_espelhada()` que retorne a imagem de um vetor *n*-dimensional, admitindo-se a existência de um “espelho” em um plano gerado por dois outros vetores (i.e., um plano qualquer que contenha a origem do sistema de coordenadas). A função deve receber como argumentos três vetores coluna de *n* dimensões. O primeiro argumento deverá ser o vetor a ser espelhado. Os outros dois argumentos deverão ser os vetores cujo espaço gerado será o plano em que se situa o espelho.

A Figura 1 mostra um exemplo em que $v'$ é a imagem espelhada de $v$.

![Figura 1 - Exemplo tridimensional](./figura1_enunciado.webp)
https://github.com/leo-fcorreia/alc-p2-Q5-Leandro/blob/main/exemplo.webp
## Solução

O espelho é o plano $P=\mathrm{span}(u,w)$, que passa pela origem. Seja $p$ a projeção ortogonal de $v$ sobre esse plano. Podemos decompor:

```math
v=p+(v-p).
```

A reflexão mantém a componente $p$, pertencente ao plano, e inverte a componente perpendicular $v-p$:

```math
v'=p-(v-p)=\boxed{2p-v}.
```

Nesta solução, calculamos a projeção usando uma base ortonormal formada por $e_1$ e $e_2$, obtida por Gram–Schmidt:

```math
e_1=\frac{u}{\lVert u\rVert},\qquad
w_\perp=w-\langle w,e_1\rangle e_1,\qquad
e_2=\frac{w_\perp}{\lVert w_\perp\rVert}.
```

Então:

```math
p=\langle v,e_1\rangle e_1+\langle v,e_2\rangle e_2.
```

Os geradores precisam ser linearmente independentes para definir um plano bidimensional. A função vale para $n\geq2$ e devolve um vetor coluna `(n, 1)`.

## Código Python

O arquivo [imagem_espelhada.py](imagem_espelhada.py) contém a função solicitada:

```python
imagem_espelhada(v, u, w)
```

Os três argumentos devem ser vetores coluna reais, finitos e de mesma dimensão. O código verifica essas condições e rejeita geradores numericamente dependentes antes de normalizar o segundo vetor da base.

Para reduzir problemas de escala, os geradores são divididos pela maior magnitude de suas componentes, o que preserva o plano. Uma segunda passagem de ortogonalização reduz resíduos de arredondamento. O teste de dependência usa tolerância relativa `1e-12`; geradores numericamente quase dependentes são rejeitados com `ValueError`.

O cálculo central permanece:

```python
p = np.sum(v * e1) * e1 + np.sum(v * e2) * e2
return 2 * p - v
```

O vetor retornado não é arredondado.

## Exemplo explicado passo a passo

Considere o seguinte exemplo numérico em $\mathbb{R}^3$:

```math
v=\begin{pmatrix}
2 \\
1 \\
3
\end{pmatrix},\qquad
u=\begin{pmatrix}
1 \\
0 \\
0
\end{pmatrix},\qquad
w=\begin{pmatrix}
1 \\
1 \\
0
\end{pmatrix}.
```

Os geradores formam o plano $z=0$, pois:

```math
a u+b w=\begin{pmatrix}
a+b \\
b \\
0
\end{pmatrix}.
```

Eles não são perpendiculares: $\langle u,w\rangle=1$. Aplicamos Gram–Schmidt para obter uma base ortonormal desse plano. Neste exemplo, as escalas dos dois geradores são 1, portanto o reescalonamento do código não modifica seus valores.

### 1. Primeiro vetor da base

```math
\lVert u\rVert=\sqrt{1^2+0^2+0^2}=1,
\qquad
e_1=\frac{u}{\lVert u\rVert}=\begin{pmatrix}
1 \\
0 \\
0
\end{pmatrix}.
```

### 2. Segundo vetor da base

Calculamos a componente de $w$ na direção de $e_1$:

```math
\langle w,e_1\rangle=1\cdot1+1\cdot0+0\cdot0=1.
```

Retirando essa componente:

```math
w_\perp
=\begin{pmatrix}
1 \\
1 \\
0
\end{pmatrix}
-1\begin{pmatrix}
1 \\
0 \\
0
\end{pmatrix}
=\begin{pmatrix}
0 \\
1 \\
0
\end{pmatrix}.
```

A segunda passagem do código subtrai zero neste exemplo, pois $\langle w_\perp,e_1\rangle=0$. Como $\lVert w_\perp\rVert=1$:

```math
e_2=\begin{pmatrix}
0 \\
1 \\
0
\end{pmatrix}.
```

### 3. Projeção no plano

```math
\langle v,e_1\rangle=2\cdot1+1\cdot0+3\cdot0=2,
```

```math
\langle v,e_2\rangle=2\cdot0+1\cdot1+3\cdot0=1.
```

Logo:

```math
p=2\begin{pmatrix}
1 \\
0 \\
0
\end{pmatrix}
+1\begin{pmatrix}
0 \\
1 \\
0
\end{pmatrix}
=\begin{pmatrix}
2 \\
1 \\
0
\end{pmatrix}.
```

### 4. Imagem espelhada

```math
v'=2p-v
=\begin{pmatrix}
4 \\
2 \\
0
\end{pmatrix}
-\begin{pmatrix}
2 \\
1 \\
3
\end{pmatrix}
=\boxed{\begin{pmatrix}
2 \\
1 \\
-3
\end{pmatrix}}.
```

A componente perpendicular muda de $(0,0,3)^T$ para $(0,0,-3)^T$, enquanto a projeção $p=(2,1,0)^T$ permanece a mesma.

![Ilustração do exemplo calculado](./exemplo.webp)

## Requisitos e execução

Para reproduzir o ambiente verificado:

- Python 3.11 ou superior.
- NumPy 2.3.5, especificado em `requirements.txt`.

Na pasta do projeto:

```bash
python -m pip install -r requirements.txt
python imagem_espelhada.py
```

Para usar a função em outro arquivo na mesma pasta:

```python
import numpy as np
from imagem_espelhada import imagem_espelhada

v = np.array([[2], [1], [3]])
u = np.array([[1], [0], [0]])
w = np.array([[1], [1], [0]])

resultado = imagem_espelhada(v, u, w)
print(resultado)
```

## Resultado esperado

Ao executar `imagem_espelhada.py`:

```text
v' =
[[ 2.]
 [ 1.]
 [-3.]]
```

