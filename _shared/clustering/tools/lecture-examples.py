"""Numerical examples rendered in the deck and companion handouts."""

from math import cos, dist, exp, hypot, log, pi, radians, sin, sqrt
from html import escape
from itertools import combinations


MIXTURE_PARAMETERS = r"\boldsymbol\pi,\boldsymbol\mu,\boldsymbol\Sigma"
MIXTURE_ARGMAX = rf"\operatorname*{{argmax}}_{{{MIXTURE_PARAMETERS}}}"
MIXTURE_ESTIMATE = r"(\hat{\boldsymbol\pi},\hat{\boldsymbol\mu},\hat{\boldsymbol\Sigma})=" + MIXTURE_ARGMAX
DATA_LIKELIHOOD = rf"p(\boldsymbol X\mid{MIXTURE_PARAMETERS})"
ROW_LIKELIHOOD = rf"p(x_i\mid{MIXTURE_PARAMETERS})"
MIXTURE_LOG_LIKELIHOOD = r"\sum_{i=1}^n\ln\left(\sum_{k=1}^K\pi_k\mathcal N(x_i;\mu_k,\Sigma_k)\right)"
WALKTHROUGHS = {
    "gmm-log-likelihood": (
        ("Start with the whole dataset",
         MIXTURE_ESTIMATE + DATA_LIKELIHOOD,
         "Treat the observations as fixed. Change the cluster parameters and compare the likelihood assigned to the same data."),
        ("Take the natural log",
         MIXTURE_ESTIMATE + rf"\ln\left({DATA_LIKELIHOOD}\right)",
         "The natural log is strictly increasing, so a candidate with a higher likelihood still scores higher after taking the log. "
         "The same parameters win. This sets up the next simplification."),
        ("Write a product over observations",
         MIXTURE_ESTIMATE + rf"\ln\left(\prod\limits_{{i=1}}^n{ROW_LIKELIHOOD}\right)",
         "We model the observations as independent draws from the same mixture. For fixed parameters, the joint likelihood is the product of their individual densities."),
        ("Turn the product into a sum",
         MIXTURE_ESTIMATE + rf"\sum_{{i=1}}^n\ln\left({ROW_LIKELIHOOD}\right)",
         "The log of a product is the sum of the logs. Now every observation contributes one term. We also avoid having to multiply many tiny density values together."),
        ("Substitute the mixture density inside the log",
         MIXTURE_ESTIMATE + MIXTURE_LOG_LIKELIHOOD,
         f"Replace ${ROW_LIKELIHOOD}$ from the previous step with the mixture density at $x_i$. "
         "Since the cluster is hidden, add the Gaussian densities from all $K$ clusters, each weighted by its prior. "
         "Take the log of that total for each observation, then add the results."),
        ("Require valid probabilities",
         r"\text{subject to }\quad\pi_k\geq 0\quad(k=1,\ldots,K),\qquad\sum_{k=1}^K\pi_k=1",
         "Maximize the objective subject to these constraints. Each prior is a probability, and the clusters together must account for all the membership before seeing a point."),
    ),
    "gmm-lagrange": (
        ("Measure the gap from 100%",
         r"\sum_{k=1}^K\pi_k-1=0",
         "The gap is zero for a valid set of priors. For example, priors of 0.6 and 0.4 satisfy the rule. Two priors of 0.6 exceed the total by 0.2."),
        ("Put the rule into the objective",
         r"\mathcal L=" + MIXTURE_LOG_LIKELIHOOD + r"-\lambda\left(\sum_{k=1}^K\pi_k-1\right)",
         "The parentheses add up the priors and subtract 1. With priors of 0.6 and 0.4, that gives $0.6+0.4-1=0$. "
         r"The multiplier $\lambda$ makes the term we subtract $\lambda\times 0=0$, so the log likelihood keeps its original value."),
    ),
    "gmm-prior-proof": (
        ("Check that each prior is nonnegative",
         r"\hat{\pi}_k=\frac{\sum_{i=1}^n p_{ik}}{n}\geq 0",
         "Add the posterior memberships for a single cluster and divide by $n$. Every $p_{ik}$ is a probability, so the result is nonnegative."),
        ("Add the shares across clusters",
         r"\sum_{k=1}^K\hat\pi_k=\sum_{k=1}^K\frac{\sum_{i=1}^n p_{ik}}{n}"
         r"=\frac{1}{n}\sum_{k=1}^K\sum_{i=1}^n p_{ik}",
         "Substitute the update for each prior. The divisor $n$ is the same for all of them, so take it outside both sums."),
        ("Count by observation instead",
         r"\frac{1}{n}\sum_{k=1}^K\sum_{i=1}^n p_{ik}"
         r"=\frac{1}{n}\sum_{i=1}^n\sum_{k=1}^K p_{ik}",
         "These are the same entries of the membership table. Read it row by row instead of column by column so we can use the fact that each row sums to one."),
        ("Use one unit of membership per row",
         r"\frac{1}{n}\sum_{i=1}^n\sum_{k=1}^K p_{ik}=\frac{1}{n}\sum_{i=1}^n1"
         r"=\frac{1}{n}\cdot n=1",
         "Add the $n$ row totals of one, then divide by $n$. The new priors therefore add up to one."),
    ),
}


def fmt(value):
    return f"{round(value, 3):g}".replace("-", "−")


def axis(points, limits):
    """Number-line markers with fixed positions across all example states."""
    low, high = limits

    def pos(value):
        return 65 + (value - low) / (high - low) * 590

    labels = "".join(
        f'<circle cx="{pos(value)}" cy="{y}" r="8" class="dot-{color}"/>'
        f'<text x="{pos(value)}" y="{y + (-17 if y < 75 else 29)}">{escape(label)}</text>'
        for value, label, color, y in points
    )
    return ('<svg class="example-plot" viewBox="0 0 720 140" aria-hidden="true">'
            '<line class="plot-axis" x1="45" x2="675" y1="75" y2="75"/>'
            f'{labels}</svg>')


GMM_PRESETS = {
    "density": (
        ("Far apart, equal priors", -2, 2, 50),
        ("Close, equal priors", -.5, .5, 50),
        ("Far apart, unequal priors", -2, 2, 80),
        ("Close, unequal priors", -.5, .5, 80),
    ),
    "posterior": (
        ("x = −1, equal priors", -1, 1, 50, -1),
        ("x = 0, equal priors", -1, 1, 50, 0),
        ("x = 0, cluster 1 more common", -1, 1, 80, 0),
        ("x = 1, cluster 1 more common", -1, 1, 80, 1),
    ),
}


def mixture_demo(key):
    inspect = key == "posterior"
    presets = GMM_PRESETS[key]
    options = "".join(
        f'<option value="{",".join(map(str, values))}">{escape(title)}</option>'
        for title, *values in presets
    )
    parameters = [
        ("Mean μ₁", "blue", -4, 4, .1),
        ("Mean μ₂", "orange", -4, 4, .1),
        ("Prior π₁", "blue", 0, 100, 1),
    ]
    if inspect:
        parameters.append(("Observed point x", "neutral", -6, 6, .1))
    inputs = "".join(
        f'<label class="gmm-{color}"><span>{label}</span><output></output>'
        f'<input type="range" min="{low}" max="{high}" step="{step}" value="{value}" '
        f'aria-label="{label}" data-gmm-input></label>'
        for (label, color, low, high, step), value in zip(parameters, presets[0][1:], strict=True)
    )
    ticks = "".join(
        f'<path class="plot-axis" d="M{66+50*(x+6)} 220v5"/>'
        f'<text class="density-label" x="{66+50*(x+6)}" y="246">{fmt(x)}</text>'
        for x in (-6, -3, 0, 3, 6)
    )
    markers = (
        '<line class="guide" y1="36" y2="220"/>'
        + "".join(f'<circle class="dot-{k}" r="5"/>' for k in (0, 1, 2))
        if inspect else ""
    )
    plot = (
        '<svg class="example-plot density-plot" viewBox="0 0 720 280" role="img" '
        'aria-label="Two weighted Gaussian curves and their sum">'
        '<path class="plot-axis" d="M66 36V220H666"/>'
        '<text class="density-label" x="68" y="26" text-anchor="start">Density</text>'
        + ticks
        + '<text class="density-label" x="366" y="273">Feature value x</text>'
        + "".join(f'<polyline class="curve-{k}"/>' for k in (2, 0, 1))
        + markers + '</svg>'
    )
    legend = (
        '<ul class="gmm-legend" aria-label="Plot legend">'
        '<li class="gmm-blue">Cluster 1 weighted density</li>'
        '<li class="gmm-orange">Cluster 2 weighted density</li>'
        '<li class="gmm-green">Evidence (sum)</li></ul>'
    )
    details = (
        '<div class="gmm-calculation" aria-label="Posterior calculation">'
        '<div class="gmm-calculation-step">'
        '<h3>Weighted densities at <span data-gmm-observation></span></h3>'
        '<p>Prior × Gaussian density (likelihood)</p>'
        '<dl><div class="gmm-blue"><dt>Cluster 1</dt><dd data-gmm-result="weighted1"></dd></div>'
        '<div class="gmm-orange"><dt>Cluster 2</dt><dd data-gmm-result="weighted2"></dd></div></dl></div>'
        '<div class="gmm-calculation-step gmm-green"><h3>Evidence</h3>'
        '<p>Add the two weighted densities</p><output data-gmm-result="evidence"></output></div>'
        '<div class="gmm-calculation-step">'
        '<h3>Posterior probabilities</h3><p>Weighted density ÷ evidence</p>'
        '<dl><div class="gmm-blue"><dt>Cluster 1</dt><dd data-gmm-result="posterior1"></dd></div>'
        '<div class="gmm-orange"><dt>Cluster 2</dt><dd data-gmm-result="posterior2"></dd></div></dl></div></div>'
        if inspect else ""
    )
    return (
        f'<div class="lesson-example gmm-demo" data-gmm-demo="{key}" data-no-slide-wheel>'
        f'<div class="example-toolbar gmm-toolbar"><label>Preset <select data-gmm-preset>{options}'
        '<option value="" disabled>Custom settings</option></select></label>'
        '<p>Both variances are fixed at 1. <span data-gmm-prior></span></p></div>'
        f'<div class="gmm-controls">{inputs}</div>'
        f'<div class="gmm-panel">{details}<figure>{plot}{legend}</figure></div></div>'
    )


def gaussian_density_demo():
    x_ticks = "".join(
        f'<text class="density-mini-x" x="{58 + 48*(x+5)}" y="188">{x}</text>'
        for x in (-4, -2, 0, 2, 4)
    )
    grid = "".join(
        f'<path class="density-mini-gridline" d="M58 {170 - 220*value:g}H538"/>'
        f'<text class="density-mini-y" x="48" y="{175 - 220*value:g}">{value:.1f}</text>'
        for value in (0, .2, .4, .6)
    )
    return (
        '<figure class="lesson-example gaussian-density-demo" data-gaussian-density-demo data-no-slide-wheel>'
        '<figcaption><strong>Density at the selected point</strong><output data-gaussian-height></output></figcaption>'
        '<svg class="example-plot density-mini" viewBox="0 0 576 219" role="img" aria-label="One-dimensional Gaussian and its density at the selected point">'
        '<path class="plot-axis" d="M58 38V170H538"/>'
        '<text class="density-mini-title" x="58" y="25">Density</text>'
        + grid + x_ticks + '<text class="density-mini-x" x="298" y="211">Feature value x</text>'
        '<polyline class="density-mini-curve"/>'
        '<path class="density-mini-guide"/><circle class="density-mini-point" r="5"/>'
        '</svg><div class="gaussian-density-controls">'
        '<label><span>Point x</span><output></output>'
        '<input type="range" min="-4.5" max="4.5" step="0.1" value="1" aria-label="Point x" data-gaussian-x></label>'
        '<label><span>Variance σ²</span><output></output>'
        '<input type="range" min="0.5" max="4" step="0.1" value="1" aria-label="Variance" data-gaussian-variance></label>'
        '</div><p>Mean fixed at 0. The blue marker shows the curve’s height at x.</p></figure>'
    )


