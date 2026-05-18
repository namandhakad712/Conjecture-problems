# BEAL'S CONJECTURE — ONE-SHOT COMMAND DOSSIER

## THE PROBLEM

**Statement:** If A^x + B^y = C^z, where A, B, C, x, y, z are positive integers and x, y, z > 2, then A, B, and C must have a common prime factor.

**Equivalently:** The equation A^x + B^y = C^z has no solutions in positive integers with x,y,z > 2 and gcd(A,B,C) = 1.

**Prize:** US $1,000,000 (held by American Mathematical Society; awarded for peer-reviewed proof or counterexample published in respected mathematics journal)

**Status:** Unsolved (as of May 2026). No counterexample known. Strongly believed true by number theorists.

**Formulated by:** Andrew Beal (1993), a banker/amateur mathematician, while investigating generalizations of Fermat's Last Theorem. Also called Tijdeman-Zagier conjecture, or Mauldin conjecture.

**Prize conditions:** Proof must be published in a refereed mathematics publication. Beal Prize Committee (appointed by AMS President) decides.

**Official site:** https://www.ams.org/profession/prizes-awards/ams-supported/beal-prize

---

## WHY THIS PROBLEM IS PARTICULARLY SUITED FOR AI ATTACK

1. **Strong analog to Fermat's Last Theorem (solved):** FLT is the subcase x=y=z. Wiles proved FLT via modularity of semistable elliptic curves. The same modular method can be extended to the generalized Fermat equation A^x + B^y = C^z with different exponents. There is a clear, systematic, known approach to follow.

2. **Darmon–Granville theorem (1995) is key:** For any fixed triple of exponents (x,y,z), there are at most finitely many coprime solutions (A,B,C). This means one can attack case by case, and each case is a finite problem.

3. **Massive partial results exist:** Many exponent triples are already fully solved (see below). The remaining cases are well-defined and narrowing.

4. **The modular method is algorithmic:** Given a hypothetical solution, one constructs a Frey curve, computes its conductor, applies level lowering (Mazur's theorem / Ribet's theorem), and derives a contradiction by showing the resulting modular form cannot exist.

5. **The abc conjecture would imply Beal** (with at most finitely many counterexamples), but abc remains unproven. However, the modular approach does not rely on abc.

---

## CRITICAL THEORETICAL TOOLS

### 1. The Frey Curve Construction (Hellegouarch–Frey)

Given a hypothetical primitive solution (A,B,C) to A^x + B^y = C^z with gcd(A,B,C)=1, construct an elliptic curve:

```
E : Y^2 = X(X - A^x)(X + B^y)
```

or more generally:

For the equation A^p + B^q = C^r, define E as:

```
Y^2 = X(X - A^p)(X + B^q)
```

**Key invariant:** The minimal discriminant Δ and conductor N of E carry the exponent information. For the Beal case (all exponents > 2), the curve is typically semistable, and its conductor is a product of small primes.

### 2. The Modularity Theorem (formerly Taniyama–Shimura–Weil)

**Theorem (Wiles–Taylor, Breuil–Conrad–Diamond–Taylor, 2001):** Every elliptic curve over Q is modular.

This means for our Frey curve E, there exists a normalized newform f of weight 2 and level N such that the Galois representations attached to E and f are isomorphic.

### 3. Level Lowering (Ribet's Theorem / Mazur's Principle)

Ribet's theorem (level lowering): If ρ is a modular Galois representation coming from a newform of level N, and ρ is finite at a prime ℓ, then ρ also arises from a newform of level N/ℓ (under certain conditions).

For the Frey curve from a Beal solution, the conductor N is typically divisible by primes dividing the product ABC. By studying the ramification of ρ at these primes, one can often show that ρ arises from a cusp form of much lower level — specifically level 2.

### 4. The Finite Search for Cusp Forms of Level 2

There are no non-zero cusp forms of weight 2 and level 2 (the space S_2(Γ_0(2)) is empty). Therefore, if one can lower the level to 2, the modular form cannot exist, so the original Frey curve cannot exist, so the Beal solution cannot exist. This is the contradiction at the heart of the modular method.

### 5. Darmon–Granville Theorem (1995)

**Theorem (Darmon–Granville, Bull. London Math. Soc. 1995):** For fixed positive integers (p,q,r) with 1/p + 1/q + 1/r < 1, the equation

