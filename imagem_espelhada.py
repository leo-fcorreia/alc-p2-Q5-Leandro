"""Reflexão de um vetor de R^n no plano gerado por dois vetores."""

import numpy as np


def imagem_espelhada(v, u, w):
    """Retorna v refletido no plano span{u, w}, que passa pela origem.

    v, u e w devem ser vetores coluna reais (n, 1), com n >= 2.
    u e w devem ser linearmente independentes.
    O retorno é um vetor coluna (n, 1), sem arredondamento.
    """
    vetores = [np.asarray(x) for x in (v, u, w)]
    if any(np.iscomplexobj(x) for x in vetores):
        raise ValueError("Os vetores devem conter números reais.")
    v, u, w = [x.astype(float) for x in vetores]

    if any(x.ndim != 2 or x.shape[1] != 1 for x in (v, u, w)):
        raise ValueError("Os argumentos devem ser vetores coluna (n, 1).")
    if v.shape != u.shape or v.shape != w.shape or v.shape[0] < 2:
        raise ValueError("Os três vetores devem ter a mesma dimensão n >= 2.")
    if not all(np.isfinite(x).all() for x in (v, u, w)):
        raise ValueError("Os vetores devem conter somente valores finitos.")

    # Reescalar os geradores não altera o plano e evita normas extremas.
    escala_u = np.max(np.abs(u))
    escala_w = np.max(np.abs(w))
    if escala_u == 0 or escala_w == 0:
        raise ValueError("Os geradores do plano não podem ser nulos.")
    u = u / escala_u
    w = w / escala_w

    # 1) Gram-Schmidt: base ortonormal {e1, e2} do plano.
    e1 = u / np.sqrt(np.sum(u * u))
    w_perp = w - np.sum(w * e1) * e1
    # Segunda passagem para reduzir resíduos de arredondamento.
    w_perp = w_perp - np.sum(w_perp * e1) * e1

    norma_w_perp = np.sqrt(np.sum(w_perp * w_perp))
    if norma_w_perp <= 1e-12 * np.sqrt(np.sum(w * w)):
        raise ValueError("Os geradores são dependentes ou numericamente quase dependentes.")
    e2 = w_perp / norma_w_perp

    # 2) Projeção ortogonal de v no plano.
    p = np.sum(v * e1) * e1 + np.sum(v * e2) * e2

    # 3) Reflexão: mantém a parte no plano e inverte a perpendicular.
    return 2 * p - v


if __name__ == "__main__":
    # Espelho no plano z = 0; os geradores não são perpendiculares.
    v = np.array([[2], [1], [3]])
    u = np.array([[1], [0], [0]])
    w = np.array([[1], [1], [0]])

    print("v' =")
    print(imagem_espelhada(v, u, w))