EM_OBSERVATIONS = (-3, -2, -1, .5, 2, 3)
EM_INITIAL_COMPONENTS = ((-1.5, 2.25, .5), (1.5, 2.25, .5))


def em_weighted_density(x, component):
    mean, variance, prior = component
    return prior * exp(-.5 * (x-mean)**2 / variance) / sqrt(2*pi*variance)


def em_example_rounds():
    components = EM_INITIAL_COMPONENTS
    for _ in range(4):
        memberships = []
        for x in EM_OBSERVATIONS:
            contributions = [em_weighted_density(x, component) for component in components]
            total_density = sum(contributions)
            memberships.append([value / total_density for value in contributions])
        updates = []
        for weights in zip(*memberships, strict=True):
            total = sum(weights)
            mean = sum(weight*x for weight, x in zip(weights, EM_OBSERVATIONS, strict=True)) / total
            variance = sum(weight*(x-mean)**2 for weight, x in zip(weights, EM_OBSERVATIONS, strict=True)) / total
            updates.append((mean, variance, total / len(EM_OBSERVATIONS)))
        components = tuple(updates)
        yield memberships, components


def em_rounds():
    observations = EM_OBSERVATIONS
    inspected = 3
    components = EM_INITIAL_COMPONENTS
    memberships = None

    def snapshot(name, detail, phase, calculation=""):
        def x_position(x):
            return 72 + (x+5) * 60

        curves = []
        for k, component in enumerate(components):
            curve = []
            for i in range(121):
                x = -5 + i / 12
                curve.append(f"{x_position(x):.1f},{157-400*em_weighted_density(x, component):.1f}")
            curves.append(f'<polyline class="curve-{k}" points="{" ".join(curve)}"/>')
        samples = []
        for i, x in enumerate(observations):
            position = x_position(x)
            marker = 'em-inspected' if i == inspected else 'em-observation'
            samples.append(f'<circle class="{marker}" cx="{position:g}" cy="157" r="{7 if i == inspected else 4}"/>')
        selected = observations[inspected]
        selected_x = x_position(selected)
        readings = [em_weighted_density(selected, component) for component in components] if phase in {"e-read", "e"} else []
        dots = "".join(f'<circle class="dot-{k}" cx="{selected_x:g}" cy="{157-400*value:g}" r="5"/>'
                       for k, value in enumerate(readings))
        plot = (
            '<svg class="example-plot em-round-plot" viewBox="0 0 720 202" role="img" '
            'aria-label="Two weighted Gaussian curves above the same six observations. The point at x = 0.5 is circled.">'
            '<path class="plot-axis" d="M72 31V157H672"/>'
            '<text class="em-axis-title" x="75" y="24">Weighted density</text>'
            f'<path class="guide" d="M{selected_x:g} 35V157"/>'
            + "".join(curves) + dots + "".join(samples)
            + f'<text x="{selected_x:g}" y="190">Point at x = {fmt(selected)}</text></svg>'
        )
        if phase == "e-read":
            bar = f'<p>Curve heights at x = 0.5. Blue {readings[0]:.4f}, orange {readings[1]:.4f}.</p>'
        elif memberships is None:
            bar = '<p>Next, read the curve heights at the circled point.</p>'
        else:
            a, b = memberships[inspected]
            if phase == "e":
                calculation = f'<p>Blue’s share is {readings[0]:.4f} ÷ ({readings[0]:.4f} + {readings[1]:.4f}) ≈ {a:.1%}.</p>'
            reading_label = "New cluster probabilities" if phase == "e" else "Probabilities kept from the E-step"
            bar = (
                f'<div class="em-membership" style="--share:{a:.3%}" aria-hidden="true"><span></span></div>'
                f'<p>{reading_label} for the circled point. Blue {a:.1%}, orange {b:.1%}.</p>'
            )
        curve_status, membership_status = {
            "start": ("Initial values", "Calculated in the E-step"),
            "e-read": ("Held fixed", "Read heights first"),
            "e": ("Held fixed", "Recomputed"),
            "m-mean": ("Held fixed", "Held fixed"),
            "m": ("Refitted", "Held fixed"),
        }[phase]
        changes = (
            f'<dl class="em-round-changes" data-em-phase="{phase}">'
            f'<div><dt>Curves</dt><dd>{curve_status}</dd></div>'
            f'<div><dt>Cluster probabilities</dt><dd>{membership_status}</dd></div></dl>'
        )
        stats = "".join(
            f'<li><i class="concept-chip chip-{k}"></i><strong>Cluster {k+1}</strong> '
            f'Mean {fmt(mean)}, variance {fmt(variance)}, prior {prior:.1%}</li>'
            for k, (mean, variance, prior) in enumerate(components)
        )
        visual = f'<div class="em-round-visual">{plot}{bar}{calculation}</div>'
        return name, name, detail, visual, changes + f'<ul class="em-round-stats">{stats}</ul>'

    steps = [snapshot("Choose the starting curves", "Start with two Gaussian curves and give each cluster a prior of 50%.", "start")]
    for round_number, (new_memberships, updates) in enumerate(em_example_rounds(), 1):
        if round_number == 1:
            steps.append(snapshot("E-step 1 · Read the curve heights",
                                  "Follow the dashed line to read both curve heights at the circled point. Each height is a prior times a Gaussian density.",
                                  "e-read"))
        memberships = new_memberships
        steps.append(snapshot(f"E-step {round_number} · Find cluster probabilities",
                              "Divide each curve’s height by the sum of both heights. The two probabilities add to 1. Repeat this for all six points.",
                              "e"))
        if round_number == 1:
            weights = [row[0] for row in memberships]
            total = sum(weights)
            weighted_sum = sum(weight*x for weight, x in zip(weights, observations, strict=True))
            mean = updates[0][0]
            steps.append(snapshot("M-step 1 · Find the blue cluster’s new mean",
                                  "Use each point’s blue-cluster probability as its weight. Add the weighted point values and divide by the sum of the weights.",
                                  "m-mean",
                                  f'<p>New blue mean = weighted sum ÷ sum of weights ≈ ({weighted_sum:.3f}) ÷ {total:.3f} ≈ {mean:.3f}.</p>'))
        components = updates
        steps.append(snapshot(f"M-step {round_number} · Refit both curves",
                              "Use the probabilities as weights to update each curve’s mean and variance. Each prior is the average of that cluster’s six probabilities.",
                              "m"))
    return "Training stage", steps


def tree(height):
    def y(value):
        return 220 - value * 24
    return f'''<svg class="example-plot" viewBox="0 0 720 270" aria-hidden="true">
    <path class="curve-2" d="M110 220V172H240V220 M430 220V124H560V220 M175 172V52H495V124"/>
    <line class="guide" x1="45" x2="670" y1="{y(height)}" y2="{y(height)}"/>
    <text x="110" y="253">A</text><text x="240" y="253">B</text>
    <text x="430" y="253">C</text><text x="560" y="253">D</text>
    <text x="690" y="{y(height)+6}">{height}</text></svg>'''


def projection_plot(angle):
    u, v = cos(radians(angle)), sin(radians(angle))
    score = 3 * u + v
    px, py = 340 + 49 * score * u, 150 - 49 * score * v
    arrow_length = min(185, 121 / max(abs(v), .01))
    tx, ty = 340 + arrow_length * u, 150 - arrow_length * v
    arrow = (f'{tx},{ty} {tx-15*u-6*v},{ty+15*v-6*u} '
             f'{tx-15*u+6*v},{ty+15*v+6*u}')
    return f'''<svg class="example-plot" viewBox="0 0 720 300" aria-hidden="true">
    <path class="plot-axis" d="M55 150H665 M340 25V275"/>
    <line class="curve-2" x1="{340-119*u}" y1="{150+119*v}" x2="{tx}" y2="{ty}"/>
    <polygon class="dot-2" points="{arrow}"/>
    <line class="guide" x1="487" y1="101" x2="{px}" y2="{py}"/>
    <circle class="dot-0" cx="487" cy="101" r="8"/><text x="531" y="88">(3, 1)</text>
    <circle class="dot-1" cx="{px}" cy="{py}" r="8"/>
    <text x="650" y="176">X₁</text><text x="367" y="40">X₂</text></svg>'''


def standardization_plot(kind):
    # Same density family before and after shifting and scaling its variable.
    params = {"Gaussian": (1.5, 1.25), "Right-skewed": (2, sqrt(2)), "Two peaks": (0, sqrt(4.64))}
    mu, sigma = params[kind]

    def gaussian(x, loc, scale):
        return exp(-.5 * ((x-loc)/scale)**2) / (sqrt(2*pi)*scale)

    def density(x):
        if kind == "Gaussian":
            return gaussian(x, mu, sigma)
        if kind == "Right-skewed":
            return x*exp(-x) if x >= 0 else 0
        return (gaussian(x, -2, .8) + gaussian(x, 2, .8))/2

    def curve(left, low, high, transformed):
        points = []
        for i in range(121):
            x = low + (high-low)*i/120
            y = sigma * density(mu + sigma*x) if transformed else density(x)
            points.append(f'{left+2.6*i:.1f},{190-270*y:.1f}')
        return " ".join(points)

    return f'''<svg class="example-plot" viewBox="0 0 720 235" aria-hidden="true">
    <path class="plot-axis" d="M25 190H337 M380 190H692"/>
    <polyline class="curve-0" points="{curve(25, -5, 10, False)}"/>
    <polyline class="curve-2" points="{curve(380, -5, 6, True)}"/>
    <text x="181" y="221">Original feature</text><text x="536" y="221">Standardized feature</text></svg>'''


def states(label, values, fn):
    return label, [(str(value), *fn(value)) for value in values]


def mean(center):
    distances = [(x - center) ** 2 for x in (0, 2, 4)]
    return (f'J = {" + ".join(map(fmt, distances))} = {fmt(sum(distances))}',
            'The centroid is at the mean.' if center == 2 else 'Try moving the centroid closer to the mean at 2.',
            axis([(x, str(x), 0, 91) for x in (0, 2, 4)] + [(center, 'Centroid', 1, 57)], (0, 4)))


def assignment_example(equation):
    views = []
    for x in range(7):
        a, b = (x - 1) ** 2, (x - 5) ** 2
        first, second = int(a <= b), int(b < a)
        chosen = 1 if first else 2
        contribution = first * a + second * b
        if a == b:
            detail = "Both squared distances are equal. This example assigns the point to centroid 1 on a tie."
        else:
            detail = f"Centroid {chosen} is closer, so its entry in the membership row is 1."
        calculation = (
            rf"\begin{{aligned}}\|x_i-\mu_1\|^2&=({x}-1)^2={a}\\"
            rf"\|x_i-\mu_2\|^2&=({x}-5)^2={b}\\"
            rf"r_i&=({first},{second})\\"
            r"J_i&=\sum_{k=1}^2 r_{ik}\|x_i-\mu_k\|^2\\"
            rf"&={first}\times {a}+{second}\times {b}={contribution}\end{{aligned}}"
        )
        plot = axis([(1, "Centroid 1", 0, 90), (5, "Centroid 2", 0, 90),
                     (x, f"xᵢ = {x}", 1, 55)], (0, 6))
        views.append((str(x), f"At position {x}, choose cluster {chosen}", detail, plot, equation(calculation)))
    return "Point position", views


