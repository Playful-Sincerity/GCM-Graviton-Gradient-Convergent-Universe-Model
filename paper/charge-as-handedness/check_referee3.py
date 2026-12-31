"""Checks of an outside reader's computable claims about the test flow of charge-as-handedness.tex, Eq. (1)."""
import sympy as sp

x, y, z, a, b, Q, R, A, B = sp.symbols("x y z a b Q R A B", real=True)
g = sp.exp(-(x**2 + y**2 + z**2) / 2)
vT = sp.Matrix([-y, x, 0]) * g
vP = sp.Matrix([x * z, y * z, 2 - x**2 - y**2]) * g
v = a * vT + b * vP
X = (x, y, z)


def curl(w):
    return sp.Matrix([sp.diff(w[2], y) - sp.diff(w[1], z), sp.diff(w[0], z) - sp.diff(w[2], x), sp.diff(w[1], x) - sp.diff(w[0], y)])


h = sp.factor(sp.simplify(v.dot(curl(v))))
print("1. helicity density:", h)
print("   at the origin:", h.subs({x: 0, y: 0, z: 0}), "; toroidal speed there:", list(vT.subs({x: 0, y: 0, z: 0})))
adv = sp.Matrix([sum(v[j] * sp.diff(v[i], X[j]) for j in range(3)) for i in range(3)])
c = curl(adv).applyfunc(lambda e: sp.factor(sp.simplify(e)))
print("2. curl of (v.grad)v, which is zero for a steady constant-density Euler flow:")
for name, e in zip("xyz", c):
    print("   ", name, ":", e)
Qp, Rp, Ap, Bp = sp.symbols("Q R A B", positive=True)
E = Ap * Qp * Rp + Bp * Qp**2 / Rp
R0 = sp.solve(sp.diff(E, Rp), Rp)[0]
Emin = sp.simplify(E.subs(Rp, R0))
print("3. if core cost goes as |Q| R and field cost as Q^2/R: least energy =", Emin)
print("   two halves far apart / one whole:", sp.simplify(2 * Emin.subs(Qp, Qp / 2) / Emin))