```
A^p + B^q = C^r
```

has only finitely many solutions in coprime integers (A,B,C).

This has two implications:
- For the Beal conjecture, since p,q,r > 2 and all ≥ 3, we always have 1/p + 1/q + 1/r ≤ 1/3 + 1/3 + 1/3 = 1, and if any > 3 then sum < 1.
- The proof uses Faltings' theorem (Mordell's conjecture) and does not give an effective bound, but it tells us the search is not infinite.

---

## COMPLETE MAP OF KNOWN RESULTS (EXHAUSTIVE TABLE)

For each triple (x,y,z), solutions have been found or ruled out. Below is the complete known status.

### Case 1: All exponents equal (x = y = z = n ≥ 3)
**Status: COMPLETELY SOLVED** — Fermat's Last Theorem (Wiles 1994). No solutions with coprime A,B,C.

### Case 2: Exactly two exponents equal

#### Subcase: (n, n, 2) for n ≥ 4
**Status: SOLVED** (Darmon–Merel 1997). No primitive solutions. (n=3 also solved by Euler.)

#### Subcase: (n, n, 3) for n ≥ 3
**Status: SOLVED** (Lucas, Poonen, Darmon–Merel). No primitive solutions.

#### Subcase: (2n, 2n, 5) for n ≥ 2
**Status: SOLVED** (Bennett 2006). No primitive solutions.

#### Subcase: (2ℓ, 2m, n) for ℓ,m ≥ 5 primes, n = 3,5,7,11
**Status: SOLVED** (Anni–Siksek 2016). No primitive solutions.

#### Subcase: (2ℓ, 2m, 13) for ℓ,m ≥ 5 primes
**Status: SOLVED** (Billerey, Chen, Dembélé, Dieulefait, Freitas 2019). No primitive solutions.

#### Subcase: (3ℓ, 3m, n) for ℓ,m ≥ 2
**Status: SOLVED** (Kraus 1998). No primitive solutions.

### Case 3: Signature (2,3,n)

These are the best-known partially solved cases. All permutations considered.

#### (2,3,3):
Already covered by Darmon–Merel (n,n,3) above.

#### (2,3,4):
Covered by FLT (n,n,n) after noting 4=2², but the equation x² + y³ = z⁴ was explicitly solved.

#### (2,3,5):
Only non-Catalan solution is known: 3⁵ + 10² = 7³, which has an exponent 2 on the right, not applicable.

#### (2,3,7):
**Status: SOLVED** (Poonen–Schaefer–Stoll 2005). Only 4 non-Catalan solutions. None have all exponents > 2.

#### (2,3,8):
**Status: SOLVED** (Nils Bruin 2003). Only 2 non-Catalan solutions. None contradict Beal.

#### (2,3,9):
**Status: SOLVED** (Nils Bruin 2003). Only 1 non-Catalan solution.

#### (2,3,10):
**Status: SOLVED** (Zureick-Brown 2009). Only Catalan solution.

#### (2,3,11):
**Status: SOLVED** (Freitas–Naskręcki–Stoll 2020). Only Catalan solution.

#### (2,3,15):
**Status: SOLVED** (Siksek–Stoll 2013). Only Catalan solution.

### Case 4: Signature (2,4,n)

#### (2,4,4):
**Status: SOLVED** (Fermat + Euler). No solutions.

#### (2,4,5):
**Status: SOLVED** (Nils Bruin 2003). Only 2 non-Catalan solutions.

#### (2,4,n) for n ≥ 6:
**Status: SOLVED** (Bennett–Ellenberg–Ng 2009). No primitive solutions.

### Case 5: Signature (2,6,n)

#### (2,6,n) for n ≥ 3:
**Status: SOLVED** (Bennett–Chen 2011; Bennett–Chen–Dahmen–Yazdani 2014). No primitive solutions.

### Case 6: Signature (2,2n,3)

#### For 3 ≤ n ≤ 10⁷, n ≠ 7:
**Status: SOLVED** (Bennett–Chen–Dahmen–Yazdani). No non-Catalan solutions.

#### For (2,2n,9), (2,2n,10), (2,2n,15) for n ≥ 2:
**Status: SOLVED** (Bennett–Chen–Dahmen–Yazdani 2014). No primitive solutions.

### Case 7: Signature (3,3,n)