def weighted_update_reference(equation):
    formulas = (
        ("Weighted mean", r"\hat{\mu}_k=\frac{\sum_{i=1}^{n}p_{ik}x_i}{\sum_{i=1}^{n}p_{ik}}"),
        ("Weighted variance", r"\hat{\Sigma}_k=\frac{\sum_{i=1}^{n}p_{ik}(x_i-\hat{\mu}_k)^2}{\sum_{i=1}^{n}p_{ik}}"),
        ("Updated prior", r"\hat{\pi}_k=\frac{\sum_{i=1}^{n}p_{ik}}{n}"),
    )
    cards = "".join(f'<div><h3>{label}</h3>{equation(formula)}</div>' for label, formula in formulas)
    return f'<div class="weighted-reference" role="group" aria-label="Reference formulas">{cards}</div>'


def weighted_gaussian_plot(observations, weights, mean, variance, prior):
    sigma = sqrt(variance)

    def xy(x, density=0):
        return 84 + 50 * (x + 5), 226 - 825 * density

    curve = []
    for i in range(141):
        x = -5 + i / 10
        density = prior * exp(-.5 * ((x - mean) / sigma)**2) / (sigma * sqrt(2 * pi))
        plot_x, plot_y = xy(x, density)
        curve.append(f"{plot_x:.2f},{plot_y:.2f}")
    peak_x, peak_y = xy(mean, prior / (sigma * sqrt(2 * pi)))
    left_x, _ = xy(mean - sigma)
    right_x, _ = xy(mean + sigma)
    ticks = "".join(
        f'<text class="weighted-axis-label" x="{xy(x)[0]:g}" y="253">{x}</text>'
        for x in (-4, -2, 6, 8)
    )
    grid = "".join(
        f'<path class="weighted-gridline" d="M84 {xy(0, density)[1]:g}H784"/>'
        f'<text class="weighted-y-tick" x="75" y="{xy(0, density)[1]+5:g}">{density:.1f}</text>'
        for density in (0, .1, .2)
    )
    points = "".join(
        f'<circle class="weighted-observation" cx="{xy(x)[0]:g}" cy="226" r="5"/>'
        f'<text class="weighted-axis-label" x="{xy(x)[0]:g}" y="253">x{subscript} = {x}</text>'
        f'<text class="weighted-membership" x="{xy(x)[0]:g}" y="275">p{subscript}ₖ = {weight:.0%}</text>'
        for x, weight, subscript in zip(observations, weights, ("₁", "₂", "₃"), strict=True)
    )
    curve_points = " ".join(curve)
    description = (f"Prior-weighted Gaussian. Mean {fmt(mean)}, variance {fmt(variance)}, "
                   f"and prior {prior:.1%}. The orange bar extends one standard deviation on each side of the mean.")
    return (
        f'<svg class="example-plot weighted-gaussian" viewBox="0 0 810 310" role="img" aria-label="{escape(description, quote=True)}">'
        f'<path class="plot-axis" d="M84 32V226H784"/>{grid}{ticks}'
        '<text class="weighted-axis-title" x="84" y="23">Weighted density</text>'
        '<text class="weighted-axis-label" x="434" y="303">Feature value x</text>'
        f'<polygon class="weighted-area" points="84,226 {curve_points} 784,226"/>'
        f'<polyline class="curve-2" points="{curve_points}"/>'
        f'<path class="weighted-mean" d="M{peak_x:g} {peak_y:g}V226"/>'
        f'<circle class="dot-0" cx="{peak_x:g}" cy="{peak_y:g}" r="5"/>'
        f'<path class="weighted-spread" d="M{left_x:g} 195v12m0 -6H{right_x:g}m0 -6v12"/>'
        f'<text class="weighted-spread-label" x="{peak_x:g}" y="190">Mean ± 1 standard deviation</text>'
        f'{points}</svg>'
    )


def weighted(w):
    observations = (0, 2, 4)
    weights = (.9, .5, w)
    count = sum(weights)
    weighted_sum = sum(x * weight for x, weight in zip(observations, weights, strict=True))
    mu = weighted_sum / count
    variance = sum(weight * (x - mu)**2 for x, weight in zip(observations, weights, strict=True)) / count
    prior = count / len(observations)
    results = "".join(
        f'<div class="gmm-{color}"><dt>{label}</dt><dd>{value}</dd><dd class="weighted-legend">{detail}</dd></div>'
        for color, label, value, detail in (
            ("blue", "Mean", fmt(mu), "Blue line marks the center"),
            ("orange", "Variance", fmt(variance), f"Standard deviation = {fmt(sqrt(variance))}"),
            ("green", "Prior", f"{prior:.1%}", "Area under the full weighted curve"),
        )
    )
    plot = weighted_gaussian_plot(observations, weights, mu, variance, prior)
    return (
        "Fitted Gaussian for cluster k",
        "The curve shows this cluster’s contribution to the mixture.",
        plot, f'<dl class="weighted-results">{results}</dl>',
    )


def weighted_update_example():
    return "Change membership p₃ₖ for x₃ = 4", [
        (f"{w:.0%}", *weighted(w)) for w in (.1, .3, .5, .7, .9)
    ]


LINKAGE_GROUPS = ((0, 2), (5, 9))
LINKAGE_METHODS = {
    "complete-link": ("Complete", "Use the farthest pair."),
    "single-link": ("Single", "Use the nearest pair."),
    "average-link": ("Average", "Average all four cross-cluster distances."),
    "centroid-link": ("Centroid", "Measure the distance between the two means."),
}


def result(headline, detail):
    return headline, detail, ""


def cut(height, partitions):
    merged = sum(height >= level for level in (2, 4, 7))
    groups = 4 - merged
    return (f'{groups} {"group" if groups == 1 else "groups"}',
            partitions[merged], tree(height))


PROOF = [
    ("Start from the sample variance", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n(u_1^\top x_i-u_1^\top\bar x)^2",
     "Each scalar score is compared with the mean score."),
    ("Write the square as a product", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n(u_1^\top x_i-u_1^\top\bar x)(u_1^\top x_i-u_1^\top\bar x)",
     "The two factors are the same scalar. One copy can be transposed without changing its value."),
    ("Group the centered vectors", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n u_1^\top(x_i-\bar x)(x_i-\bar x)^\top u_1",
     "The centered vector and its transpose form an outer product."),
    ("Factor out the direction", r"s_{u_1}=u_1^\top\left(\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)(x_i-\bar x)^\top\right)u_1",
     "The direction is constant across observations, so it moves outside the sum."),
    ("Recognize the covariance matrix", r"s_{u_1}=u_1^\top S u_1",
     "The expression in parentheses is the sample covariance matrix S."),
]



def concept_plot(label, body, width=360, height=200):
    return (f'<svg class="concept-plot" viewBox="0 0 {width} {height}" role="img" '
            f'aria-label="{escape(label, quote=True)}">{body}</svg>')


def concept_point(x, y, color, radius=4.5):
    return f'<circle class="concept-p{color}" cx="{x:g}" cy="{y:g}" r="{radius:g}"/>'


def concept_card(title, description, visual=""):
    return (f'<article class="concept-card">{visual}<div class="concept-copy">'
            f'<h3>{escape(title)}</h3><p>{escape(description)}</p></div></article>')


def concept_grid(*cards):
    return f'<div class="concept-grid concept-columns-{len(cards)}">{"".join(cards)}</div>'


def latent_labels_cue():
    columns = []
    for x, subscript in zip((218, 314, 410), "₁₂₃", strict=True):
        columns.append(
            f'<text class="concept-hint" x="{x}" y="47" text-anchor="middle">x{subscript}</text>'
            f'<path class="concept-dash" d="M{x} 56V89"/>'
            f'<text class="concept-hint" x="{x}" y="110" text-anchor="middle">z{subscript} = ?</text>'
        )
    return concept_plot(
        "Each observed point x has one hidden label z with the same index. The second pair is highlighted.",
        '<rect class="concept-p2" x="273" y="23" width="82" height="104" rx="8" opacity=".15"/>'
        '<text class="concept-hint" x="24" y="47">Observed points</text>'
        '<text class="concept-hint" x="24" y="110">Hidden labels</text>' + "".join(columns),
        480, 148,
    )


def nested_groups_cue():
    groups = []
    for color, center in enumerate((126, 354)):
        groups.append(f'<ellipse class="concept-contour concept-stroke-{color}" cx="{center}" cy="78" rx="94" ry="49"/>')
        for x in (center - 44, center + 44):
            groups.append(f'<ellipse class="concept-dash" cx="{x}" cy="78" rx="30" ry="26"/>')
            groups.extend((concept_point(x - 9, 72, color), concept_point(x + 9, 84, color)))
    return concept_plot(
        "Two broad clusters, each containing two smaller clusters. Solid outlines show the broad groups and dashed outlines show the smaller groups.",
        "".join(groups)
        + '<path class="concept-contour concept-stroke-0" d="M75 151h28"/>'
        '<text class="concept-hint" x="112" y="156">2 broad groups</text>'
        '<path class="concept-dash" d="M257 151h28"/>'
        '<text class="concept-hint" x="294" y="156">4 smaller groups</text>',
        480, 174,
    )


def four_leaf_cue(show_gap=False):
    tree = '<path class="concept-contour concept-stroke-0" d="M92 156V124H178V156 M302 156V92H388V156 M135 124V44H345V92"/>'
    leaves = "".join(
        concept_point(x, 156, "neutral", 4)
        + f'<text class="concept-hint" x="{x}" y="177" text-anchor="middle">{name}</text>'
        for x, name in zip((92, 178, 302, 388), "ABCD", strict=True)
    )
    if show_gap:
        return concept_plot(
            "The last two merges happen at heights 4 and 7. A cut at 5 or 6 leaves the same clusters, A with B and C with D.",
            '<rect class="concept-p2" x="65" y="44" width="353" height="48" opacity=".17"/>'
            + tree + leaves
            + '<path class="concept-dash" d="M65 60H418 M65 76H418"/>'
            '<text class="concept-hint" x="54" y="65" text-anchor="end">6</text>'
            '<text class="concept-hint" x="54" y="81" text-anchor="end">5</text>'
            '<text class="concept-hint" x="240" y="28" text-anchor="middle">Same two groups at both cuts</text>'
            '<text class="concept-hint" x="430" y="49">7</text>'
            '<text class="concept-hint" x="430" y="97">4</text>',
            480, 192,
        )
    return concept_plot(
        "A is a leaf. The branch over C and D groups those two observations. The root contains A, B, C and D.",
        tree + leaves + concept_point(240, 44, 2, 4) + concept_point(345, 92, 1, 4)
        + '<text class="concept-hint" x="240" y="28" text-anchor="middle">Root · A, B, C, D</text>'
        '<text class="concept-hint" x="356" y="80">Branch · C, D</text>'
        '<text class="concept-hint" x="80" y="161" text-anchor="end">Leaf</text>',
        480, 192,
    )


