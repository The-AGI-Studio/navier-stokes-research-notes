# Cycle 44 · Carry both stress inequalities through the return ramp

We tested how far the stress bounds extend as the swirl tapers off in the September reference model. Both inequalities hold through the return ramp, the wait that follows it and the first two units of the three-unit terminal interval, where the angular factor stays at least one two-hundredth of the small parameter $`h`$. The angular factor reaches zero at the final endpoint, and the full Navier–Stokes solution remains outside this calculation.

## From the hold to the terminal interval

Keep the [Cycle 42](cycle-42.md) reference schedule, with $`0<\lambda<1/20`$, $`0<h\le\lambda/1000`$, and $`|\eta|\le1`$. At the end of the hold $`Q_s>(999/1000)\lambda`$, and at its start $`E\le\lambda/219700`$. Use the reference moment balance $`S(\infty)=0`$ and pressure normalization at infinity from that cycle. OpenAI’s 8 September 2026 preprint specifies a unit return ramp from the logarithmic slope $`l=-1`$ to $`l=-h`$, followed by a constant-$`(-h)`$ wait until the angular factor reaches $`Q_p`$. [Preprint, (A.12)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (A.16)–(A.17)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

On the return ramp $`0\le1+l\le1`$ and the source in $`Q_s'+(1+l)Q_s=-l-h`$ is nonnegative. The ramp lasts one unit, so the integrating factor gives $`Q_s\ge e^{-1}Q_{\rm hold,end}>(333/1000)\lambda\ge333h`$, using $`e<3`$.

For the terminal coordinate $`0\le y\le3`$, choose the coefficient $`c_o=1/100`$, so $`\rho_o=h/100`$. OpenAI’s 8 September 2026 preprint defines the terminal multiplier and its slope by
```math
f_o(y)=1-\rho_o[1-\sigma((y-1)/2)],\qquad l=-h+f_o'/f_o,
```
and requires $`0\le f_o'/f_o<h/4`$. The step is nondecreasing, [Cycle 14](cycle-14.md) gives $`\|\sigma'\|_\infty\le18`$, and $`1/2\le1-\rho_o\le f_o\le1`$. Therefore $`f_o'/f_o\le18\rho_o=9h/50<h/4`$, giving $`-h\le l\le-3h/4`$ with the weak upper bound sufficient here. [Preprint, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.12)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

The exponential kernel in the backward integral (A.16) of OpenAI’s 8 September 2026 preprint is between $`1`$ and $`e^3`$ because $`0\le1+l\le1`$ on this three-unit interval. At $`y=0`$ the integral is $`Q_p`$. Since $`1/f_o\le2`$, it gives $`Q_p\le 2e^3\rho_o<(27/50)h<333h`$. Positivity of $`Q_p`$ follows from $`f_o(3)-f_o(0)=\rho_o>0`$. With $`l=-h`$ the angular equation decays exponentially from the end-of-ramp value to $`Q_p`$ in finite positive time and stays at least $`Q_p`$ throughout this wait. [Preprint, (A.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

## A positive floor with an explicit cutoff

In OpenAI’s 8 September 2026 preprint the equal exponentials at the midpoint of (A.5) give $`\sigma(1/2)=1/2`$. Hence $`f_o(2)=1-\rho_o/2`$ and $`f_o(3)=1`$. For $`0\le y\le2`$, keep the part of the backward integral from $`2`$ to $`3`$. Its kernel is at least one and $`f_o'/f_o\ge f_o'`$, giving
```math
Q_s(y)\ge\int_2^3 f_o'(v)\,dv=\frac{\rho_o}{2}=\frac{h}{200}.
```
This also bounds $`Q_p=Q_s(0)`$ from below, so the same floor applies on the preceding wait and return ramp. At $`y=3`$, the integration interval collapses and $`Q_s(3)=0`$. The control extends the requested positive floor through that endpoint and fails. The calculation makes no uniform floor claim on $`2<y<3`$. [Preprint, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

## Check the second stress bound

OpenAI’s 8 September 2026 preprint gives the exact drop $`E_{\rm hold,end}/E_{\rm hold,start}=h^6`$ in (A.17). From that point onward $`E`$ decreases since $`(\log E)'=l-1/2`$ and $`l\le-3h/4`$. The same slope cap holds all the way to infinity for the reference tail. Thus the opposing tail-integral estimate from [Cycle 42](cycle-42.md), using the $`\eta`$-independent post-pulse swirl and the reference moment and pressure identities, still gives $`|N_s|\le(4/3)E^2`$. Combining this with the angular floor yields
```math
|w|=\frac{|N_s|}{E Q_s}
\le\frac{800}{3\cdot219700}\lambda h^5
\le\frac{1}{329550000\cdot20000^4}
<\frac{1}{10^{25}}
```
throughout the tested interval. [Preprint, (A.17)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132) · [Preprint, exterior tail identity and estimate](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=137)

With $`U=0`$, the shear formulas in OpenAI’s 8 September 2026 preprint give $`b_s=0`$ and $`2+3h/2\le a=2-2l\le4`$. The first expression of its (A.24) is therefore $`a>2`$, and the second is $`(a-2)w^2\le2|w|^2<2/10^{50}<2`$. The calculation concerns the reference profile and its sufficient stress inequalities. The remaining endpoint collar, replacement by the heat profile, and comparison with a solution of the full equations each need further analysis. [Preprint, (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

The [Python reproducer](reproduce_cycle_44.py) checks the rational constants. The second command exits 1 because the normalized angular floor at the endpoint is zero.

~~~sh
python -B reproduce_cycle_44.py
python -B reproduce_cycle_44.py --include-endpoint
~~~
