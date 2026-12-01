# -*- encoding: utf-8 -*-


def read_instance(fp):
    """ Read an airland from the specified filename.

    >>> fp = open('instances/airland1.txt')
    >>> p, f, a, e, l, t, s, g, h = read_instance(fp)

    Return values:
      - p (int): Number of planes.
      - f (int): Free time.
      - a (list): Appearence time of planes.
      - e (list): Earlieast landing time.
      - l (list): Latest landing time.
      - t (list): Target landing time.
      - s (list x list): Separation times.
      - g (list): Penalty cost per unit of time for landing before target.
      - h (list): Penalty cost per unit of time for landing after target.

    """
    data = fp.read()
    data = iter(data.split())
    P = int(next(data))
    F = int(next(data))  # Freeze time
    A, E, L, T = [], [], [], []
    G, H = [], []
    D = [A, E, T, L, G, H]  # References
    S = []
    for _ in range(P):
        for d in D[:4]:
            d.append(int(next(data)))
        for d in D[4:]:
            d.append(float(next(data)))
        S.append([])
        for _ in range(P):
            S[-1].append(int(next(data)))
    return P, F, A, E, L, T, S, G, H


def read_scenarios(fp):
    """ Read a scenario file.

    >>> fp = open('scenarios/airland1_1.txt')
    >>> N, p, e, l, t = read_scenarios(fp, p)

   Return values:
      - N (int): Number of planes.
      - p (list): Probability of each scenario.
      - e (list[N] x list[S]): Earlieast landing time.
      - l (list[N] x list[S]): Latest landing time.
      - t (list[N] x list[S]): Target landing time.

    Note: The base scenario is not stored in this file, its probability
    must be recomputed after.
    """
    data = fp.read()
    data = iter(data.split())
    N = int(next(data))
    S = int(next(data))
    P = [float(next(data)) for _ in range(S)]
    E, T, L = [], [], []
    for _ in range(N):
        s = [[], [], []]
        for _ in range(S):
            for k in s:
                k.append(int(next(data)))
        E.append(s[0])
        T.append(s[1])
        L.append(s[2])

    return N, P, E, T, L
