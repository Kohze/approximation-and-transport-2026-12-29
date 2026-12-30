# 5 · Least dilations on the Dirichlet fibre of the intermediate spectrum

**Revision 2** · 30 December 2026

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Revised manuscript](Open-Dilation.pdf) · [LaTeX](Open-Dilation.tex) · [Earlier manuscript and tests](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.42.0/05-Dilations)

The period belongs to an ordinary self-similar system. A bounded-error correspondence between systems and directions does not assign a canonical dilation to every direction.

## Changes and review priorities

- **Section 12, Theorem 15.** The previous classification left open whether the inverse-power case can occur. The new example has dimension nine, least-dilation ray (6969/5000, infinity), and two terms for the minimum number of pieces. In the variable t = L/(6969/5000) − 1 the leading term is 30/(203t). Check the order of the four contacts and the two separate amounts of slack available at the outside pairs. The logarithmic term uses an allocation of order t squared at each end. Whether a strictly fractional inverse power occurs remains open.
- **Uniform estimate at a closed endpoint.** The construction now includes equality at the slope threshold. The run estimate in [draft 3](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.42.0/03-Uniform/Finite-Tail.pdf) suggested one lower bound. Another comes from tracking a single coordinate before a contact. The arguments in this revision are supplied directly.
- **Earlier results.** Check the replacement by tied rises at strict gaps, deletion of vertices when a rise collapses, and the difference between prescribing one order of contacts and optimizing over all orders. The six-dimensional example has logarithmic growth. The nine-dimensional example uses three pairs and a different tuple.

## Reproduction

Run these commands from this directory with Python 3.11 and assertions enabled. Use separate output paths to compare with the included JSON.

```
python power_endpoint.py --full --out power-replay.json
python closed_cost.py --full --out closed-replay.json
python verify_period.py
python check_dilation.py --depth 200
```

[Power example](power_endpoint.py) · [Rational tests](power_endpoint.json) · [Closed endpoint](closed_cost.py) · [Results](closed_cost.json)

The power test checks the three vertices of a triangle of parameters and constructs nine ordinary periods with 152,224 pieces in total. The state changes, switch tests and extrema use rational arithmetic. The printed residuals use logarithms in floating point and are illustrative. The closed-endpoint test checks 1,119 periods in dimensions 3 through 12, with 66,422 pieces and 168 rises at the neutral threshold. These computations test specific periods. Minimality of the asymptotic count requires the written lower bounds.

[Original example](example.json) · [Verifier](verify_period.py) · [Six-dimensional check](check_dilation.py) · [Output](check_dilation.log)

The original [general solver](dilation.py) uses the optional package z3-solver. The [direct formulas](direct.py) are independent of it. The earlier solver tests and limitations, including timeouts for some examples, are documented in the [original review notes](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.42.0/05-Dilations/REVIEW.md).

## Formal scope

[PowerEndpoint](../checks/PowerEndpoint.lean) · [Replay](../checks/PowerEndpoint.log) · [Endpoint](../checks/Endpoint.lean) · [Replay](../checks/Endpoint.log) · [Deletion](../checks/Deletion.lean) · [Replay](../checks/Deletion.log)

The new file uses heights multiplied by 100. It checks scalar consequences of the four contact inequalities, including the obstruction to attainment, under explicit hypotheses. The older files check the six-dimensional scalar obstruction and an estimate for the deletion procedure. The geometric reductions, general ray, resolution of ordinary paths and asymptotic results remain written arguments.

## AI disclosure

OpenAI Codex helped develop and revise the proofs, compare the companion manuscripts, write the tests and formalize selected steps. Independent mathematical and bibliographic review is pending.
