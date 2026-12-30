# Scope clarification for draft 58

[Power bounds for badly approximable dimensions from compact connections, Lemma 4](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.36.0/power-bounds/58-PowerBounds/Power-Bounds.pdf)

## Which targets are allowed?

Take the target $Y$ **compact**, as indicated before the lemma and in every application in drafts 58 and 59. Then the set $Y^-$ of points whose allowed lower triangular displacements all lie in $Y$ is closed. Every parameter set measured in the proof is measurable.

The general phrase “measurable set” in the setup requires care. If measurability means the completed Haar measure, use Lebesgue **outer measure** on the left of the inequality. The bound holds with this convention.

## Reason for the qualification

Here is a counterexample to automatic measurability for the completed Haar measure. Take the scalar flow and a lattice $x$ with relatively compact orbit. For example, take all pairs $(p+q\sqrt2,p-q\sqrt2)$ with integer $p,q$, scaled by $(2\sqrt2)^{-1/2}$. The absolute product is bounded away from zero on every nonzero vector, so the orbit has compact closure.

At any large time $T'$ put $z=a_{T'}x$. Take a small closed interval $I$ about zero and a small compact lower triangular neighbourhood $P_0$ of the identity such that
$$
       (P,u)\mapsto P U_u z
$$
is injective on $P_0\times I$. These sizes can be uniform over the compact orbit closure. Take the allowed triangular displacements inside $P_0$. Delete from the image of this box the points $U_u z$ with $u\in V$, where $V$ is a non-Lebesgue-measurable subset of $I$. Call the result $Y$. The deleted points form a subset of a smooth curve of Haar measure zero in the three-dimensional lattice space. Thus $Y$ is measurable for the completion.

For $B\in e^{-2T'} I$ the point $a_{T'} U_B x$ equals $U_{e^{2T'}B}z$. It belongs to $Y^-$ exactly when $e^{2T'}B\notin V$, by uniqueness of the box coordinates and the presence of the identity among allowed displacements. The set of such parameters is nonmeasurable on that interval.

## Proof of the general bound

Take a Borel envelope $Z$ containing $Y$ of the same Haar measure within the fixed compact region. With the triangular probability bump of Lemma 4, every successful parameter satisfies
$$
        g(B)=\int \mathbf 1_Z(P a_{T'} U_B x)\,\phi_\rho(P)\,dP=1.
$$
The nonnegative function $g$ is measurable, so its integral on the parameter ball bounds outer measure. For each small expanding shift $A$, translate the integration variable by $e^{-DT'}A$, using an enlarged fixed smooth majorant of the ball. Average over $A$ as in Lemma 4. This yields exactly the smooth integral in that proof for $Z$, bounded by a constant times the Haar measure of $Z$. Thus no measurability assumption on the success set is needed.

This clarification changes no dimension or entropy claim. The main proofs and their inputs still require independent review.

Prepared with OpenAI Codex on 30 December 2026.