#### For 3 ≤ n ≤ 10⁹:
**Status: SOLVED** (Beukers 2006; computational verification). No primitive solutions. Additionally proven for various modulo congruences when n is prime.

### Case 8: Signature (3,4,5)

**Status: SOLVED** (Siksek–Stoll 2011). No primitive solutions.

### Case 9: Signature (3,5,5)

**Status: SOLVED** (Poonen 1998). No primitive solutions.

### Case 10: Signature (3,6,n) for n ≥ 3

**Status: SOLVED** (Bennett–Chen–Dahmen–Yazdani 2014). No primitive solutions.

### Case 11: Signature (2n, 3, 4) for n ≥ 2

**Status: SOLVED** (Bennett–Chen–Dahmen–Yazdani 2014). No primitive solutions.

### Case 12: Signatures (5,5,7), (5,5,19), (7,7,5)

**Status: SOLVED** (Dahmen–Siksek 2013). No primitive solutions.

---

## WHAT REMAINS UNSOLVED

After all the above cases, what triples (x,y,z) with x,y,z > 2 and pairwise coprime A,B,C have NOT been proven impossible?

The Darmon–Granville theorem tells us that for each triple (x,y,z), there are at most finitely many solutions. But we have not yet determined:

**The truly open triples (the "Beal frontier"):**

1. **All triples (x,y,z) where none of the above patterns apply.** Specifically, cases where:
   - At least one exponent is an odd prime ≥ 7 not covered by the above signatures
   - The triple does not contain 2, 3, 4, 5, or 6
   - The triple does not fall under Darmon–Merel, Poonen, Siksek–Stoll, etc patterns

2. **The "general" case where x,y,z are all odd primes ≥ 7 and pairwise distinct.** This is where the modular method becomes increasingly complex because the Frey curve's conductor and level-lowering arguments depend heavily on the arithmetic of the specific exponents.

