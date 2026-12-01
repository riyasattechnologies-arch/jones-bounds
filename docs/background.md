# Background: the mathematics in plain language

## Knots, diagrams and invariants

A **knot** is a closed loop in 3-dimensional space, up to continuous deformation. A **knot invariant** is a
quantity that is the same for every diagram of the same knot.

| Term | Meaning |
|---|---|
| **Crossing number** c(K) | The fewest crossings in any diagram. |
| **Alternating** | Has a diagram whose crossings go over, under, over, under along the strand. |
| **Twist region** | A maximal chain of crossings between two strands twisted around each other (bigons in a row). The **twist number** counts them in a reduced diagram. |
| **Adequate** | Has a diagram in which, after resolving every crossing the same way (all-A, or all-B), no state circle meets itself at a crossing. Every reduced alternating diagram is adequate, so adequate knots generalize alternating knots. |
| **Crosscap number** C(K) | The smallest number of crosscaps (Möbius bands) in a non-orientable surface whose boundary is K. Only the (2, p) torus knots have C(K) = 1. It is hard to compute; KnotInfo still lists 573 knots up to 12 crossings as ranges such as [2, 5]. |
| **Hyperbolic volume** | Most knots are hyperbolic: the space around them has a unique geometry of constant negative curvature, and its volume is a topological invariant. |
| **Jones polynomial** V(t) | A Laurent polynomial invariant (Jones, 1984), computable from the Kauffman bracket of any diagram. |

## The quantity T

Write the Jones polynomial with its highest and lowest terms first:

    V(t) = α tⁿ + β tⁿ⁻¹ + ... + β' tˢ⁺¹ + α' tˢ,      T = |β| + |β'|.

β and β′ are the second and second-to-last coefficients. For a reduced alternating diagram, Dasbach and Lin showed
that **T equals the twist number**, so T measures how many independent twist regions the knot needs. For adequate
diagrams, β and β′ are still determined by the reduced all-A and all-B state graphs (Dasbach, Futer, Kalfagianni,
Lin and Stoltzfus).

**Example.** The figure-eight knot has V(t) = t⁻² − t⁻¹ + 1 − t + t², so β = β′ = −1 and T = 2.

**In code.** KnotInfo stores coefficients from the lowest power up, so in `jonesbounds.data.edge_coefficients`
β′ is the second entry and β is the second-to-last.

## Theorem 1: crosscap number (Kalfagianni–Lee, 2016)

*If K is a non-split, prime alternating link with k components that is not a (2, p) torus link, then*

    ⌈T/3⌉ + 2 − k  ≤  C(K)  ≤  T + 2 − k,

*and both bounds are sharp.* For knots (k = 1): ⌈T/3⌉ + 1 ≤ C(K) ≤ T + 1. The proof bounds the crosscap number by the
twist number, using the geometry of an augmented link complement, then uses T = twist number.

For adequate links whose twist regions each have at least six crossings, the same paper proves the weaker
⌈T/6⌉ + 2 − k ≤ C(K) ≤ 3T − k − 1 (Theorem 5.2). McConkey (2025) constructed families of knots where T and the
crosscap number grow independently, showing that no bound of this kind holds for *all* knots.

## Theorem 2: the "volumish theorem" (Dasbach–Lin, 2007)

*For an alternating, prime, non-torus knot K,*

    v₈ (max(|β|, |β'|) − 1)  ≤  Vol(S³ − K)  ≤  10 v₃ (T − 1),

with v₃ ≈ 1.01494 (regular ideal tetrahedron) and v₈ ≈ 3.66386 (regular ideal octahedron). It combines T = twist
number with Lackenby's volume bounds in terms of the twist number (upper bound improved by Agol and D. Thurston).

## What this project does with them

1. **Verify** both theorems on every alternating knot in KnotInfo (they must hold; a failure would mean a data or
   code error).
2. **Stress-test** the same formulas on non-alternating knots, where they are not theorems, and split the results by
   adequacy.
3. **Measure sharpness**: the best constants the data would allow, compared with the theorems' constants.
4. **Formulate a conjecture** where the data is consistent (crosscap bounds for adequate knots) and list the
   predictions it makes for knots with unknown crosscap number.

All checks are in `jonesbounds/analysis.py`, and `tests/test_data.py` pins every headline number.