def cut_comparison_cue():
    leaves = "".join(
        f'<text class="concept-hint" x="{x}" y="185" text-anchor="middle">{name}</text>'
        for x, name in zip((53, 91, 129, 167, 277, 315, 353, 391), "ABCDABCD", strict=True)
    )
    return concept_plot(
        "A shared cut at 3.5 gives two groups with single linkage and three with complete linkage on the same four points.",
        '<text class="concept-hint" x="110" y="23" text-anchor="middle">Single linkage</text>'
        '<text class="concept-hint" x="334" y="23" text-anchor="middle">Complete linkage</text>'
        '<path class="concept-contour concept-stroke-0" d="M53 166V136H91V166 M72 136V121H129V166 M101 121V106H167V166"/>'
        '<path class="concept-contour concept-stroke-1" d="M277 166V136H315V166 M353 166V106H391V166 M296 136V31H372V106"/>'
        '<path class="concept-dash" d="M28 113.5H416"/>'
        '<text class="concept-hint" x="222" y="103" text-anchor="middle">Cut at 3.5</text>'
        + leaves
        + '<text class="concept-hint" x="110" y="210" text-anchor="middle">2 groups</text>'
        '<text class="concept-hint" x="334" y="210" text-anchor="middle">3 groups</text>',
        444, 226,
    )


def merge_height_cue():
    return concept_plot(
        "A and B merge at height 1. Their group joins C at height 3, the first branch shared by B and C. "
        "The original distance from B at 1 to C at 3 is 2.",
        '<path class="concept-axis" d="M61 44V134 M56 44H66 M56 104H66 M56 134H66"/>'
        '<path class="concept-dash" d="M67 44H161"/>'
        '<path class="concept-axis" d="M106 134V104H216V134 M161 104V44 M436 44V134"/>'
        '<path class="concept-line concept-stroke-1" d="M161 44H436"/>'
        '<text class="concept-hint" x="298" y="27" text-anchor="middle">First branch shared by B and C</text>'
        '<text class="concept-hint" x="19" y="90" text-anchor="middle" transform="rotate(-90 19 90)">Merge height</text>'
        '<text class="concept-hint" x="49" y="49" text-anchor="end">3</text>'
        '<text class="concept-hint" x="49" y="109" text-anchor="end">1</text>'
        '<text class="concept-hint" x="49" y="139" text-anchor="end">0</text>'
        + concept_point(106, 134, "neutral", 4) + concept_point(216, 134, 1, 4) + concept_point(436, 134, 1, 4)
        + '<text class="concept-hint" x="106" y="154" text-anchor="middle">A</text>'
        '<text class="concept-hint" x="216" y="154" text-anchor="middle">B</text>'
        '<text class="concept-hint" x="436" y="154" text-anchor="middle">C</text>'
        '<path class="concept-axis" d="M89 179H453 M106 175V183 M216 175V183 M436 175V183"/>'
        '<text class="concept-hint" x="77" y="184" text-anchor="end">Position</text>'
        '<text class="concept-hint" x="106" y="199" text-anchor="middle">0</text>'
        '<text class="concept-hint" x="216" y="199" text-anchor="middle">1</text>'
        '<text class="concept-hint" x="436" y="199" text-anchor="middle">3</text>'
        '<path class="concept-axis" d="M216 205V211H436V205"/>'
        '<text class="concept-hint" x="326" y="231" text-anchor="middle">Point distance B to C = 2</text>',
        480, 245,
    )


def em_likelihood_comparison(equation):
    heights = (0.12, 0.20)
    variance = .49
    prior = .5
    peak = prior / sqrt(2*pi*variance)
    components = tuple(
        (direction * sqrt(2*variance*log(peak / height)), variance, prior)
        for direction, height in zip((-1, 1), heights, strict=True)
    )
    point_x = 292
    baseline = 132
    density_scale = 320
    curves = []
    for k, component in enumerate(components):
        points = []
        for i in range(-65, 66):
            x = i / 20
            y = baseline - density_scale*em_weighted_density(x, component)
            points.append(f"{point_x+76*x:.1f},{y:.1f}")
        curves.append(f'<polyline class="concept-line concept-stroke-{k}" points="{" ".join(points)}"/>')

    axes_and_point = (
        f'<path class="concept-axis" d="M45 32V{baseline}H539"/>'
        f'<path class="concept-dash" d="M{point_x} 32V{baseline}"/>'
        '<text class="concept-hint" x="45" y="23">Prior × Gaussian density</text>'
    )
    blue_y, orange_y = (baseline - density_scale*height for height in heights)
    blue = (
        concept_point(point_x, blue_y, 0, 5)
        + f'<path class="concept-stroke-0" d="M{point_x+6} {blue_y:g}h16"/>'
        + f'<text class="concept-hint" x="{point_x+26}" y="{blue_y+5:g}">Blue {heights[0]:.2f}</text>'
    )
    orange = (
        concept_point(point_x, orange_y, 1, 5)
        + f'<path class="concept-stroke-1" d="M{point_x-6} {orange_y+3:g}l-16 8"/>'
        + f'<text class="concept-hint" x="{point_x-26}" y="{orange_y+15:g}" text-anchor="end">Orange {heights[1]:.2f}</text>'
    )
    point = concept_point(point_x, baseline, "neutral", 4) + (
        f'<text class="concept-hint" x="{point_x}" y="155" text-anchor="middle">Observed point xᵢ</text>'
    )
    known_plot = concept_plot(
        "The observed point has a known blue cluster label. The blue curve contributes 0.12 at the point, and the orange curve is muted.",
        axes_and_point + f'<g opacity=".28">{curves[1]}</g>' + curves[0] + blue + point,
        580, 166,
    )
    hidden_plot = concept_plot(
        "At the same observed point, the blue curve contributes 0.12 and the orange curve contributes 0.20.",
        axes_and_point + "".join(curves) + blue + orange + point,
        580, 166,
    )

    def card(title, description, plot, calculation):
        return (f'<article class="concept-card">{plot}<div class="concept-copy">'
                f'<h3>{title}</h3><p>{description}</p>{equation(calculation)}</div></article>')

    blue_height, orange_height = heights
    return concept_grid(
        card("Complete data · Blue label known",
             "We see the point and its blue label, so we use the blue contribution.", known_plot,
             rf"p(x_i,\text{{blue}}\mid\theta)={blue_height:.2f}"),
        card("Observed data · Point only",
             "Either cluster could have produced the point, so we add both contributions.", hidden_plot,
             rf"p(x_i\mid\theta)={blue_height:.2f}+{orange_height:.2f}={sum(heights):.2f}"),
    )


def em_model_comparison():
    *_, (_, fitted) = em_example_rounds()
    positions = [i / 12 for i in range(-60, 61)]
    axes = '<path class="concept-axis" d="M42 40V140H542"/>'

    def curve(components, style):
        points = []
        for x in positions:
            density = sum(em_weighted_density(x, component) for component in components)
            points.append(f"{292 + 50*x:.1f},{140 - 320*density:.1f}")
        return f'<polyline class="{style}" points="{" ".join(points)}"/>'

    def legend(x, label, style):
        return (f'<line class="{style}" x1="{x}" x2="{x+22}" y1="23" y2="23"/>'
                f'<text class="concept-hint" x="{x+30}" y="28">{label}</text>')

    fitted_curve = curve(fitted, "concept-line concept-stroke-2")
    model_plot = concept_plot(
        "Density of a fitted Gaussian mixture. The green line is the sum of the blue and orange weighted curves.",
        axes + curve(fitted[:1], "concept-line concept-stroke-0") + curve(fitted[1:], "concept-line concept-stroke-1")
        + fitted_curve + legend(42, "Cluster 1", "concept-line concept-stroke-0")
        + legend(183, "Cluster 2", "concept-line concept-stroke-1")
        + legend(324, "Mixture density", "concept-line concept-stroke-2"),
        580, 172,
    )
    fitting_plot = concept_plot(
        "The initial and fitted mixture densities above the same six observed points. The fitted density has two distinct peaks.",
        axes + fitted_curve + curve(EM_INITIAL_COMPONENTS, "concept-dash")
        + "".join(concept_point(292+50*x, 140, "neutral", 4) for x in EM_OBSERVATIONS)
        + legend(42, "Initial mixture", "concept-dash") + legend(246, "Mixture fitted by EM", "concept-line concept-stroke-2")
        + '<text class="concept-hint" x="292" y="162" text-anchor="middle">Observed points</text>',
        580, 172,
    )
    return concept_grid(
        concept_card("Gaussian mixture · The model",
                     "The blue and orange curves show what each cluster contributes. Their sum gives the green mixture density.",
                     model_plot),
        concept_card("Expectation–Maximization · The fitting method",
                     "EM uses the observed points to learn the center, spread and prior of each Gaussian. The green curve shows the fitted mixture.",
                     fitting_plot),
    )



HIERARCHY_POINTS = {"A": (0, 0), "B": (2, 1), "C": (5, 4), "D": (9, 2)}
HIERARCHY_RULES = tuple(name for name, _ in LINKAGE_METHODS.values())


def feature_position(x, y):
    return 55 + 44*x, 242 - 44*y


def hierarchy_plane(label, content):
    grid = []
    for value in range(11):
        x, _ = feature_position(value, 0)
        grid.append(f'<path class="concept-gridline" d="M{x} 22V242"/>')
        if value % 2 == 0:
            grid.append(f'<text class="concept-hint" x="{x}" y="265" text-anchor="middle">{value}</text>')
    for value in range(1, 6):
        _, y = feature_position(0, value)
        grid.append(f'<path class="concept-gridline" d="M55 {y}H495"/>')
        grid.append(f'<text class="concept-hint" x="42" y="{y+5}" text-anchor="end">{value}</text>')
    axes = ('<path class="concept-axis" d="M55 22V242H495"/>'
            '<text class="concept-hint" x="27" y="126" text-anchor="middle" transform="rotate(-90 27 126)">Feature 2</text>'
            '<text class="concept-hint" x="275" y="289" text-anchor="middle">Feature 1</text>')

    return concept_plot(label, "".join(grid) + axes + content, 540, 303)


def first_merge_example(equation):
    points = HIERARCHY_POINTS
    pairs = list(combinations(points, 2))
    closest = min(pairs, key=lambda pair: dist(points[pair[0]], points[pair[1]]))

    views = []
    for a, b in pairs:
        ax, ay = points[a]
        bx, by = points[b]
        x1, y1 = feature_position(ax, ay)
        x2, y2 = feature_position(bx, by)
        dx, dy = bx - ax, by - ay
        size_squared = dx**2 + dy**2
        distance = sqrt(size_squared)
        answer = str(int(distance)) if distance.is_integer() else rf"\sqrt{{{size_squared}}}\approx {distance:.2f}"
        formula = (
            rf"\begin{{aligned}}d({a},{b})&=\sqrt{{({bx}-{ax})^2+({by}-{ay})^2}}\\"
            rf"&={answer}\end{{aligned}}"
        )
        triangle = (
            f'<path class="concept-dash" d="M{x1} {y1}H{x2}V{y2}"/>'
            f'<path class="concept-line concept-stroke-2 first-merge-distance" d="M{x1} {y1}L{x2} {y2}"/>'
            f'<text class="concept-hint first-merge-guide" x="{(x1+x2)/2}" y="{y1+20}" text-anchor="middle">{dx} across</text>'
            f'<text class="concept-hint first-merge-guide" x="{x2+10}" y="{(y1+y2)/2+5}">{abs(dy)} {"up" if dy > 0 else "down"}</text>'
        )
        markers = []
        for name, point in points.items():
            px, py = feature_position(*point)
            active = name in (a, b)
            markers.append(concept_point(px, py, 2 if active else 0, 6.5 if active else 5))
            markers.append(f'<text class="concept-hint first-merge-guide" x="{px-10}" y="{py-10}" text-anchor="end">{name}</text>')

        explanation = ("This is the closest pair, so these two clusters merge first."
                       if (a, b) == closest else "This straight-line distance is longer than the shortest one.")
        plot = hierarchy_plane(
            f"Four singleton clusters. Selected pair {a} at {points[a]} and {b} at {points[b]}. "
            f"The solid segment is the straight-line distance. The dashed segments show the changes in the two features.",
            triangle + "".join(markers))
        views.append((f"{a} and {b}", f"{a} {points[a]} and {b} {points[b]}", explanation, plot, equation(formula)))
    return "Compare a pair", views