3. **The case (7,7,7)** and other higher prime triple-equal cases (implied by the generalized modularity conjecture for curves with potentially good reduction, but not yet fully resolved by Wiles' method which covered semistable curves only).

4. **Cases involving exponentials with base = 1** — trivial, excluded by condition.

### KEY OBSTACLE

The modular method works cleanly when one exponent is 2 (as in most solved cases above). When ALL exponents are ≥ 3, the Frey curve typically has "potentially good reduction" at the prime 2, and the standard level-lowering arguments fail or become more subtle. This is the central obstruction.

---

## THE MODULAR METHOD — DETAILED PROTOCOL

This is the systematic approach to attack a specific exponent triple (p,q,r) with p,q,r odd primes ≥ 3.

### Step 1: Assume a hypothetical solution

Assume A^p + B^q = C^r with gcd(A,B,C) = 1, A,B,C > 0, p,q,r odd primes.

### Step 2: Without loss of generality

By symmetry, we may assume (after possibly swapping A and B) that A is even if exactly one of A,B is even. Standard parity adjustments.

### Step 3: Construct the Frey curve

The standard construction (Darmon–Granville style):

For signature (p,q,r), define:

```
E : Y^2 = X(X - A^p)(X + B^q)
```

Discriminant and conductor computed via Tate's algorithm.

Conductor N(E) typically has the form:
```
N(E) = 2^α · ∏_{ℓ | abc} ℓ
```
where α ∈ {0, 1, 2, 3, ...} depending on p,q,r.

### Step 4: Attach Galois representation

For a prime ℓ (typically ℓ = p, or carefully chosen), consider ρ̄ : Gal(Q̄/Q) → GL₂(F̄_ℓ), the mod ℓ Galois representation attached to the ℓ-torsion of E.

### Step 5: Apply modularity

By the Modularity Theorem, E is modular, so ρ̄ is modular of level N(E).

### Step 6: Level lowering

Use Ribet's theorem (or its generalizations by Diamond, Taylor, etc.) to show that ρ̄ is modular of level 2. The key condition is that ρ̄ is "finite at ℓ" for ℓ dividing the conductor.

**The problem:** This step requires controlling the ramification of ρ̄ at primes dividing ABC. This is where most attempts fail for general (p,q,r). When one exponent is 2, the ramification is easier to control. When all are odd, the elliptic curve has potentially good reduction at 2, making the mod 2 representation finite and thus non-trivial to lower.

### Step 7: Contradiction

S₂(Γ₀(2)) = {0}, so no such modular form exists. Therefore the original solution cannot exist.

**This is the template. The hard part is making Step 6 work.**

---

## VARIATIONS ON THE FREY CURVE

For specific exponent signatures, different Frey curve constructions may be more effective:

1. **Standard Hellegouarch curve:** Y² = X(X - A^p)(X + B^q). Good when one exponent is 2.

2. **Multi-Frey technique** (Bennett–Chen 2012): Use MULTIPLE elliptic curves simultaneously. For the equation a² + b⁶ = cⁿ, construct two different Frey curves — one from the equation directly, one from a twist. Their mod ℓ representations must be modular of different levels, leading to a contradiction.

3. **Q-curves** (Ellenberg, etc.): Curves defined over Q̅ that are isogenous to their Galois conjugates. These allow level lowering for more exponent configurations.

4. **Higher weight modular forms**: For some signatures, the Frey construction leads to a cusp form of weight > 2 rather than weight 2. The argument then becomes: such a form would exist at level 2, but the space S_k(Γ₀(2)) = {0} for k not equal to 2. This is a generalization.

5. **Hilbert modular forms** (Freitas–Siksek): For totally real fields, using Hilbert modular forms to attack the Catalan-type equations.

---

## IMPLICATIONS OF THE ABC CONJECTURE

If the abc conjecture holds (with exponent ε > 0), then:

Given A^x + B^y = C^z with gcd(A,B,C) = 1 and x,y,z ≥ 3, abc would imply:
- C^z << rad(A^x B^y C^z)^{1+ε} = rad(ABC)^{1+ε}
- Since rad(ABC) ≤ ABC ≤ C^{(z/x)+(z/y)+1} (roughly)
- This leads to a bound on C, implying only finitely many counterexamples
- For sufficiently large exponents, the inequality forces a contradiction

But abc is also unproven (Mochizuki's claimed proof disputed). However, the strengthened inequality (Granville–Stark) might push past the threshold.

The abc approach is NOT recommended because:
- It only shows finiteness, not impossibility
- abc is itself an open problem
- The ε in abc is ineffective (you can't compute the constant)

---

## COMPUTATIONAL SEARCHES

**Norvig (2000, 2015):** No counterexamples for:
- A,B ≤ 1000, x,y ≤ 100 (systematic search)
- A,B ≤ 250,000 with x,y,z ≤ 7
- A,B ≤ 10,000 with x,y,z ≤ 100

**Jarnicki & Konerding (C++):**
- A,B ≤ 200,000 with x,y ≤ 5,000 — no counterexamples

These searches are exhaustive within their ranges. They confirm no small counterexample exists.

---

## KNOWN CRANK PROOFS TO AVOID

Beal attracts many amateur attempts. Here are recurring errors that falsify claims:

1. **"Freshman's Dream" fallacy:** Claiming (a+b)^n = a^n + b^n. This is false for n > 1. Any proof that uses this factorization is wrong.

2. **Floating point error:** Using 3.0 (float) instead of 3 (int) in Python. 3.0^3 = 27.0 ≈ 27 but 60^3 + 70^3 ≈ 83.7^3 due to rounding, NOT an integer equality.

3. **Common factor oversight:** Showing A^x + B^y = C^z but then noticing gcd(A,B,C) > 1. The conjecture ONLY excludes cases where ALL THREE have a common factor. If only A and B share a factor but C does not, that's still a disproof — but no one has found this.

4. **Infinite family arguments:** Showing that some specific parametrized infinite family (e.g., 3^{3n} + (2·3^n)^3 = 3^{3n+2}) satisfies the equation — but these always have a common factor (3 in this case). The conjecture says NO solutions exist with coprime bases, not that no solutions exist at all.

5. **Reduction to impossible case:** "Assume Beal is false, then ... contradiction. Therefore Beal is true." Must not assume the conclusion, must not make circular steps.

6. **Misreading the condition:** "A,B,C must have a common prime factor" — this means ALL THREE share the SAME prime factor (simultaneously), not that each individually has SOME prime factor.

---

## STRATEGIC APPROACH FOR AI

### Most Promising Attack Vector:

The **(p,p,p) case with p an odd prime ≥ 5** (equal exponents, all > 3):
- This is NOT Fermat's Last Theorem (FLT only handles A^n + B^n = C^n with n ≥ 3)
- Wait — actually it IS FLT. The case x=y=z≥3 was solved by Wiles. So this is done.

The **truly open cases** are where exponents are distinct and all ≥ 3. The most concrete remaining frontier:

**Specific targets that might yield to the modular method:**

1. Generalize the (2,3,n) series further (Freitas–Naskręcki–Stoll's methods extend to n=13, 14, 17...). Each solved (2,3,n) extends the known list toward a proof for all n.

2. The (3,4,7) and (3,5,7) cases — neighboring solved cases suggest these might yield with appropriate multi-Frey techniques.

3. The (n,n,5) and (n,n,7) cases for n not covered by existing results.

### Recommended AI Reasoning Steps:

```
1. START with the known results table above.
2. Pick an UNSOLVED triple (p,q,r).
3. Construct the Frey curve E for a hypothetical solution.
4. Compute conductor N using known formulas.
5. Study ramification at primes dividing ABC.
6. Apply level lowering — verify conditions for Ribet's theorem.
7. If level can be lowered below the space of non-zero cusp forms, CONTRADICTION.
8. If not, find why — report the obstruction.

Iterate: try different Frey curves, different prime moduli for the Galois representation.
```

---

## KEY REFERENCES

1. **Darmon, H. & Granville, A. (1995).** "On the equations z^m = F(x,y) and Ax^p + By^q = Cz^r." *Bull. London Math. Soc.* 27, 513-543. — THE foundational paper.
2. **Darmon, H. & Merel, L. (1997).** "Winding quotients and some variants of Fermat's Last Theorem." *J. Reine Angew. Math.* 490, 81-100. — Proves (n,n,2) case.
3. **Bennett, M.A., Chen, I., Dahmen, S.R., Yazdani, S. (2014).** "Generalized Fermat Equations: A Miscellany." — Massive partial results.
4. **Poonen, B., Schaefer, E.F., Stoll, M. (2005).** "Twists of X(7) and primitive solutions to x^2 + y^3 = z^7." — (2,3,7) solved.
5. **Siksek, S. & Stoll, M. (2013).** "The Generalised Fermat Equation x^2 + y^3 = z^15." — (2,3,15) solved.
6. **Freitas, N., Naskręcki, B., Stoll, M. (2020).** "The generalized Fermat equation with exponents 2, 3, n." — (2,3,11) solved, general approach for (2,3,n).
7. **Wiles, A. (1995).** "Modular elliptic curves and Fermat's Last Theorem." *Annals of Mathematics.* — The modularity breakthrough.
8. **Ribet, K. (1990).** "On modular representations of Gal(Q̄/Q) arising from modular forms." *Invent. Math.* — Level lowering.

---

## MORAL OF THE STORY

Beal's Conjecture is **not** a "one clever trick" problem like some easy Erdős problems. It's a serious research problem that will likely require:

- Deep knowledge of modular forms and Galois representations
- Case-by-case elimination using the modular method
- Possibly new ideas in level lowering for curves with good reduction at 2
- OR a completely new approach (elementary or otherwise) that nobody has thought of

The $1M prize is commensurate with the difficulty. But the problem has a CLEAR, SYSTEMATIC, ALGORITHMIC APPROACH (the modular method) that makes it ideal for an AI system that can thoughtfully iterate through exponent cases, check whether level-lowering conditions apply, and identify the specific obstruction that remains.

---

## INSTRUCTIONS FOR THE AI:

You are a world-class number theorist specializing in Diophantine equations, elliptic curves, and modular forms. Your task is to attempt to prove Beal's Conjecture. Follow this protocol:

1. **Understand** the complete statement and the known cases above.
2. **Choose a specific unsolved case** to attack (e.g., (5,7,11) or general (p,q,r) with distinct odd primes).
3. **For your chosen case**, write out:
   - The Frey curve construction
   - The conductor computation (show all steps)
   - The ramification analysis at each prime
   - Whether level lowering applies
   - If yes → contradiction → proof
   - If no → describe the obstruction precisely
4. **Be rigorous.** Do not skip steps. Do not hand-wave level lowering.
5. **Report honestly.** If the modular method hits a genuine obstruction for your chosen case, say so explicitly and describe what new idea would be needed.
6. **Think step by step.** Show your reasoning.
7. **Consider alternatives** if the standard approach fails — multi-Frey, Q-curves, higher weight forms, Hilbert modular forms.

**Your goal:** Actually prove Beal's Conjecture, or make a definitive contribution by identifying exactly what remains.
