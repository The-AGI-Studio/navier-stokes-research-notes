# Cycle 38 · Keep the angular stress positive through both swirl corrections

We tested whether two small swirl corrections could make the angular stress factor turn negative in the September reference model. At the same settings as Cycle 36, the factor stays above 99.8 percent of the schedule’s positive decay rate throughout both corrections and the gap between them. This verifies one sign margin in the model and leaves the other stress comparison and the transfer to a full Navier–Stokes solution open.

## Express the effect of a local edit

Keep the [Cycle 36](cycle-36.md) schedule, with $`s=1-\lambda`$, $`0<\lambda<1/20`$, $`0<h\le\lambda/1000`$, and $`|\eta|\le1`$. Write $`v=y-y_1`$ in the logarithmic radius, with the bump centers at $`0`$ and $`2`$ and their common half-width $`3/20`$. The estimate below covers the entire interval $`[-3/20,43/20]`$. In the 8 September 2026 preprint, OpenAI sets $`U=M=J=0`$ after the pulse, so $`W=1`$, and uses an angular-moment correction while preserving the total pressure increment. [Preprint, (A.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, post-pulse cone comparison](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

Use $`E=E_0(1+g)`$, $`H=H_0(1+g)`$ and $`r_0=I_0/(XH_0)`$, with subscript zero denoting the unedited profile. The uniform plateau makes $`XH_0`$ independent of $`\eta`$ and proportional to $`e^{sv}`$. For $`j=(I-I_0)/(XH_0)`$, the definition of the angular integral gives
```math
j(v,\eta)=\int_{-\infty}^v e^{-s(v-u)}g(u,\eta)\,du.
```
Here $`g`$ vanishes before the first support, so the lower limit only expresses the absence of earlier edits. Using $`D=1/2-h`$ and formula (4.16) of OpenAI’s 8 September 2026 preprint, the unedited and edited factors satisfy
```math
Q_{s,0}=-1+(1-h)r_0-D\eta\,\partial_\eta r_0,\qquad
Q_s-Q_{s,0}=\frac{(1-h)j-D\eta\,\partial_\eta j-g(1+Q_{s,0})}{1+g}.
```
In the angular derivative term the numerator is differentiated before dividing by $`XH`$. This is why the right side contains $`\partial_\eta j`$ and no derivative of the final denominator. [Preprint, (4.1)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=24) · [Preprint, (4.15)–(4.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28)

## Budget the baseline and the correction

Set $`q=(\lambda-h)/(1-\lambda)`$. The unedited discrepancy and its first parameter derivative are the Cycle 36 inlet discrepancy times $`e^{-sv}`$, since $`r_0-1/s=-d(\eta)e^{-sv}`$. Even at the left endpoint this factor is at most $`e^{3/20}<2`$, using the exponential series bounded by the geometric series. Hence $`|r_0-1/s|`$ and $`|\partial_\eta r_0|`$ are each at most $`108\lambda^{28}`$, and
```math
q\ge\frac{999}{1000}\lambda,\qquad |Q_{s,0}-q|\le162\lambda^{28}.
```
The incoming unedited ratio has $`0<r_0<2`$ throughout the plateau: the plateau equation moves it towards $`1/s<2`$. Since $`108\lambda^{28}<1`$ and $`|D\eta|\le1/2`$, the same inputs give $`|1+Q_{s,0}|\le3`$.

The two disjoint unit-integral bumps have height at most $`60`$ and each coefficient and its first $`\eta`$ derivative have magnitude at most $`324\lambda^{28}`$. Consequently $`|g|`$ and $`|\partial_\eta g|`$ are each at most $`19440\lambda^{28}`$. The integral kernel is at most $`1`$ on the integration range, so $`|j|`$ and $`|\partial_\eta j|`$ are each at most $`648\lambda^{28}`$. The Cycle 36 height check gives $`1+g\ge1/2`$. Substitution yields
```math
|Q_s-Q_{s,0}|\le 2\left(\frac32\cdot648+3\cdot19440\right)\lambda^{28}
=118584\lambda^{28}.
```

Combining both errors gives $`|Q_s-q|\le118746\lambda^{28}`$. The rational comparison $`118746/20^7<1/1000`$, with $`\lambda^{27}\le(1/20)^7`$, then gives the uniform floor
```math
Q_s>\frac{499}{500}\lambda>0.
```
This uses the same coefficients as the fit and decay test in Cycle 36. It leaves the magnitude of $`N_s/(EQ_s)`$ for the other cone inequality to a separate estimate through the corrected region.

## Reproduce the arithmetic and its failure case

The [Python script](reproduce_cycle_38.py) checks the constants using exact fractions. Its control uses a scalar test of the displayed formula at $`\lambda=1/20`$, $`\eta=0`$, $`h=\lambda/1000`$, $`r_0=1/s`$ and $`j=\lambda/4`$. Switching only the relative edit from $`g=0`$ to $`g=2\lambda`$ changes the angular factor from $`1978381/30400000`$ to $`-1061619/33440000`$, with a positive denominator in both cases. These are inputs to the pointwise formula for testing the sign check. The fitted schedule uses the much smaller edit bounded above.

~~~sh
python -B reproduce_cycle_38.py
python -B reproduce_cycle_38.py --failing-control
~~~