def cluster_mean(cluster):
    return tuple(sum(values) / len(cluster) for values in zip(*(HIERARCHY_POINTS[name] for name in cluster)))


def linkage_measure(method, first, second):
    pairs = [(HIERARCHY_POINTS[a], HIERARCHY_POINTS[b]) for a in first for b in second]
    distances = [dist(a, b) for a, b in pairs]
    if len(pairs) == 1:
        return distances[0], f"d({first[0]}, {second[0]})", pairs
    if method == "Centroid":
        means = cluster_mean(first), cluster_mean(second)
        labels = [f"mean of {' and '.join(group)}" if len(group) > 1 else group[0] for group in (first, second)]
        return dist(*means), f"d({', '.join(labels)})", [means]

    values = ", ".join(f"{distance:.2f}" for distance in distances)
    if method == "Average":
        return sum(distances) / len(distances), f"mean({values})", pairs
    choose = max if method == "Complete" else min
    distance = choose(distances)
    return distance, f"{choose.__name__}({values})", [pairs[distances.index(distance)]]


def cluster_label(cluster):
    return "{" + ", ".join(cluster) + "}"


def linkage_plane(clusters, segments, faint_segments, show_means, label):
    def lines(pairs, style):
        return "".join(
            f'<path class="{style}" d="M{x1:g} {y1:g}L{x2:g} {y2:g}"/>'
            for (x1, y1), (x2, y2) in
            ((feature_position(*a), feature_position(*b)) for a, b in pairs)
        )

    marks = []
    for cluster, color in zip(clusters, (0, 1, "neutral")):
        for name in cluster:
            x, y = feature_position(*HIERARCHY_POINTS[name])
            marks.append(concept_point(x, y, color, 6))
            marks.append(f'<text class="concept-hint hierarchy-plot-label" x="{x-9}" y="{y-11}" text-anchor="end">{name}</text>')
        if show_means and len(cluster) > 1:
            x, y = feature_position(*cluster_mean(cluster))
            marks.append(f'<path class="hierarchy-centroid concept-stroke-{color}" d="M{x:g} {y-7:g}l7 7-7 7-7-7Z"/>')

    background = lines(faint_segments, "concept-dash hierarchy-other")
    foreground = lines(segments, "concept-line concept-stroke-2 hierarchy-measure")
    return hierarchy_plane(label, background + foreground + "".join(marks))


def linkage_example():
    first, second = ("A", "B"), ("C", "D")
    explanations = {
        "Complete": "Use the longest of the four distances. The solid line joins A and D.",
        "Single": "Use the shortest of the four distances. The solid line joins B and C.",
        "Average": "Give all four segments the same weight.",
        "Centroid": "Measure between the two diamonds. Each diamond marks the mean of one cluster.",
    }
    pair_distances = "".join(
        f"<span>{a}–{b} <strong>{dist(HIERARCHY_POINTS[a], HIERARCHY_POINTS[b]):.2f}</strong></span>"
        for a in first for b in second
    )
    views = []
    for method in HIERARCHY_RULES:
        value, calculation, segments = linkage_measure(method, first, second)
        other = [(HIERARCHY_POINTS[a], HIERARCHY_POINTS[b]) for a in first for b in second
                 if (HIERARCHY_POINTS[a], HIERARCHY_POINTS[b]) not in segments]
        centroid = method == "Centroid"
        if centroid:
            left, right = cluster_mean(first), cluster_mean(second)
            calculation = f"d(({left[0]:g}, {left[1]:g}), ({right[0]:g}, {right[1]:g}))"
        plot = linkage_plane((first, second), segments, [] if centroid else other, centroid,
                             f"{method} linkage. Blue points A and B form one cluster. Orange points C and D form the other. "
                             + explanations[method])
        work = f'<p class="hierarchy-calculation">{calculation} ≈ <strong>{value:.2f}</strong></p>'
        if not centroid:
            work += f'<div class="hierarchy-pair-distances" aria-label="Point-to-point distances">{pair_distances}</div>'
        views.append((method, f"{method} distance ≈ {value:.2f}", explanations[method], plot, work))
    return "Linkage rule", views


def next_merge_example():
    clusters = (("A", "B"), ("C",), ("D",))
    pairs = list(combinations(clusters, 2))
    views = []
    for method in HIERARCHY_RULES:
        measures = [linkage_measure(method, first, second) for first, second in pairs]
        winner = min(range(len(measures)), key=lambda index: measures[index][0])
        first, second = map(cluster_label, pairs[winner])
        rows = []
        faint_segments = []
        for index, ((left, right), (value, calculation, segments)) in enumerate(zip(pairs, measures)):
            winning = index == winner
            if not winning:
                faint_segments.extend(segments)
            row_class = ' class="hierarchy-winner"' if winning else ""
            rows.append(
                f'<tr{row_class}>'
                f'<th scope="row">{cluster_label(left)} and {cluster_label(right)}</th>'
                f'<td>{calculation}</td><td>{value:.2f}{" <strong>Smallest</strong>" if winning else ""}</td></tr>'
            )
        plot = linkage_plane(clusters, measures[winner][2], faint_segments, method == "Centroid",
                             f"Three clusters before the next merge. The solid lines highlight {first} and {second}, the closest clusters by {method.lower()} linkage.")
        table = ('<table class="hierarchy-candidates" aria-label="All candidate linkage distances, rounded to two decimals">'
                 '<thead><tr><th scope="col">Cluster pair</th><th scope="col">Calculation</th>'
                 '<th scope="col">Distance</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>')
        detail = ("The solid line highlights the smallest distance. Dashed lines show the other comparisons."
                  if method != "Average" else
                  "The solid line marks the winning merge. The dashed lines show the point pairs averaged for the other candidates.")
        views.append((method, f"Merge {first} and {second}", detail, plot, table))
    return "Linkage rule", views



def voronoi_markup():
    horizontal = "".join(
        f'<path class="concept-gridline" d="M62 {332-50*tick}H562"/>'
        for tick in range(1, 6)
    )
    vertical = "".join(
        f'<path class="concept-gridline" d="M{62+50*tick} 32V332"/>'
        for tick in range(1, 10)
    )
    x_ticks = "".join(
        f'<text class="concept-hint" x="{62+50*tick}" y="354" text-anchor="middle">{tick}</text>'
        for tick in range(0, 11, 2)
    )
    y_ticks = "".join(
        f'<text class="concept-hint" x="48" y="{337-50*tick}" text-anchor="end">{tick}</text>'
        for tick in range(2, 7, 2)
    )
    axes = ('<path class="concept-axis" d="M62 32V332H562"/>'
            '<text class="concept-hint" x="312" y="376" text-anchor="middle">Feature 1</text>'
            '<text class="concept-hint" transform="translate(24 182) rotate(-90)" text-anchor="middle">Feature 2</text>')
    cells = "".join(f'<polygon data-voronoi-cell class="voronoi-color-{i}"/>' for i in range(1, 4))
    guides = "".join(f'<line data-voronoi-guide class="voronoi-color-{i}"/>' for i in range(1, 4))
    centers = "".join(
        f'<g data-voronoi-marker="{i}" class="voronoi-color-{i}" role="group" tabindex="0">'
        f'<circle r="13"/><text y="5" text-anchor="middle">{i}</text></g>'
        for i in range(1, 4)
    )
    distances = "".join(
        f'<div data-voronoi-distance class="voronoi-color-{i}">'
        f'<dt><i aria-hidden="true"></i>Centroid {i}</dt><dd></dd></div>'
        for i in range(1, 4)
    )
    return (
        '<div class="lesson-example voronoi-demo" data-voronoi data-no-slide-wheel>'
        '<div class="voronoi-layout">'
        '<svg class="concept-plot" viewBox="0 0 624 388" role="group" aria-label="Interactive Voronoi diagram" data-prevent-swipe>'
        '<rect x="62" y="32" width="500" height="300" class="voronoi-area"/>'
        + cells + horizontal + vertical + axes + x_ticks + y_ticks + guides + centers
        + '<g data-voronoi-marker="0" role="group" tabindex="0"><path d="M0 -9L9 0 0 9-9 0Z"/></g></svg>'
        '<div class="voronoi-readout"><p>Drag the white diamond across a boundary to see its cluster change. Move a centroid to redraw the cells.</p>'
        '<div class="voronoi-result" aria-live="polite"><span data-voronoi-point></span><strong data-voronoi-result></strong></div>'
        '<p class="voronoi-distance-label">Distance from the point</p><dl class="voronoi-distances" aria-label="Distances from the point">' + distances + '</dl>'
        '<div class="example-toolbar voronoi-actions"><button type="button" data-voronoi-tie>Show a boundary tie</button>'
        '<button type="button" data-voronoi-reset>Reset</button></div></div></div></div>'
    )


def linkage_diagram(key, labels=False, plot_label=None):
    left, right = LINKAGE_GROUPS
    pairs = [(a, b) for a in left for b in right]
    means = [sum(group) / len(group) for group in LINKAGE_GROUPS]
    selected = {
        "complete-link": [(min(left), max(right))],
        "single-link": [(max(left), min(right))],
        "average-link": pairs,
        "centroid-link": [tuple(means)],
    }[key]

    def pos(x):
        return 48 + 44*x

    def arc(pair, muted=False):
        a, b = pair
        midpoint = (pos(a) + pos(b)) / 2
        peak = 124 - 8*(b-a)
        kind = ' linkage-arc-muted' if muted else ''
        path = (f'<path class="linkage-arc{kind}" d="M{pos(a):g} 142 '
                f'Q{midpoint:g} {2*peak-142:g} {pos(b):g} 142"/>')
        label = (f'<text class="linkage-distance" x="{midpoint:g}" y="{peak-7:g}">{b-a:g}</text>'
                 if labels and not muted else "")
        return path, label

    paths = ['<path class="concept-axis" d="M24 142H468"/>']
    if labels and key in {"complete-link", "single-link"}:
        paths.extend(arc(pair, muted=True)[0] for pair in pairs if pair not in selected)
    active = [arc(pair) for pair in selected]
    paths.extend(path for path, _ in active)
    paths.extend(label for _, label in active)
    for k, group in enumerate(LINKAGE_GROUPS):
        for x in group:
            paths.append(concept_point(pos(x), 142, k, 6))
            paths.append(f'<text class="linkage-position" x="{pos(x):g}" y="168">{x}</text>')
    if key == "centroid-link":
        for k, mean in enumerate(means):
            x = pos(mean)
            paths.append(f'<path class="linkage-mean concept-stroke-{k}" d="M{x:g} 134l8 8 -8 8 -8 -8Z"/>')
            paths.append(f'<text class="linkage-position" x="{x:g}" y="126">Mean {mean:g}</text>')
    name, description = LINKAGE_METHODS[key]
    distances = ", ".join(f"{b-a:g}" for a, b in selected)
    return concept_plot(plot_label or f"{name} linkage between points 0 and 2 and points 5 and 9. {description} Shown distances: {distances}.",
                        "".join(paths), 492, 183)


