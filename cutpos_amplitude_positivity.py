import math, random
try:
    import numpy as np
    HAVE_NP = True
except Exception:
    HAVE_NP = False
from z4core import d4, chi, fourier, inv_fourier, conv, tilde, Checks

chk = Checks("cutpos_amplitude_positivity: the full Z4 amplitude is positive-definite")

print("=== 1. FULL amplitude a(h)=e^{-beta d(h)/2} i^h : positive-definite? ===")
random.seed(0)  # reproducible random-beta scan
worst = 1e9
for _ in range(3000):
    beta = 10**random.uniform(-3, 2)
    y = math.exp(-beta/2)
    a = [(y**d4(h))*(1j**h) for h in range(4)]
    for k,c in enumerate(fourier(a)):
        assert abs(c.imag) < 1e-9
        worst = min(worst, c.real)
print(f"3000 random beta in [1e-3,1e2]: min Fourier coeff = {worst:.4e}  (claim: >= 0)")
chk.greater("full amplitude positive-definite (3000 random beta)", worst, -1e-9, detail=f"min coeff={worst:.2e}")

beta=1.0; y=math.exp(-beta/2)
a=[(y**d4(h))*(1j**h) for h in range(4)]
ah=[c.real for c in fourier(a)]
pred=[1-y*y,(1+y)**2,1-y*y,(1-y)**2]
print("beta=1: a_hat      =", ["%.6f"%v for v in ah])
print("        predicted  =", ["%.6f"%v for v in pred], " (1-y^2,(1+y)^2,1-y^2,(1-y)^2)")
chk.zero("closed-form a_hat matches prediction", max(abs(ah[k]-pred[k]) for k in range(4)), tol=1e-12)

print("\n=== 2. Dual-shift identity: a_hat(k) = w_hat_{beta/2}(k-1) ===")
w_half=[y**d4(h) for h in range(4)]
wh=[c.real for c in fourier(w_half)]
shift_ok = all(abs(ah[k]-wh[(k-1)%4])<1e-9 for k in range(4))
print("w_hat_{beta/2}     =", ["%.6f"%v for v in wh])
print("shift holds:", shift_ok)
chk.is_true("dual-shift identity a_hat(k)=w_hat_{b/2}(k-1)", shift_ok)

print("\n=== 3. Boltzmann weight = EXACT heat kernel on C4 ===")
lam=[0.0,2.0,4.0,2.0]; heat_err=0.0
for beta in [0.3,1.0,2.7]:
    x=math.exp(-beta)
    w=[x**d4(h) for h in range(4)]
    whf=[c.real for c in fourier(w)]
    r=(1-x)/(1+x); t=-0.5*math.log(r)
    predk=[(1+x)**2*math.exp(-t*lam[k]) for k in range(4)]
    err=max(abs(whf[k]-predk[k]) for k in range(4)); heat_err=max(heat_err,err)
    print(f"beta={beta}: t(beta)={t:.5f}; w_hat vs (1+x)^2 e^(-t*lam): max err={err:.2e}")
print(f"self-dual point: x*=sqrt(2)-1, beta* = ln(1+sqrt(2)) = {math.log(1+math.sqrt(2)):.6f}")
chk.zero("Cayley Boltzmann weight == heat kernel on C4", heat_err, tol=1e-9)

print("\n=== 4. Half-face amplitude m: m * m~ = a ===")
mh=[math.sqrt(v) for v in ah]
m=inv_fourier([complex(v) for v in mh])
err=max(abs(conv(m,tilde(m))[h]-a[h]) for h in range(4))
jherm = all(abs(m[(-h)%4]-m[h].conjugate())<1e-12 for h in range(4))
print("m(beta=1) =", ["%.5f%+.5fi"%(v.real,v.imag) for v in m])
print(f"||m*m~ - a||_max = {err:.2e};  J-Hermitian m(-h)=conj(m(h)):", jherm)
chk.zero("convolution square root m * m~ = a", err, tol=1e-9)
chk.is_true("square root m is J-Hermitian", jherm)

print("\n=== 5. Transfer kernel: J necessary & sufficient (single straddling face) ===")
K1=[[a[(u-d)%4] for d in range(4)] for u in range(4)]   # with J on one side
K2=[[a[(u+d)%4] for d in range(4)] for u in range(4)]   # without J
h1=max(abs(K1[i][j]-K1[j][i].conjugate()) for i in range(4) for j in range(4))
h2=max(abs(K2[i][j]-K2[j][i].conjugate()) for i in range(4) for j in range(4))
print(f"with J:    Hermitian dev = {h1:.1e}; circulant => eigenvalues = a_hat >= 0")
print(f"without J: Hermitian dev = {h2:.3f}   (not even Hermitian -> no positivity)")
chk.zero("transfer kernel Hermitian WITH J", h1, tol=1e-9)
chk.greater("transfer kernel NOT Hermitian without J", h2, 0.1, detail=f"{h2:.3f}")
if HAVE_NP:
    ev1=np.linalg.eigvalsh(np.array(K1,dtype=complex))
    Kp=np.array([[K1[i][j]**2 for j in range(4)] for i in range(4)],dtype=complex)
    ev2=np.linalg.eigvalsh(Kp)
    print("eigs(K1) =", np.round(ev1,5), "| eigs(2-face Hadamard) =", np.round(ev2,5))

print("\n=== 6. KILLED ROUTE: Gray-code Ising^2 fails on 3-edge holonomies ===")
gray={0:(1,1),1:(1,-1),2:(-1,-1),3:(-1,1)}
n=(1,1,2); h=sum(n)%4
s=1;t_=1
for v in n: s*=gray[v][0]; t_*=gray[v][1]
ising_val = (1-s)//2+(1-t_)//2
print(f"edges {n}: d(sum mod 4) = {d4(h)}, Ising^2 formula gives {ising_val}  -> FAILS (Gray not a homomorphism)")
chk.is_true("Gray-code Ising^2 route fails (not a homomorphism)", ising_val != d4(h))

chk.finish()
