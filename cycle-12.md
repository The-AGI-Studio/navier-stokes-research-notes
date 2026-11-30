# Cycle 12 · Bound each part of the pressure integral

We tested how much each stage of the September model can add to the pressure at the axis. All stages together contribute at most three and a half times the square of the starting amplitude, and we computed a scale for an illustrative amplitude cap. The calculation bounds the pressure input to the model, while the published estimates we checked leave the choice of a fully numerical admissible schedule open.

## Divide up the pressure integral

OpenAI’s 8 September 2026 preprint defines the axis pressure in Lemma A.5, (A.21), by integrating the square of the prescribed reference profile, before the pressure-neutral azimuthal corrections. At $`\eta=0`$, the factor $`f(0)`$ is 1. Write $`P=P_*`$, $`c(y)=E_{\mathrm{id,sched}}(y,0)`$, and $`M=-\Pi_0(0)=(1/2)\int_{\mathbb R}c(y)^2\,dy`$. Here $`y`$ is the global logarithmic radius with the first outward transition beginning at $`y=0`$. [Preprint, Lemma A.5 and (A.21)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

1. **Inner region, $`y\le0`$.** In OpenAI’s 8 September 2026 preprint, (A.7) gives $`c(y)=P e^{y/10}`$ on this region. Its contribution to $`M`$ is exactly $`(5/2)P^2`$. [Preprint, (A.7)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)
2. **First outward transition, $`0\le y\le1`$.** OpenAI’s 8 September 2026 preprint uses $`l=(3/5)(1-\sigma(y))`$ and $`(\log E)'=l-1/2`$. The step function in (A.5) obeys $`\sigma(y)+\sigma(1-y)=1`$, so the total change of $`\log c`$ is $`-1/5`$. Throughout the interval $`c^2\le P^2 e^{1/5}\le(5/4)P^2`$, using the power series bound $`e^x\le1/(1-x)`$ for $`0\le x<1`$. The contribution is at most $`(5/8)P^2`$. Its end value satisfies $`c(1)^2=P^2e^{-2/5}\le(5/7)P^2`$, since $`e^{2/5}\ge1+2/5`$. [Preprint, (A.5) and first outward transition](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)
3. **All later stages, $`y\ge1`$.** The slopes listed below in OpenAI’s 8 September 2026 preprint are nonpositive for the reference profile used in (A.21). Thus $`c(1+s)^2\le(5/7)P^2 e^{-s}`$ for $`s\ge0`$. Each stage whose local placement in $`s`$ is $`[a,b]`$ contributes at most $`(5/14)P^2(e^{-a}-e^{-b})`$. For the final endpoint at infinity, take $`e^{-b}=0`$. This bound is uniform in the lengths. [Preprint, stages in Appendix A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Exterior comparison in Appendix A.5](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=137)

For each row, insert the stage’s endpoints into the preceding bound. The next row starts where the previous one ends, so all intermediate exponential terms cancel.

| Stage after the first transition | Logarithmic length in the 8 September 2026 preprint | Why $`l\le0`$ for this pressure calculation |
| --- | --- | --- |
| Axial reduction | $`T_d`$ | Section A.2 sets $`l=0`$. |
| Entry into the intermediate power law and the constant-slope interval | $`1+60\log(1/\lambda)`$ | Section A.2 gives $`-\lambda\sigma`$ and then $`-\lambda`$ in (A.9). |
| Axial pulse | $`13/\lambda`$ | Section A.2 keeps $`l=-\lambda`$. The pulse changes the axial component. |
| Interpolation to the parameter-independent profile | $`T_f`$ | In (A.10) at $`\eta=0`$, the additional logarithmic factor is $`-(1-\vartheta_f)\log2`$, which is nonincreasing. |
| Parameter-independent interval | $`30\log(1/\lambda)`$ | The unaltered profile retains $`l=-\lambda`$. Lemma A.5 omits the pressure-neutral azimuthal corrections of (A.11). |
| Exterior transitions and terminal power law | Two unit transitions, a $`4\log(1/h)`$ interval, the hold at $`-h`$, three terminal units, and an infinite tail | Section A.2 gives only negative slopes. In (A.12), $`f'_o/f_o<h/4`$, so the three terminal units have $`l<-3h/4`$. Section A.5 gives the corresponding exterior exponential bound. |

[Stage definitions and (A.9)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Pressure correction scope, Lemma A.5](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

The six post-transition contributions sum to at most $`(5/14)P^2`$. The full pressure bound is therefore
```math
\frac52 P^2\ \le\ M\ \le\ \left(\frac52+\frac58+\frac5{14}\right)P^2
=\frac{195}{56}P^2<\frac72P^2.
```

## What fixes the numerical scale

If a particular admissible schedule comes with $`P\le P_{\max}`$, feed $`M^+=\lceil (7/2)P_{\max}^2\rceil`$ into [Cycle 10](cycle-10.md). For the illustrative cap $`P_{\max}=10^{30}`$ this gives $`M^+=35\cdot10^{59}`$. With the $`S_0`$, $`Q`$ and $`N`$ defined there, the exact scale $`\Lambda=20S_0 QN^2`$ is a **209-digit integer** and the endpoint bound is $`1/64`$. The script prints the full integer. This scale calculation applies conditionally to a schedule with that pressure-amplitude cap.

We tried to turn the conditional cap into a choice of schedule. OpenAI’s 8 September 2026 preprint requires in (A.6) that $`M_d`$ be chosen first and $`P>e^{T_d}`$ with $`T_d=e^{M_d}+10`$. The axial-transition check in Appendix A.5 uses $`|b_sw|\le C e_d`$, where $`e_d=4\|\sigma'\|_\infty/M_d`$, and directs the reader to choose $`M_d`$ large enough. We did not find a numerical upper bound for that $`C`$ or a sufficient numerical $`M_d`$ in the cited estimate. This is the first schedule input that stopped our numerical choice of $`P`$. The later choices of $`\lambda`$ and $`h`$ also use qualitative smallness, although their specific values are unnecessary for the pressure envelope above. The pressure pieces are all bounded relative to $`P`$ and the illustrative cap has no established admissibility. [Preprint, (A.6)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Axial transition and (A.26)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

This check also sharpens how to read Cycle 10’s illustrative pressure input of 1,000. For $`M_d>0`$, the order (A.6) of OpenAI’s 8 September 2026 preprint gives $`T_d>11`$, hence $`P>2^{11}`$ using $`e>2`$. Thus $`M>(5/2)2^{22}=10485760`$ already follows from the inner piece. The illustration was an arithmetic control and cannot supply the pressure cap for this schedule family. [Preprint, (A.6)–(A.7)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)

## Exact arithmetic and failing control

~~~sh
python reproduce_cycle_12.py
python reproduce_cycle_12.py --failing-control
~~~

The [script](reproduce_cycle_12.py) checks the fractions, illustrates telescoping with rational retention factors, and evaluates the conditional scale. Changing only the final multiplier from $`7/2`$ to $`24/7`$ makes the proposed ceiling fall short of the derived envelope by $`3/56`$ and exits 1. This control tests what the envelope certifies.