def linkage_overview():
    cards = [concept_card(name, detail, linkage_diagram(key)) for key, (name, detail) in LINKAGE_METHODS.items()]
    return f'<div class="linkage-overview">{concept_grid(*cards)}</div>'


def linkage_worked(key, formula, equation):
    left, right = LINKAGE_GROUPS
    distances = [b-a for a in left for b in right]
    values = ",".join(map(str, distances))
    total = "+".join(map(str, distances))
    count = len(distances)
    first, second = [sum(group) / len(group) for group in LINKAGE_GROUPS]
    calculation = {
        "complete-link": rf"\max({values})={max(distances)}",
        "single-link": rf"\min({values})={min(distances)}",
        "average-link": rf"\frac{{{total}}}{{{count}}}={sum(distances)/count:g}",
        "centroid-link": (
            r"\begin{gathered}"
            rf"\mu_k=\frac{{{left[0]}+{left[1]}}}{{2}}={first:g},\qquad"
            rf"\mu_{{k^{{\prime}}}}=\frac{{{right[0]}+{right[1]}}}{{2}}={second:g}\\"
            rf"|{first:g}-{second:g}|={abs(first-second):g}\end{{gathered}}"
        ),
    }[key]
    return (
        '<div class="linkage-worked">'
        f'<figure class="concept-card">{linkage_diagram(key, labels=True)}'
        '<figcaption><span class="linkage-key"><i class="concept-chip chip-0"></i>Blue cluster</span>'
        '<span class="linkage-key"><i class="concept-chip chip-1"></i>Orange cluster</span></figcaption></figure>'
        '<div class="concept-card linkage-formulas">'
        f'<div><h3>Rule</h3>{equation(formula)}</div>'
        f'<div class="linkage-substitution"><h3>For these points</h3>{equation(calculation)}</div>'
        '</div></div>'
    )


def total_probability(equation):
    genres = (("Pop", 60, 50), ("Rock", 40, 25))
    routes = []
    counts = []
    for genre, songs, rate in genres:
        count = songs * rate // 100
        counts.append(count)
        routes.append(
            f'<article class="probability-route"><h3>{genre}</h3>'
            f'<p><strong>{songs} of the 100</strong> songs</p>'
            f'<p>{rate}% of these run under three minutes</p>'
            f'<div class="probability-bar" aria-hidden="true" style="--short-song-rate:{rate}%"><span></span></div>'
            f'{equation(rf"{songs}\times{rate / 100:g}={count}")}</article>'
        )
    worked = equation(rf"\mathbb P(E)=\frac{{{counts[0]}+{counts[1]}}}{{100}}=\frac{{{sum(counts)}}}{{100}}={sum(counts)}\%")
    general = equation(r"\mathbb P(E)=\sum_{k=1}^K\mathbb P(Y=k)\,\mathbb P(E\mid Y=k)")
    return (
        '<div class="total-probability">'
        '<p class="probability-question">Pick a song at random from a 100-song playlist. Each is labeled pop or rock. '
        'What’s the chance it runs under three minutes?</p>'
        + concept_grid(*routes)
        + '<div class="probability-result"><div class="probability-overall">'
        f'<h3>Chance a random song is under three minutes</h3>{worked}</div>'
        f'<div><p>Multiply each genre’s share by its short-song rate, then add</p>{general}'
        '<p><var>E</var> means the song is under three minutes. <var>Y</var> is its genre.</p></div></div></div>'
    )


def training_loop(equation):
    def contribution(index):
        return (
            rf"\class{{loop-parameter}}{{\pi_{index}}}\mathcal N"
            rf"(x_i;\class{{loop-parameter}}{{\mu_{index}}},\class{{loop-parameter}}{{\Sigma_{index}}})"
        )

    p = r"\class{loop-membership}{p_{ik}}"
    posterior = rf"p_{{ik}}=\frac{{{contribution('k')}}}{{\sum_{{y=1}}^K{contribution('y')}}}"
    weighted_count = rf"\sum_{{i=1}}^n {p}"
    updates = (
        r"\begin{aligned}"
        rf"\hat\mu_k&=\frac{{{weighted_count}x_i}}{{{weighted_count}}}\\"
        rf"\hat\Sigma_k&=\frac{{{weighted_count}(x_i-\mu_k)(x_i-\mu_k)^\top}}{{{weighted_count}}}\\"
        rf"\hat\pi_k&=\frac{{{weighted_count}}}{{n}}"
        r"\end{aligned}"
    )
    return (
        '<div class="training-loop">'
        '<ol aria-label="Circular dependency between parameters and posteriors">'
        f'<li><h3>Find the cluster probabilities</h3>{equation(posterior)}'
        '<p>Use the current <strong class="loop-parameter">priors, means, and covariances</strong> in Bayes’ rule.</p></li>'
        f'<li><h3>Update the Gaussian mixture</h3>{equation(updates)}'
        '<p>Use the same <strong class="loop-membership">cluster probabilities</strong> as weights in all three updates.</p></li>'
        '</ol><p class="training-return"><span aria-hidden="true">↶</span> Use the updated parameters to find the probabilities again.</p></div>'
    )


def hierarchy_applications():
    cases = (
        ("Customer support", "Compare requests by the similarity of their text.",
         "Route broad issues to the right team.", "Split billing issues into refunds and invoice questions."),
        ("Product catalogues", "Compare products by their attributes.",
         "Explore broad families such as footwear.", "Separate closely related types such as road and trail shoes."),
        ("Environmental monitoring", "Compare river sites by their water measurements.",
         "Identify groups of sites with similar overall profiles.", "Look for subgroups within a region with different nutrient levels."),
    )
    cards = []
    for heading, inputs, broad, fine in cases:
        cards.append(
            f'<article class="concept-card"><div class="concept-copy"><h3>{heading}</h3><p>{inputs}</p></div>'
            f'<dl class="hierarchy-levels"><div><dt>Broad groups</dt><dd>{broad}</dd></div>'
            f'<div><dt>Finer groups</dt><dd>{fine}</dd></div></dl></article>'
        )
    return '<div class="hierarchy-applications">' + concept_grid(*cards) + '</div>'


def hard_membership():
    return concept_plot(
        "The selected point is nearer centroid 1, so it is assigned to cluster 1.",
        '<rect x="35" y="30" width="415" height="130" rx="10" fill="#88b7ff" fill-opacity=".1"/>'
        '<rect x="450" y="30" width="415" height="130" rx="10" fill="#ffad76" fill-opacity=".1"/>'
        '<path class="concept-axis" d="M35 127H865"/>'
        '<path class="concept-dash" d="M450 30V160"/>'
        '<text class="concept-hint" x="450" y="23" text-anchor="middle">Halfway between the centroids</text>'
        '<path class="concept-line concept-stroke-0" d="M200 107H385"/>'
        '<path class="concept-line concept-stroke-1" d="M385 107H700"/>'
        '<text class="concept-hint" x="292" y="94" text-anchor="middle">Shorter distance</text>'
        '<text class="concept-hint" x="542" y="94" text-anchor="middle">Longer distance</text>'
        '<path class="concept-cross concept-stroke-0" d="M193 120l14 14m0 -14l-14 14"/>'
        '<path class="concept-cross concept-stroke-1" d="M693 120l14 14m0 -14l-14 14"/>'
        '<circle class="concept-p0" stroke="#f1f7ff" stroke-width="2" cx="385" cy="127" r="8"/>'
        '<text class="concept-hint" x="200" y="185" text-anchor="middle">Centroid 1</text>'
        '<text class="concept-hint" x="385" y="185" text-anchor="middle">Selected point</text>'
        '<text class="concept-hint" x="700" y="185" text-anchor="middle">Centroid 2</text>',
        900, 204,
    )


def variance_covariance():
    variance_paths = []
    for color, spread in ((0, .65), (2, 1.3)):
        points = []
        for i in range(101):
            x = (i - 50) / 12.5
            density = exp(-.5 * (x / spread)**2) / (spread * sqrt(2 * pi))
            points.append(f'{36 + 4.08*i:.1f},{169-210*density:.1f}')
        variance_paths.append(f'<polyline class="concept-line concept-stroke-{color}" points="{" ".join(points)}"/>')
    variance = concept_plot(
        "Two Gaussian curves share the same mean. The higher-variance curve is wider.",
        '<path class="concept-axis" d="M36 33V169H444"/>'
        '<path class="concept-dash" d="M240 35V169"/>'
        + "".join(variance_paths)
        + '<path class="concept-line concept-stroke-0" d="M54 55h23"/>'
        '<text class="concept-hint" x="84" y="61">Lower variance</text>'
        '<path class="concept-line concept-stroke-2" d="M324 77h23"/>'
        '<text class="concept-hint" x="354" y="83">Higher variance</text>'
        '<text class="concept-hint" x="240" y="194" text-anchor="middle">Same mean</text>'
        '<text class="concept-hint" x="444" y="194" text-anchor="end">Feature value</text>',
        480, 214,
    )
    covariance_panels = []
    correlations = ((.82, 0, "Positive"), (0, 2, "Near zero"), (-.82, 1, "Negative"))
    for panel, (correlation, color, label) in enumerate(correlations):
        left = 24 + panel * 212
        cx, cy = left + 82, 104
        samples = []
        for i in range(30):
            angle = radians(i * 137.5)
            radius = sqrt((i + .5) / 30)
            x, noise = radius * cos(angle), radius * sin(angle)
            y = correlation * x + sqrt(1 - correlation**2) * noise
            samples.append(concept_point(cx + 67 * x, cy - 67 * y, color, 3.4))
        covariance_panels.append(
            f'<path class="concept-axis" d="M{left} 32V176h164"/>'
            f'<path class="concept-gridline" d="M{cx} 32V176 M{left} {cy}h164"/>'
            f'<text class="concept-hint" x="{left + 3}" y="25">X₂</text>'
            f'<text class="concept-hint" x="{left + 160}" y="199" text-anchor="end">X₁</text>'
            f'<text class="concept-hint" x="{cx}" y="201" text-anchor="middle">{label}</text>'
            + "".join(samples)
        )
    covariance = concept_plot(
        "Three scatterplots show an upward tilt for positive covariance, no clear linear tilt near zero, and a downward tilt for negative covariance.",
        "".join(covariance_panels), 648, 214,
    )
    return '<div class="gaussian-spread">' + concept_grid(
        concept_card("Variance describes one feature", "Higher variance means values tend to lie farther from their mean.", variance),
        concept_card("Covariance describes a pair of features",
                     "Positive means high values tend to go together. Negative means that a higher value of one feature tends to come with a lower value of the other.", covariance),
    ) + '</div>'


def applications():
    uses = [
        ("Sort produce", "Group fruit by size, shape and color to identify batches that may need different handling.",
         "Fruit moving through a sorting conveyor"),
        ("Plan delivery routes", "Group nearby stops into service zones that can be assigned to different drivers.",
         "Map with groups of colored pins"),
        ("Monitor machinery", "Group sensor readings into operating patterns and flag isolated readings for inspection.",
         "Industrial motor with a sensor near its bearing"),
    ]
    return concept_grid(*(concept_card(title, detail,
                        f'<div class="cluster-photo photo-{i}" role="img" aria-label="{alt}"></div>')
                        for i, (title, detail, alt) in enumerate(uses)))


