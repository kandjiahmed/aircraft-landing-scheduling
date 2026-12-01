# -*- encoding: utf-8 -*-


def verify(t, y, E, T, L, S, G, H, s=None):
    """ Verify a solution.
    Params:
      - t: Landing times.
      - y: Runway affectations for planes.
      - E, T, L: Earliest / Target / Latest landing times.
      - S: Delay between planes.
      - G, H: Penalty cost for landing before/after target.
      - s: Scenario (None if not applicable).

    Return:
      - (False, X) if the verification failed, X contains information.
      - (True, O) if the verification succeed, O contains objective.
    """

    # Small helper function used to retrieve data from array or matrix
    # depending on scenario.
    def u(x, i):
        if s is None:
            return x[i]
        try:
            return x[i][s]
        except:
            return x[i]

    # Check that landing time is within required window.
    p = len(t)
    for i in range(p):
        if not (u(E, i) <= u(t, i) <= u(L, i)):
            return (False, 'Plane {} landing at {} outside its '
                           'time window [{}, {}].'.format(i, u(t, i), u(E, i), u(L, i)))

    # Check delay for plane landing on the smal runway.
    for i in range(p):
        for j in range(i + 1, p):
            if y[i] == y[j]:  # Same runway
                if u(t, i) <= u(t, j) and not (u(t, i) + S[i][j] <= u(t, j)):
                    return (False, 'Delay between plane {} and {} not valid.'.format(i, j))
                if u(t, j) <= u(t, i) and not (u(t, j) + S[j][i] <= u(t, i)):
                    return (False, 'Delay between plane {} and {} not valid.'.format(j, i))

    # Compute objective value.
    obj = 0
    for i in range(p):
        diff = u(t, i) - u(T, i)
        print('i='+str(i)+' diff='+str(diff))
        obj += u(H, i) * max(diff, 0) - min(diff, 0) * u(G, i)

    return (True, obj)
