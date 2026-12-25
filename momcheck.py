"""Compare the Cauchy change of variables with the recursive-tree moments.
Run with Python 3 and mpmath. Finite-order checks, not an existence proof.
"""
import mpmath as mp

mp.mp.dps = 100
N = 16

def coefficients(alpha, r):
    alpha, r = mp.mpf(alpha), mp.mpf(r)
    a = alpha*r
    assert a > mp.mpf("0.5")
    delta, q = (1-alpha)/a, 1/r
    # Use positive powers corresponding to a formal moment generating function.
    target = [mp.gamma(1+2*a*n)/(2**n*mp.factorial(n)) for n in range(N+1)]
    def mul(A,B):
        return [sum(A[i]*B[n-i] for i in range(n+1)) for n in range(N+1)]
    def power(A,k):
        assert A[0] == 1
        B = [mp.mpf(1)]
        for n in range(1,N+1):
            B.append(sum(A[i]*B[n-i]*(i*(k+1)-n) for i in range(1,n+1))/n)
        return B
    D = [mp.mpf(1)]
    for n in range(1,N+1):
        D.append(delta*sum(D[n-i]*target[i] for i in range(1,n+1))/(2*n))
    B = [q*D[n]/(q-2*n) for n in range(N+1)]
    K = mul(D,power(B,-1))
    H = []
    remaining = target[:]
    for n in range(N+1):
        H.append(remaining[n])
        term = mul(K,power(B,-2*r*n))
        for j in range(n,N+1):
            remaining[j] -= H[n]*term[j-n]
    def d(j):
        return r if j%2 else mp.mpf(1)
    m = [mp.mpf(1), mp.mpf(1)]
    for j in range(2,2*N+1):
        m.append(sum(d(i)*m[i]*m[j-i] for i in range(1,j))/(r*j-d(j)))
    mu = [mp.mpf(0)]*(2*N+1)
    mu[::2] = [H[n]/m[2*n] for n in range(N+1)]
    def mean(poly):
        return sum(b*mu[i] for i,b in enumerate(poly))
    def transition(poly):
        P=[alpha*d(i)*b for i,b in enumerate(poly)]
        P[0]+=(1-alpha)*mean(poly)
        return P
    # Solve the conditional recursive-tree moment equation in polynomials x.
    tree = [[mp.mpf(1)],[mp.mpf(0),mp.mpf(1)]]
    errors=[]
    for j in range(2,2*N+1):
        rhs=[mp.mpf(0)]*(j+1)
        for l in range(1,j):
            U=tree[l]
            V=transition(tree[j-l])
            for i,b in enumerate(U):
                for k,c in enumerate(V):
                    rhs[i+k]+=b*c
        poly=[b/(a*j-alpha*d(i)) for i,b in enumerate(rhs)]
        poly[0]+=(1-alpha)*mean(poly)/(a*j-1)
        tree.append(poly)
        expected=target[j//2] if j%2==0 else mp.mpf(0)
        errors.append(abs(mean(poly)-expected)/(1+abs(expected)))
    assert max(errors)<mp.mpf("1e-70")
    for shift in (0,1):
        size=(N-shift)//2+1
        mp.cholesky(mp.matrix([[mu[2*(i+j+shift)] for j in range(size)] for i in range(size)]))
    print("alpha =",alpha,"r =",r,"max relative residual =",mp.nstr(max(errors),4),
          "innovation variance =",mp.nstr(mu[2],10))

if __name__=="__main__":
    for parameters in [("1","1"),("1",".98"),(".98","1"),(".97",".96"),(".92",".93")]:
        coefficients(*parameters)