def method_previews():
    groups = [[(72,101),(93,119),(133,108)],
              [(154,125),(188,100),(216,107)],
              [(218,144),(250,146),(292,137)]]
    positions = [p for group in groups for p in group]
    points = "".join(concept_point(x, y, k) for k,group in enumerate(groups) for x,y in group)
    means = [(sum(p[0] for p in group)/len(group), sum(p[1] for p in group)/len(group)) for group in groups]
    kmeans = concept_plot("Colored observations with one cross at each of three group means",
        points + "".join(f'<path class="concept-cross concept-stroke-{k}" d="M{x-7:g} {y-7:g}l14 14m0 -14l-14 14"/>'
                         for k, (x,y) in enumerate(means)))
    mixture_points = "".join(concept_point(x, y, "neutral", 3.8) for x,y in positions)
    mixture = concept_plot("The same observations overlaid with three illustrative, overlapping Gaussian component contours",
        '<ellipse class="concept-contour concept-stroke-0" cx="103" cy="116" rx="73" ry="39" transform="rotate(-15 103 116)"/>'
        '<ellipse class="concept-contour concept-stroke-1" cx="190" cy="100" rx="68" ry="37" transform="rotate(-13 190 100)"/>'
        '<ellipse class="concept-contour concept-stroke-2" cx="251" cy="145" rx="67" ry="33" transform="rotate(7 251 145)"/>'
        + mixture_points)
    tree = method_tree(positions)
    return concept_grid(
        concept_card("K-Means", "Assign each point to the nearest cluster mean. The crosses are the means.", kmeans),
        concept_card("Gaussian Mixture Clustering", "Give each point a probability of belonging to each overlapping component.", mixture),
        concept_card("Hierarchical Clustering", "Merge nearby groups into a tree. A horizontal cut chooses a partition.", tree))


def method_tree(points):
    from itertools import combinations

    # Complete linkage on the same points as the two scatterplots.
    n = len(points)
    clusters = {i:[i] for i in range(n)}
    merges = []
    for node in range(n, 2*n-1):
        height, left, right = min((max(hypot(points[i][0]-points[j][0], points[i][1]-points[j][1])
                                       for i in clusters[a] for j in clusters[b]), a, b)
                                  for a,b in combinations(clusters, 2))
        clusters[node] = clusters.pop(left) + clusters.pop(right)
        merges.append((left,right,height))
    leaves = next(iter(clusters.values()))
    xs = {leaf:42+34*i for i,leaf in enumerate(leaves)}
    ys = dict.fromkeys(leaves,169)
    def hp(h):
        return 169-140*h/merges[-1][2]
    cut = hp((merges[n-4][2]+merges[n-3][2])/2)
    lines = []
    for node,(left,right,height) in enumerate(merges,n):
        x0,x1,y = xs[left],xs[right],hp(height)
        class_name = "concept-line concept-stroke-2" if y>cut else "concept-axis"
        lines.append(f'<path class="{class_name}" d="M{x0} {ys[left]:g}V{y:g}H{x1}V{ys[right]:g}"/>')
        xs[node],ys[node]=(x0+x1)/2,y
    return concept_plot("A complete-linkage dendrogram for the same observations. The dashed cut leaves three groups.",
        "".join(lines) + f'<line class="concept-dash" x1="25" y1="{cut:g}" x2="335" y2="{cut:g}"/>'
        f'<text class="concept-hint" x="331" y="{cut-7:g}" text-anchor="end">Cut</text>'
        + "".join(concept_point(xs[i],174,"neutral",2.8) for i in leaves))


def pca_previews():
    # A thin cloud in a 45° principal direction, expressed in two coordinate systems.
    principal_scores = [(u, v*sign) for u,v in [(-62,7),(-41,12),(-23,5),(-5,16),(20,9),(43,12),(68,5)]
                        for sign in (-1,1)]
    coords = [(180+(u+v)/sqrt(2), 101+(-u+v)/sqrt(2)) for u,v in principal_scores]
    projected = [(180+u/sqrt(2), 101-u/sqrt(2)) for u,_ in principal_scores]
    links = "".join(f'<line class="concept-axis" x1="{x:g}" y1="{y:g}" x2="{px:g}" y2="{py:g}"/>'
                    for (x,y),(px,py) in zip(coords,projected))
    points = "".join(concept_point(x,y,0) for x,y in coords)
    analysis = concept_plot("A tilted cloud with observations projected onto its longest direction",
        '<path class="concept-axis" d="M46 101H310 M180 178V30"/>'
        '<path class="concept-line concept-stroke-2" d="M106 175L260 21"/>'
        '<text class="concept-hint" x="275" y="39">PC1</text>' + links + points +
        "".join(concept_point(x,y,2,2.6) for x,y in projected))
    before = "".join(concept_point(95+.88*u,101+v,0,3.6) for u,v in principal_scores)
    mean_u = sum(u for u,_ in principal_scores)/len(principal_scores)
    scale_u = sqrt(sum((u-mean_u)**2 for u,_ in principal_scores)/len(principal_scores))
    scale_v = sqrt(sum(v*v for _,v in principal_scores)/len(principal_scores))
    after = "".join(concept_point(265+27*(u-mean_u)/scale_u,101+27*v/scale_v,2,3.6) for u,v in principal_scores)
    preprocess = concept_plot("In principal coordinates, the narrow cloud becomes more evenly spread after whitening",
        '<path class="concept-axis" d="M31 101H158 M95 37V162 M203 101H327 M265 37V162 M168 101h22m-7 -6l7 6l-7 6"/>'
        '<text class="concept-hint" x="95" y="182" text-anchor="middle">PCA scores</text>'
        '<text class="concept-hint" x="265" y="182" text-anchor="middle">Whitened scores</text>' + before + after)
    return concept_grid(
        concept_card("Feature analysis with principal components",
                     "Find the directions of greatest spread. Projecting onto one direction gives one score per point.", analysis),
        concept_card("PCA for preprocessing",
                     "Transform the features before another method sees them. Whitening rescales the principal scores.", preprocess))


def local_optima():
    points = [0,1,2,7,8,12,13]
    def plot(boundary, means, split):
        def px(x):
            return 35 + x * 46
        dots = "".join(concept_point(px(x), 70, int(i>=split), 6) for i,x in enumerate(points))
        ticks = "".join(f'<text class="concept-hint" x="{px(x)}" y="98" text-anchor="middle">{x}</text>'
                        for x in points)
        centers = "".join(f'<path class="concept-cross concept-stroke-{k}" '
                          f'd="M{px(x)-6:g} 39l12 12m0 -12l-12 12"/>' for k,x in enumerate(means))
        return concept_plot("Colored assignments, centroid crosses and a dashed decision boundary",
                            '<path class="concept-axis" d="M25 70H650"/>'
                            f'<path class="concept-dash" d="M{px(boundary):g} 23V81"/>'
                            + dots + ticks + centers, 680, 116)
    return concept_grid(
        concept_card("Start at 7 and 12 → final J = 53.7", "The left cluster keeps five points. Its mean is 3.6 and the right mean is 12.5.", plot(8.05, [3.6,12.5],5)),
        concept_card("Start at 0 and 13 → final J = 28", "The left cluster keeps three points. Its mean is 1 and the right mean is 10.", plot(5.5,[1,10],3)))


def silhouette_worked(equation):
    groups = [[(1, 1), (0, 2)], [(2, 0), (2, -2)], [(-2, 2), (-3, 1)]]
    squared_distances = [[x**2 + y**2 for x, y in group] for group in groups]
    averages = [sum(distances) / len(distances) for distances in squared_distances]
    own_average, *other_averages = averages
    nearest_average = min(other_averages)
    score = (nearest_average - own_average) / max(own_average, nearest_average)

    center = (250, 158)
    rays, dots, values = [], [], []
    label_offsets = [(16, -10), (-12, 17), (18, -10), (11, -9), (-14, -11), (-15, -10)]
    for k, group in enumerate(groups):
        part = int(k != 0)
        for j, (px, py) in enumerate(group):
            x, y = center[0] + 61 * px, center[1] - 61 * py
            ox, oy = label_offsets[2*k+j]
            rays.append(f'<line class="concept-ray concept-stroke-{k}" data-formula-part="{part}" '
                        f'x1="{center[0]}" y1="{center[1]}" x2="{x}" y2="{y}"/>')
            dots.append(concept_point(x, y, k, 8))
            values.append(f'<text class="concept-hint" data-formula-part="{part}" '
                          f'x="{x+ox}" y="{y+oy}" text-anchor="middle">{squared_distances[k][j]}</text>')
    plot = concept_plot(
        "The ring marks the point we are scoring. Each colored line is labeled with a squared distance.",
        '<path class="concept-axis" d="M21 158H429 M250 21V290"/>'
        + "".join(rays + dots + values)
        + '<circle class="concept-selected" cx="250" cy="158" r="10"/>'
        '<text class="concept-hint" x="236" y="182" text-anchor="end">Selected point</text>',
        460, 308,
    )

    rows = []
    for k, label in enumerate(("Own cluster", "Other cluster A", "Other cluster B")):
        distances = squared_distances[k]
        numerator = "+".join(str(distance) for distance in distances)
        prefix = "a_K(x_i)=" if k == 0 else ""
        average = equation(prefix + rf"\frac{{{numerator}}}{{{len(distances)}}}={averages[k]:g}")
        rows.append(f'<div><span><i class="concept-chip chip-{k}"></i>{label}</span>'
                    f'<div data-formula-part="{int(k != 0)}">{average}</div></div>')
    alternatives = ",".join(f"{average:g}" for average in other_averages)
    nearest = equation(rf"b_K(x_i)=\min({alternatives})={nearest_average:g}")
    rows.append(f'<div><span>Best alternative</span><div data-formula-part="1">{nearest}</div></div>')
    final = equation(r"s(x_i)=\frac{b_K(x_i)-a_K(x_i)}{\max(a_K(x_i),b_K(x_i))}"
                     rf"=\frac{{{nearest_average:g}-{own_average:g}}}{{{max(own_average, nearest_average):g}}}"
                     rf"={score:g}")
    return (f'<div class="silhouette-worked"><div class="concept-card">{plot}'
            '<div class="concept-copy"><p>Labels show squared distances to the selected point.</p></div></div>'
            '<div class="silhouette-steps"><div class="silhouette-means">'
            + "".join(rows) + '</div>'
            f'<div class="silhouette-score" data-formula-part="2">{final}</div></div></div>')


def feature_table(equation):
    rows = "".join(
        f'<tr{" class=feature-selected" if i == 2 else ""}><th scope="row"><var>x</var><sub>{i}</sub></th>'
        f'<td>{weight}</td><td>{diameter}</td></tr>'
        for i, (weight, diameter) in enumerate(((145, 70), (178, 76), (125, 58)), 1)
    )
    return (
        '<div class="feature-example"><table class="feature-table">'
        '<caption>Measurements for three pieces of fruit</caption>'
        '<thead><tr><th scope="col">Observation</th><th scope="col">Weight (g) <var>X</var><sub>1</sub></th>'
        '<th scope="col">Diameter (mm) <var>X</var><sub>2</sub></th></tr></thead>'
        f'<tbody>{rows}</tbody></table>'
        + equation(r"X=(X_1,\ldots,X_m),\qquad x_i=(x_{i1},\ldots,x_{im})\in\mathbb R^m")
        + '</div>'
    )


def one_hot_example(equation):
    return (
        '<div class="one-hot-example">'
        '<div class="one-hot-flow">'
        '<div class="one-hot-assignment"><span>Fruit <var>x</var><sub>2</sub></span>'
        '<p>Assigned to <strong><var>C</var><sub>2</sub></strong></p></div>'
        '<span class="one-hot-arrow" aria-hidden="true">→</span>'
        '<table class="one-hot-table">'
        '<caption>One-hot row <var>r</var><sub>2</sub></caption>'
        '<thead><tr><th scope="col"><var>C</var><sub>1</sub></th>'
        '<th scope="col"><var>C</var><sub>2</sub></th>'
        '<th scope="col"><var>C</var><sub>3</sub></th></tr></thead>'
        '<tbody><tr><td>0</td><td class="one-hot-active">1</td><td>0</td></tr></tbody>'
        '</table></div>'
        + equation(r"r_{ik}=\begin{cases}1 & \text{if }x_i\in C_k\\0 & \text{otherwise}\end{cases},\qquad\sum_{k=1}^K r_{ik}=1")
        + '</div>'
    )


def note_visual(key):
    if key == "em-data":
        return latent_labels_cue()
    if key == "hierarchical":
        return nested_groups_cue()
    if key == "leaves":
        return four_leaf_cue()
    if key == "height":
        return merge_height_cue()
    if key == "select-cut":
        return four_leaf_cue(show_gap=True)
    if key == "cross-pairs":
        return linkage_diagram("average-link", labels=True,
                               plot_label="The four arcs connect every blue point to every orange point. Their distances are 5, 9, 3 and 7.")
    if key == "tree-compare":
        return cut_comparison_cue()
    return ""


def lesson_visual(key, equation):
    if key == "em-likelihood-comparison":
        return em_likelihood_comparison(equation)
    if key == "em-model-comparison":
        return em_model_comparison()
    if key == "lagrange-budget":
        return (
            equation(r"\mathcal L(x,y,\lambda)=\text{total benefit}(x,y)-\lambda(x+y-100)")
            + concept_grid(
                concept_card(
                    "Spend exactly €100",
                    "Giving either project one more euro means taking a euro from the other. "
                    "Setting the derivative with respect to λ to zero gives x + y = 100.",
                ),
                concept_card(
                    "Find the best split",
                    "If one more euro brings €3 of benefit in A and €5 in B, moving a euro from A to B gains about €2. "
                    "If both projects receive funding at the best split, their benefit from one more euro is the same. "
                    "The derivatives with respect to x and y set both of these benefits equal to λ.",
                ),
            )
        )
    if key == "linkage-overview":
        return linkage_overview()
    if key == "total-probability":
        return total_probability(equation)
    if key == "hierarchy-applications":
        return hierarchy_applications()
    if key == "gmm-training-loop":
        return training_loop(equation)
    if key == "hard-membership":
        return hard_membership()
    if key == "variance-covariance":
        return variance_covariance()
    if key == "one-hot-example":
        return one_hot_example(equation)
    if key == "feature-table":
        return feature_table(equation)
    if key == "clustering-applications":
        return applications()
    if key == "clustering-methods":
        return method_previews()
    if key == "pca-preview":
        return pca_previews()
    if key == "local-optima":
        return local_optima()
    if key == "silhouette-worked":
        return silhouette_worked(equation)
    if key == "alternate-steps":
        return concept_grid(
            concept_card("Assign → assign again", "The centers stayed put. The same distances give the same memberships."),
            concept_card("Average → average again", "The groups stayed the same. Averaging the same members gives the same centroids."))
    if key == "convergence":
        return concept_grid(
            concept_card("Assignments change", "Every point that switches goes to a strictly closer center. This lowers the distortion J."),
            concept_card("Centroids move to means", "The mean is the best center for a nonempty cluster, so this step cannot raise J."),
            concept_card("No assignments change", "The same members give the same means. Both the assignments and the centers are stable."))
    raise KeyError(key)


ELBOW_DISTORTION = (70, 37, 14, 10, 8)


def elbow_gap(k):
    observed = ELBOW_DISTORTION[k-1]
    first, last = ELBOW_DISTORTION[0], ELBOW_DISTORTION[-1]
    on_line = first + (last-first)*(k-1)/(len(ELBOW_DISTORTION)-1)
    gap = on_line-observed
    points = [(75+126*i, 229-2.5*j) for i,j in enumerate(ELBOW_DISTORTION)]
    x,y = points[k-1]
    y_line = 229-2.5*on_line
    curve = " ".join(f"{px},{py}" for px,py in points)
    axes = '<path class="concept-axis" d="M75 254V25 M75 254H618"/>'
    y_labels = "".join(f'<path class="concept-gridline" d="M75 {229-2.5*v}H610"/>'
                       f'<text class="concept-hint" x="59" y="{234-2.5*v}" text-anchor="end">{v}</text>'
                       for v in (0,20,40,60))
    x_labels = "".join(f'<text class="concept-hint" x="{px}" y="278" text-anchor="middle">{i+1}</text>'
                       for i,(px,_) in enumerate(points))
    plot = concept_plot("Distortion curve, straight line joining its endpoints, and the vertical gap at the selected cluster count",
        y_labels + axes + x_labels +
        '<text class="concept-hint" x="607" y="278" text-anchor="middle">K</text>'
        '<text class="concept-hint" x="52" y="31">J</text>'
        f'<line class="concept-dash" x1="{points[0][0]}" y1="{points[0][1]}" x2="{points[-1][0]}" y2="{points[-1][1]}"/>'
        f'<polyline class="concept-line concept-stroke-0" points="{curve}"/>'
        + "".join(concept_point(px,py,0,5) for px,py in points)
        + f'<line class="concept-line concept-stroke-1" x1="{x}" x2="{x}" y1="{y_line}" y2="{y}"/>'
        + concept_point(x,y,1,7)
        + f'<text class="concept-hint" x="{x+12}" y="{(y+y_line)/2-3}">Gap {fmt(gap)}</text>',650,290)
    return (f"K = {k} gives a gap of {fmt(gap)}",
            f"The line is at {fmt(on_line)} and the fitted distortion is {observed}. Subtract the distortion from the line height. "
            "The candidate gaps are 17.5, 25, and 13.5, so the largest is at K = 3.", plot)



def examples():
    groups = ["{A}  {B}  {C}  {D}", "{A,B}  {C}  {D}", "{A,B}  {C,D}", "{A,B,C,D}"]
    cases = {}
    cases["em-rounds"] = em_rounds()
    cases["elbow-gap"] = ("Inspect K", [(str(k), *elbow_gap(k)) for k in (2, 3, 4)])
    cases["mean"] = states("Trial centroid", [i/4 for i in range(17)], mean)
    cases["merge-count"] = states("Merges completed", [0,1,2,3],
            lambda i: (f'{4-i} {"cluster remains" if i == 3 else "clusters remain"}',
                       groups[i],tree([0,2,4,7][i])))
    cases["cut"] = states("Cut height", range(9), lambda height: cut(height, groups))
    cases["linkage"] = linkage_example()
    cases["next-merge"] = next_merge_example()
    cases["projection"] = states("Angle in degrees", range(-90,91,15),
        lambda angle: (f'Score = {fmt(3*cos(radians(angle))+sin(radians(angle)))}',
                       'The orange point is the projection. The dashed segment meets the candidate axis at a right angle.',
                       projection_plot(angle)))
    cases["unit"] = ("Direction and length", [(f"{direction} · length {c}", *result(
        f'Projected variance = {c}² × {base} = {c*c*base}',
        f'The unit direction along {direction} has variance {base}.'))
        for direction, base in (("X₁",9),("X₂",1)) for c in (1,2,3)])
    cases["compression"] = states("Components to keep", [1,2,3],lambda d: result(
        f'{sum([9,3,1][:d])/13:.1%} of total variance retained',
        f'Original row (6, 2, 1), mean (2, 1, 0). Reconstruction {tuple([6,2,1][:d]+[2,1,0][d:])}.'))
    cases["neighbor-scale"] = states("Multiplier on feature 1", [.01,.05,.1,.5,1],lambda c: result(
        f'Distance to A: {fmt(hypot(8*c,1))} · distance to B: {fmt(hypot(c,3))}',
        f'Query (0,0), A (8,1), B (1,3). Neighbor {"A" if hypot(8*c,1)<hypot(c,3) else "B"} is closer.'))
    cases["minmax"] = states("Observation x", range(5,36,5),lambda x: (
        f'({x} − 10) ÷ (30 − 10) = {fmt((x-10)/20)}', 'The lower and upper fitted endpoints map to 0 and 1.',
        axis([(0,'Fitted min',0,91),(1,'Fitted max',0,91),((x-10)/20,'Transformed x',1,56)], (-.3,1.3))))
    cases["outlier"] = states("Fitted maximum", [30,40,60,110],lambda x: (
        f'Value 20 maps to {fmt(10/(x-10))}', f'Value 15 maps to {fmt(5/(x-10))}. The new range is {x-10}.',
        axis([(0,'0',0,102),(1,'1',0,102),(5/(x-10),'Raw 15',1,59),(10/(x-10),'Raw 20',0,90)], (0,1))))
    cases["standardize"] = states("Observation x", range(20,81,5),lambda x: (
        f'({x} − 50) ÷ 10 = {fmt((x-50)/10)}', 'A one-unit move on the new axis is ten original units.',
        axis([(0,'Mean',0,92),((x-50)/10,'Standardized x',1,56)], (-3,3))))
    cases["shape"] = ("Example feature", [(name, title, detail, standardization_plot(name)) for name,title,detail in (
        ("Gaussian", "A bell curve remains a bell curve", "With population parameters it is centered at 0 with standard deviation 1."),
        ("Right-skewed", "The long right tail stays on the right", "Subtracting the mean and dividing by a positive number preserves the order of every value."),
        ("Two peaks", "Two peaks remain two peaks", "Standardization moves the peaks and changes their scale while preserving the overall shape."))])
    cases["whiten"] = states("Pair of PCA scores", [(6,2),(-3,1),(0,-2),(3,0)],lambda z: result(
        f'Whitened scores: ({fmt(z[0]/3)}, {fmt(z[1])})',
        f'First: {z[0]} ÷ √9 = {fmt(z[0]/3)}. Second: {z[1]} ÷ √1 = {fmt(z[1])}.'))
    cases["small-eigenvalue"] = states("Component eigenvalue", [4,1,.25,.01,0],lambda v: result(
        f'Whitening multiplier: {fmt(1/sqrt(v))}' if v else 'Whitening multiplier is undefined',
        f'A score of 0.2 becomes {fmt(.2/sqrt(v))}.' if v else 'A zero-variance direction has no scale to divide by.'))
    cases["choose-transform"] = ("Situation", [
        ("Image intensities need consistent bounds", *result("Try min–max normalization", "With known bounds 0 and 255, divide by 255 to express intensities on a 0–1 scale.")),
        ("The original features have different spreads", *result("Try standardization", "Give each original feature unit spread while keeping its original direction.")),
        ("Principal coordinates should have zero covariance and unit spread", *result("Try PCA whitening", "Rotate into the principal component basis and divide by its standard deviations."))])
    return cases
