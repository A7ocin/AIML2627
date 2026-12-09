"""Numerical examples rendered in the deck and companion handouts."""

from math import atan2, ceil, cos, dist, exp, hypot, log, pi, radians, sin, sqrt
from html import escape
from functools import lru_cache
from itertools import combinations
from json import dumps, loads
from pathlib import Path
from random import Random
from statistics import correlation, covariance, mean as sample_mean, stdev


MIXTURE_PARAMETERS = r"\boldsymbol\pi,\boldsymbol\mu,\boldsymbol\Sigma"
MIXTURE_ARGMAX = rf"\operatorname*{{argmax}}_{{{MIXTURE_PARAMETERS}}}"
MIXTURE_ESTIMATE = r"(\hat{\boldsymbol\pi},\hat{\boldsymbol\mu},\hat{\boldsymbol\Sigma})=" + MIXTURE_ARGMAX
DATA_LIKELIHOOD = rf"p(\boldsymbol X\mid{MIXTURE_PARAMETERS})"
ROW_LIKELIHOOD = rf"p(x_i\mid{MIXTURE_PARAMETERS})"
MIXTURE_LOG_LIKELIHOOD = r"\sum_{i=1}^n\ln\left(\sum_{k=1}^K\pi_k\mathcal N(x_i;\mu_k,\Sigma_k)\right)"
WALKTHROUGHS = {
    "pca-projected-mean": (
        ("Average the projected scores", r"\bar x_{u_1}=\frac1n\sum_{i=1}^n u_1^\top x_i",
         r"Every point contributes its score $u_1^\top x_i$. Add the $n$ scores and divide by $n$."),
        ("Move the fixed direction outside the sum", r"\bar x_{u_1}=u_1^\top\left(\frac1n\sum_{i=1}^n x_i\right)",
         r"The same $u_1$ is used for every point. The dot product distributes over addition, so we can average the vectors first."),
        ("Recognize the original sample mean", r"\bar x_{u_1}=u_1^\top\bar x",
         r"The vector in parentheses is $\bar x$, the mean of the original points. Its projection equals the mean of the scores."),
    ),
    "pca-eigen-derivation": (
        ("Set the gradient to zero", r"2Su_1+2\lambda u_1=0",
         r"Because $S$ is symmetric, the derivative of $u_1^\top S u_1$ is $2Su_1$. The derivative of the multiplier term in $u_1$ is $2\lambda u_1$."),
        ("Isolate the product with the covariance matrix", r"Su_1=-\lambda u_1",
         r"Divide by 2 and move $\lambda u_1$ to the right. Multiplying $u_1$ by $S$ scales the vector by $-\lambda$."),
        ("Read the eigenvector equation", r"Su_1=\lambda^{\prime}u_1",
         r"Call the scale factor $\lambda^{\prime}=-\lambda$. In other words, $u_1$ must be an eigenvector of $S$. Its eigenvalue is $\lambda^{\prime}$."),
    ),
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


def unit_projection_plot(theta=None):
    """Project the fixed point (3, 4) onto a one-unit arrow."""
    phi = atan2(4, 3)
    heading = 0 if theta is None else phi - radians(theta)
    u, v = cos(heading), sin(heading)
    score = 0 if theta == 90 else round(3*u + 4*v, 10)
    px, py = score*u, score*v
    scale = 28
    origin = (285, 159)

    def xy(x, y):
        return origin[0] + scale*x, origin[1] - scale*y

    def trace(points, style):
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in (xy(*point) for point in points))
        return f'<polyline class="{style}" points="{coords}"/>'

    def text(message, x, y, style="", anchor="start"):
        return f'<text class="concept-hint {style}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{message}</text>'

    axis = trace([(-5.4,0),(5.4,0)], "concept-axis") + trace([(0,-5.15),(0,5.15)], "concept-axis")
    direction = trace([(-5.35*u,-5.35*v),(5.35*u,5.35*v)], "projection-direction")
    segment = trace([(0,0),(px,py)], "projection-distance")
    length = hypot(3-px, 4-py)
    drop = trace([(3,4),(px,py)], "concept-dash") if length > .01 else ""
    if length > .5:
        sign = -1 if score > 0 else 1
        dx, dy = .34*sign*u, .34*sign*v
        nx, ny = .34*(3-px)/length, .34*(4-py)/length
        drop += trace([(px+dx,py+dy),(px+dx+nx,py+dy+ny),(px+nx,py+ny)], "projection-right-angle")

    arc = ""
    if phi - heading > .05:
        angles = [heading + i*(phi-heading)/16 for i in range(17)]
        arc = trace([(1.45*cos(a),1.45*sin(a)) for a in angles], "projection-angle")
        mx, my = xy(1.86*cos(angles[8]), 1.86*sin(angles[8]))
        arc += text("θ", mx, my+4, "projection-angle-text", "middle")

    point = xy(3,4)
    foot = xy(px,py)
    label_x = text("x = (3, 4)", point[0]+13, point[1]-5, "projection-point-text")
    graphic = (axis + direction + arc + pca_vector(origin, point, 0) + segment + drop
               + pca_vector(origin, xy(u,v), 2) + concept_point(*point, 0, 8)
               + label_x + f'<circle class="projection-foot" cx="{foot[0]:g}" cy="{foot[1]:g}" r="6"/>')
    if theta is None:
        graphic += (
            '<path class="projection-unit-leader" d="M276 195L306 165"/>'
            + text("u = (1, 0)", 270, 200, "projection-unit-text", "end")
            + text("3 units", *xy(2,-.92), "projection-foot-text", "middle")
            + text("Projection (3, 0)", foot[0]+13, foot[1]-9, "projection-foot-text")
        )
        description = (
            "The green unit vector u = (1, 0) points right. The dashed line from x = (3, 4) "
            "meets the horizontal line at the orange projection point (3, 0), three units from the origin."
        )
        height = 306
    else:
        center, width, y = 285, 37, 338
        graphic += (text("Signed coordinate along u", center, 319, "", "middle")
                    + f'<path class="concept-axis" d="M{center-5*width} {y}h{10*width}"/>'
                    + "".join(f'<path class="concept-axis" d="M{center+k*width} {y-5}v10"/>'
                              + text(name, center+k*width, y+24, "", "middle")
                              for k, name in ((-5,"−5"),(0,"0"),(5,"+5")))
                    + f'<circle class="projection-foot" cx="{center+score*width:g}" cy="{y}" r="6"/>')
        description = f"Point (3, 4) projected at an angle of {theta} degrees to the unit vector. Its signed coordinate is {fmt(score)}."
        height = 375
    legend = ('<div class="projection-legend"><span><i class="concept-chip chip-0"></i>Original vector x</span>'
              '<span><i class="concept-chip chip-2"></i>Unit arrow u</span>'
              '<span><i class="concept-chip chip-1"></i>Projection point</span></div>')
    return '<div class="unit-projection-diagram">' + concept_plot(description, graphic, 570, height) + legend + '</div>', score


def unit_projection_intro(equation):
    visual, _ = unit_projection_plot()
    return (
        '<div class="unit-projection-intro">'
        '<div class="unit-projection-copy">'
        '<h3>From the coordinates</h3>'
        + equation(r"u^\top x=\textstyle\sum_{j=1}^m u_jx_j")
        + '<p>In the plot, 1 × 3 + 0 × 4 = 3.</p>'
        '<h3>From the lengths and angle</h3>'
        + equation(r"u^\top x=\|u\|\,\|x\|\cos\theta=\|x\|\cos\theta")
        + '<p>θ is the angle between the arrows. The last equality uses the fact that the green arrow has length 1.</p>'
        + '</div>' + visual + '</div>'
    )


def unit_projection_example():
    views = []
    for theta in range(0, 181, 15):
        visual, score = unit_projection_plot(theta)
        if score > 0:
            title, detail = "Positive projection", "The orange point lies in the direction the green arrow points."
        elif score < 0:
            title, detail = "Negative projection", "The orange point lies on the other side of the origin from the green arrow."
        else:
            title, detail = "Zero projection", "The blue and green arrows are perpendicular. The orange point is at the origin."
        views.append((f"{theta}°", title, f"{detail} Score {fmt(score)}.", visual))
    return "Angle between x and u", views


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


WALKTHROUGHS["variance-proof"] = (
    ("Start from the sample variance", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n(u_1^\top x_i-u_1^\top\bar x)^2",
     r"Subtract the mean score $u_1^\top\bar x$ from each score $u_1^\top x_i$. Square the differences, sum them, and divide by $n-1$."),
    ("Write the square as a product", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n(u_1^\top x_i-u_1^\top\bar x)(u_1^\top x_i-u_1^\top\bar x)",
     "The two factors are the same scalar. One copy can be transposed without changing its value."),
    ("Group the centered vectors", r"s_{u_1}=\frac1{n-1}\sum_{i=1}^n u_1^\top(x_i-\bar x)(x_i-\bar x)^\top u_1",
     r"Write the first factor as $u_1^\top(x_i-\bar x)$ and the second as $(x_i-\bar x)^\top u_1$. The two centered vectors in the middle form an outer product."),
    ("Factor out the direction", r"s_{u_1}=u_1^\top\left(\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)(x_i-\bar x)^\top\right)u_1",
     r"Only $x_i$ changes from term to term. Keep $u_1^\top$ on the left and $u_1$ on the right, with the sum of matrices between them."),
    ("Recognize the covariance matrix", r"s_{u_1}=u_1^\top S u_1",
     r"The matrix in parentheses is $S$, the sample covariance of the original features. The two products with $u_1$ give one variance for this direction."),
)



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


def pca_vector(start, end, color):
    x, y = end
    dx, dy = x-start[0], y-start[1]
    length = hypot(dx, dy)
    u, v = dx/length, dy/length
    head = (f"{x:g},{y:g} {x-9*u-5*v:g},{y-9*v+5*u:g} {x-9*u+5*v:g},{y-9*v-5*u:g}")
    return (f'<path class="concept-line concept-stroke-{color}" d="M{start[0]:g} {start[1]:g}L{x:g} {y:g}"/>'
            f'<polygon class="concept-p{color}" points="{head}"/>')


def pca_feature_space(dimensions):
    features = (
        ("Stem length", "Stem", 15, 60, 30, "cm"),
        ("Petal length", "Length", 2, 9, 5, "cm"),
        ("Petal width", "Width", 1, 5, 3, "cm"),
        ("Red", "R", 0, 255, 200, ""),
        ("Green", "G", 0, 255, 100, ""),
        ("Blue", "B", 0, 255, 150, ""),
    )
    controls = []
    for i, (name, axis, low, high, value, unit) in enumerate(features):
        used = i < dimensions
        input_name = f"{name} in centimeters" if unit else f"{name} channel"
        status = "Recorded coordinate" if used else "Flower preview only"
        controls.append(
            f'<label class="feature-control"{" data-recorded" if used else ""}>'
            f'<span title="{status}">{name}</span><output>{value} {unit}</output>'
            f'<input type="range" min="{low}" max="{high}" value="{value}" data-feature-coordinate '
            f'data-axis="{axis}" data-name="{name}" data-unit="{unit}" aria-label="{input_name} ({status.lower()})"></label>'
        )
    rotation = ('<label class="feature-rotation"><span>View angle</span>'
                '<input type="range" min="20" max="65" value="36" data-feature-angle '
                'aria-label="View angle in degrees"><output>36°</output></label>') if dimensions == 3 else ""
    return (f'<div class="lesson-example feature-space-demo" data-feature-space="{dimensions}" data-no-slide-wheel>'
            '<div class="feature-botanical"><span class="feature-panel-label">Flower preview</span>'
            f'<svg class="feature-flower" id="feature-flower-{dimensions}" viewBox="0 0 300 310" role="img" '
            'aria-label="Flower preview"></svg>'
            '<div class="feature-swatch"><span aria-hidden="true"></span><output></output></div></div>'
            '<div class="feature-plot-panel"><span class="feature-panel-label">Recorded feature space</span>'
            '<svg class="feature-plot" viewBox="0 0 500 300" role="img" aria-label="Recorded flower coordinates"></svg>'
            f'{rotation}<output class="feature-readout" aria-live="polite"></output></div>'
            '<div class="feature-controls"><div class="feature-controls-head"><h3>Your flower</h3>'
            '<button type="button" data-feature-reset>Reset</button></div>'
            '<p class="feature-recorded-key">Teal labels mark the recorded coordinates.</p>'
            f'<div class="feature-control-groups"><fieldset><legend>Size (cm)</legend>{"".join(controls[:3])}</fieldset>'
            f'<fieldset><legend>Color (RGB)</legend>{"".join(controls[3:])}</fieldset></div></div></div>')


def pca_spread_recap():
    mean = concept_plot("Dots along one feature axis, with their mean at the center.",
        '<path class="concept-axis" d="M34 95H326"/>'
        + "".join(concept_point(x, 95, 0) for x in (74, 129, 158, 204, 266))
        + '<path class="concept-line concept-stroke-2" d="M166.2 71V119"/>'
        '<text class="concept-hint" x="166" y="56" text-anchor="middle">Sample mean</text>'
        '<text class="concept-hint" x="180" y="143" text-anchor="middle">Feature value</text>', 360, 163)
    variance = concept_plot("Two sets with the same mean. The upper set is more spread out than the lower set.",
        '<path class="concept-axis" d="M42 67H318 M42 118H318"/>'
        '<path class="concept-dash" d="M180 31V140"/>'
        '<text class="concept-hint" x="180" y="21" text-anchor="middle">Same mean</text>'
        + "".join(concept_point(x, 67, 0) for x in (55, 116, 244, 305))
        + "".join(concept_point(x, 118, 1) for x in (142, 167, 193, 218)), 360, 163)
    covariance = concept_plot("As the first feature grows, the second tends to grow as well. The upward cloud illustrates positive covariance.",
        '<path class="concept-axis" d="M42 23V129H320"/>'
        + "".join(concept_point(x, y, 2) for x, y in ((75,106),(95,93),(112,104),(133,80),(149,86),(173,76),(192,59),(212,69),(235,43),(256,49),(279,34)))
        + '<text class="concept-hint" x="270" y="150">Feature 1</text>'
        '<text class="concept-hint" x="49" y="25">Feature 2</text>', 360, 163)
    return concept_grid(
        concept_card("Mean", "Average the values to find the center.", mean),
        concept_card("Variance", "The top row has the larger spread about the same mean.", variance),
        concept_card("Covariance", "Here larger values of one feature tend to go with larger values of the other.", covariance),
    )


def pca_basis_visual():
    origin = (104, 122)
    common = '<path class="concept-axis" d="M48 122H312 M104 25V144"/>'
    ordinary = concept_plot("A point reached by adding horizontal and vertical steps.", common
        + pca_vector(origin, (213,122), 0) + pca_vector(origin, (104,44), 1)
        + '<path class="concept-dash" d="M104 44H213V122"/>' + concept_point(213,44,2,6)
        + '<text class="concept-hint" x="225" y="44">Reach this point</text>', 360, 160)
    slanted = concept_plot("A non-orthogonal basis with two independent directions.", common
        + pca_vector(origin, (223,122), 0) + pca_vector(origin, (161,58), 1)
        + '<path class="concept-dash" d="M161 58H280L223 122"/>' + concept_point(280,58,2,6), 360, 160)
    orthogonal = concept_plot("A rotated basis with perpendicular unit directions.", common
        + pca_vector(origin, (170,56), 0) + pca_vector(origin, (38,56), 1)
        + '<path class="concept-axis" d="M93 111l11 -11 11 11"/>'
        '<text class="concept-hint" x="114" y="97">90°</text>', 360, 160)
    return concept_grid(
        concept_card("Basis", "Add moves along two independent directions to reach any point in the plane.", ordinary),
        concept_card("A slanted basis", "These directions still span the plane. Their angle is less than 90°.", slanted),
        concept_card("Orthogonal basis", "These rotated directions meet at 90°. They can each be scaled to length 1.", orthogonal),
    )


def gram_schmidt_example():
    origin = (245, 249)
    unit = 48
    norm = sqrt(5)

    def point(x, y):
        return origin[0] + unit*x, origin[1] - unit*y

    def label(words, position, color):
        x, y = position
        return f'<text class="concept-hint gram-text-{color}" x="{x}" y="{y}">{words}</text>'

    def corner(x, y):
        dx, dy = 20/norm, -10/norm
        return f'<path class="gram-corner" d="M{x+dx:g} {y+dy:g}l{dy:g} {-dx:g}l{-dx:g} {-dy:g}"/>'

    grid = "".join(
        f'<path class="concept-gridline" d="M{point(i, 0)[0]} 26V294"/>'
        for i in (-3, -2, -1, 1, 2, 3, 4, 5)
    ) + "".join(
        f'<path class="concept-gridline" d="M79 {point(0, i)[1]}H505"/>'
        for i in (1, 2, 3, 4)
    ) + f'<path class="concept-axis" d="M79 {origin[1]}H517 M{origin[0]} 24V294"/>'
    first, second = point(2, 1), point(3, 4)
    q1 = pca_vector(origin, point(2/norm, 1/norm), 2) + label("First unit vector", (292, 271), "unit")
    raw_second = pca_vector(origin, second, 0) + label("Second vector", (second[0]-75, second[1]-12), "input")
    projection = point(4, 2)
    px, py = projection
    projected = ('<g class="gram-projection">' + pca_vector(origin, projection, 1) + '</g>'
                 + label("Projection", (px+12, py+4), "projection"))
    drop = f'<path class="concept-dash" d="M{second[0]} {second[1]}L{px} {py}"/>'
    projection_corner = corner(*projection)
    first_plot = concept_plot(
        "The shorter green arrow points along the first blue vector and has length one.",
        grid + raw_second + pca_vector(origin, first, 0) + label("First vector", (first[0]+12, first[1]+4), "input")
        + q1, 570, 306)
    projection_plot = concept_plot(
        "A perpendicular drop from the second vector's tip meets the first direction at the tip of the projection.",
        grid + raw_second + projected + drop + projection_corner + q1, 570, 306)
    remainder_plot = concept_plot(
        "The remainder goes from the projection's tip to the second vector's tip. Move it to the origin and resize it to get the second unit vector.",
        grid + raw_second + projected + pca_vector(projection, second, 1)
        + label("Remainder", (second[0]+46, second[1]+42), "remainder")
        + pca_vector(origin, point(-1, 2), 1)
        + label("Remainder", (point(-1, 2)[0]-84, point(-1, 2)[1]-10), "remainder")
        + pca_vector(origin, point(-1/norm, 2/norm), 2)
        + label("Second unit vector", (69, 207), "unit") + q1 + corner(*origin), 570, 306)
    return ("Step", [
        ("1. Normalize the first vector", "Keep its direction and make it one unit long",
         "Start with the two blue vectors. Resize the first without turning it. The green arrow shows the first unit direction.",
         first_plot),
        ("2. Project the second vector", "Find the part that points along the first direction",
         "Drop a perpendicular from the tip of the second vector. The purple arrow is its projection onto the first unit direction.",
         projection_plot),
        ("3. Subtract and normalize", "Turn the perpendicular remainder into a unit vector",
         "The orange arrow goes from the projection to the original tip. Move it to the origin and make it one unit long. The two green arrows form the orthonormal basis.",
         remainder_plot),
    ])


def pca_eigen_visual(equation):
    ox, oy, unit = 234, 173, 46
    axis_grid = ""
    for i in (-3, -2, -1, 1, 2, 3):
        x, y = ox + unit * i, oy - unit * i
        axis_grid += (
            f'<path class="concept-gridline" d="M{x} 20V326 M80 {y}H388"/>'
            f'<text class="concept-hint" x="{x}" y="{oy+20}" text-anchor="middle">{str(i).replace("-", "−")}</text>'
            f'<text class="concept-hint" x="{ox-10}" y="{y+5}" text-anchor="end">{str(i).replace("-", "−")}</text>'
        )
    axis_grid += (
        f'<path class="concept-axis" d="M80 {oy}H408 M{ox} 20V326"/>'
        f'<text class="concept-hint" x="426" y="{oy+5}">x₁</text>'
        f'<text class="concept-hint" x="{ox+11}" y="24">x₂</text>'
    )
    cases = (
        ("v", 1, 3, "The arrow triples in length along the same line."),
        ("w", -1, 1, "The arrows coincide. Applying the matrix leaves this vector unchanged."),
    )
    panels = []
    for vector, y, eigenvalue, explanation in cases:
        before = (ox + unit, oy - unit * y)
        after = (ox + unit * eigenvalue, oy - unit * y * eigenvalue)
        start_label = f"Input vector {vector} ends at (1, {y})."
        result_label = f"{start_label} After applying A, the result ends at ({eigenvalue}, {y * eigenvalue})."
        result = (pca_vector((ox, oy), after, 2) if eigenvalue != 1 else
                  f'<circle class="eigen-same-point" cx="{after[0]}" cy="{after[1]}" r="12"/>')
        result_text = "After A" if eigenvalue != 1 else "Same arrow"
        plot = concept_plot(start_label,
            axis_grid
            + f'<path class="eigen-direction" d="M{ox-153} {oy+153*y}L{ox+153} {oy-153*y}"/>'
            + f'<g class="eigen-after">{result}'
              f'<text class="concept-hint eigen-output-text" x="{after[0]+18}" y="{after[1]+6}">{result_text}</text></g>'
            + pca_vector((ox, oy), before, 0)
            + f'<text class="concept-hint eigen-input-text{" eigen-overlap" if eigenvalue == 1 else ""}" '
              f'x="{before[0]+14}" y="{before[1]+6}">{vector}</text>', 470, 346)
        panels.append(
            f'<div class="eigen-panel" data-eigen-case="{vector}"{" hidden" if vector != "v" else ""} '
            f'data-eigen-before-label="{start_label}" data-eigen-after-label="{result_label}">'
            f'<div class="eigen-graph">{plot}</div>'
            '<div class="eigen-math">'
            '<div class="eigen-matrix"><span>Matrix A</span>'
            '<div class="eigen-number-matrix" aria-label="First row 2, 1. Second row 1, 2.">'
            '<span>2</span><span>1</span><span>1</span><span>2</span></div></div>'
            '<div class="eigen-identities"><div class="eigen-vector-card"><span>Eigenvector</span>'
            f'<strong>(1, {fmt(y)})</strong></div>'
            '<div class="eigen-value-card"><span>Eigenvalue</span>'
            f'<strong>{eigenvalue}</strong></div></div>'
            '<div class="eigen-result" data-eigen-result hidden><span>Result after applying A</span>'
            f'<strong>({eigenvalue}, {fmt(y*eigenvalue)})</strong>'
            f'<p>{explanation}</p></div></div></div>'
        )
    derivation = (
        '<div class="eigen-derivation" id="eigen-recap-derivation" hidden>'
        '<article class="eigen-derivation-card"><h3>Write one equation per row</h3>'
        '<p>We want one number λ that scales the whole nonzero vector (a, b).</p>'
        + equation(r"\begin{pmatrix}2&1\\1&2\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\lambda\begin{pmatrix}a\\b\end{pmatrix}")
        + equation(r"\begin{aligned}2a+b&=\lambda a\\a+2b&=\lambda b\end{aligned}")
        + '</article>'
        '<article class="eigen-derivation-card"><h3>Add and subtract the rows</h3>'
        '<span class="eigen-derivation-label">Add the equations</span>'
        + equation(r"3(a+b)=\lambda(a+b)")
        + '<span class="eigen-derivation-label">First equation minus second</span>'
        + equation(r"a-b=\lambda(a-b)")
        + '<p>At least one of a + b and a − b is nonzero. If both were nonzero, λ would have to be 3 and 1 at the same time.</p></article>'
        '<article class="eigen-derivation-card"><h3>Read off the two directions</h3>'
        '<p>When λ = 3, the second equation forces a = b.</p>'
        + equation(r"v=(1,1)^\top,\quad\lambda=3")
        + '<p>When λ = 1, the first equation forces a = −b.</p>'
        + equation(r"w=(1,-1)^\top,\quad\lambda=1")
        + '<p>Choose a = 1 to get the arrows in the plot.</p></article></div>'
    )
    return (
        '<div class="eigen-demo" data-eigen-demo data-no-slide-wheel>'
        '<div class="eigen-toolbar"><fieldset><legend>Eigenvector to inspect</legend>'
        '<label><input type="radio" name="pca-eigenvector" value="v" checked><span>v = (1, 1)</span></label>'
        '<label><input type="radio" name="pca-eigenvector" value="w"><span>w = (1, −1)</span></label></fieldset>'
        '<div class="eigen-actions"><button type="button" data-eigen-apply aria-pressed="false">Apply A</button>'
        '<button type="button" data-eigen-derive aria-expanded="false" aria-controls="eigen-recap-derivation">'
        'Show the derivation</button></div></div>'
        f'<div class="eigen-panels" aria-live="polite">{"".join(panels)}</div>{derivation}</div>'
    )


def pca_notation(equation):
    entries = (
        ("Feature space and direction", r"x_i, u_1\in\mathbb R^m", "A point and a direction each have one entry per feature."),
        ("Mean", r"\bar x", "The center of the sample of n observations."),
        ("Variance and covariance", r"S", "Feature variances on the diagonal, pairwise covariances off it."),
        ("Basis", r"u_1,\ldots,u_m", "Independent directions that span the feature space."),
        ("Orthogonal vectors and basis", "", "A basis is orthogonal when every pair is perpendicular. Unit lengths make it orthonormal."),
        ("Eigenvectors and eigenvalues", r"u_1,\ \lambda^{\prime}", "The eigenvector gives a direction and the eigenvalue gives its scale factor."),
    )
    cards = (f'<article class="concept-card"><div class="concept-copy"><h3>{title}</h3>'
             f'{equation(symbols) if symbols else ""}<p>{detail}</p></div></article>' for title, symbols, detail in entries)
    return concept_grid(*cards)


def pca_diagonal_cloud():
    source = Path(__file__).resolve().parents[1] / "data" / "gaussian_points_rot30.json"
    data = loads(source.read_text(encoding="utf-8"))["data"][0]
    n = len(data["x"])
    mean_x, mean_y = (sum(data[key]) / n for key in ("x", "y"))
    points = [(x - mean_x, y - mean_y) for x, y in zip(data["x"], data["y"], strict=True)]
    xx, yy = (sum(point[j] ** 2 for point in points) for j in (0, 1))
    xy = sum(x * y for x, y in points)
    return points, .5 * atan2(2 * xy, xx - yy)


def pca_maximum_variance():
    points, angle = pca_diagonal_cloud()
    n = len(points)
    directions = ((-sin(angle), cos(angle)), (cos(angle), sin(angle)))
    scores = [[x * u + y * v for x, y in points] for u, v in directions]
    extent = max(10, max(abs(value) for result in scores for value in result))
    bins = 24
    histograms = [[0] * bins for _ in directions]
    for values, histogram in zip(scores, histograms, strict=True):
        for value in values:
            index = min(bins - 1, int((value + extent) / (2 * extent) * bins))
            histogram[index] += 1
    count_scale = max(max(histogram) for histogram in histograms)
    center_x, center_y, plot_scale = 235, 87, 14

    def position(x, y):
        return center_x + plot_scale * x, center_y - plot_scale * y

    dots = "".join(
        f'<circle class="concept-pneutral" cx="{x:.2f}" cy="{y:.2f}" r="2" style="--delay:{i % 9 * 42}ms"/>'
        for i, (x, y) in enumerate(position(*point) for point in points)
    )
    cards = []
    for k, ((u, v), values, histogram) in enumerate(zip(directions, scores, histograms, strict=True)):
        start_x, start_y = position(-5.65 * u, -5.65 * v)
        end_x, end_y = position(5.65 * u, 5.65 * v)
        direction = (f'<line class="pca-sequence-axis concept-stroke-{k}" pathLength="1" '
                     f'x1="{start_x:.2f}" y1="{start_y:.2f}" x2="{end_x:.2f}" y2="{end_y:.2f}"/>')
        guides, moving = [], []
        for i, ((x, y), score) in enumerate(zip(points, values, strict=True)):
            x0, y0 = position(x, y)
            x1, y1 = position(score * u, score * v)
            if i % 16 == 0:
                guides.append(f'<path class="pca-sequence-guide concept-stroke-{k}" '
                              f'd="M{x0:.2f} {y0:.2f}L{x1:.2f} {y1:.2f}"/>')
            moving.append(f'<circle class="concept-p{k} pca-moving-point" cx="{x1:.2f}" cy="{y1:.2f}" r="2.2" '
                          f'style="--dx:{x0-x1:.2f}px;--dy:{y0-y1:.2f}px;--delay:{i % 7 * 36}ms"/>')

        score_origin, zero_height, bin_width = 235, 227, 330 / bins
        bars = []
        for i, count in enumerate(histogram):
            height = 49 * count / count_scale
            bars.append(f'<rect class="concept-p{k} pca-distribution-bar" x="{70+i*bin_width:.2f}" y="{zero_height-height:.2f}" '
                        f'width="{bin_width-1.6:.2f}" height="{height:.2f}" rx="1.5" style="--delay:{i * 13}ms"/>')
        ticks = "".join(f'<text class="concept-hint" x="{score_origin+165*tick/extent:g}" y="245" text-anchor="middle">{fmt(tick)}</text>'
                        for tick in (-8, 0, 8))
        variance = sum(value ** 2 for value in values) / (n - 1)
        title = ("Across the diagonal", "Along the diagonal")[k]
        plot = concept_plot(
            f"{title}. The same centered observations, their projected points, and a histogram of the scores. Sample variance {variance:.2f}.",
            '<path class="concept-gridline" d="M66 87H404 M235 10V164 M55 171H415"/>'
            + f'<g class="pca-sequence-cloud">{dots}</g><g class="pca-sequence-direction">{direction}</g>'
            + f'<g class="pca-sequence-projection">{"".join(guides)}{"".join(moving)}</g>'
            + '<g class="pca-sequence-histogram"><path class="concept-axis" d="M70 227H400"/>'
            + "".join(bars) + ticks
            + '<text class="concept-hint" x="235" y="266" text-anchor="middle">Projected scores</text></g>',
            470, 273,
        )
        cards.append(f'<article class="pca-sequence-card"><header><h3>{title}</h3>'
                     f'<span class="pca-sequence-stat">Sample variance <strong>{variance:.2f}</strong></span>'
                     f'</header>{plot}</article>')
    stages = ("Draw the same observations", "Draw two projection axes",
              "Move the points to their projections", "Count the scores to compare their spread")
    return pca_sequence(stages, "".join(cards))


def pca_sequence(stages, cards, class_name=""):
    last_stage = len(stages)
    captions = "".join(f'<span data-pca-stage-text {"hidden" if i < last_stage else ""}>{i} / {last_stage} · {caption}</span>'
                       for i, caption in enumerate(stages, 1))
    return (
        f'<div class="pca-sequence {class_name}" data-pca-sequence data-stage="{last_stage}">'
        '<div class="pca-sequence-toolbar"><div class="pca-sequence-caption" aria-live="polite">'
        + captions
        + '</div><div class="pca-sequence-actions"><button type="button" data-pca-play>Replay animation</button>'
          '<button type="button" data-pca-back>Back</button><button type="button" data-pca-next disabled>Next step</button>'
          '</div></div><div class="pca-sequence-grid">' + cards + '</div></div>'
    )


def pca_projected_mean_visual():
    points = ((0, 2), (1, 5), (5, 11))

    def mean(sample):
        return tuple(sum(values) / len(sample) for values in zip(*sample))

    def project(x, y):
        coordinate = (x + y) / 2
        return coordinate, coordinate

    def position(x, y):
        return 121 + 20 * x, 264 - 20 * y

    def movement(start, end):
        return f'--dx:{start[0]-end[0]:g}px;--dy:{start[1]-end[1]:g}px'

    def guide(start, end):
        return f'<path class="pca-mean-guide" d="M{start[0]:g} {start[1]:g}L{end[0]:g} {end[1]:g}"/>'

    projected = [project(*point) for point in points]
    original_mean = mean(points)
    projected_mean = mean(projected)
    mean_projection = project(*original_mean)
    ticks = range(2, 11, 2)
    grid = "".join(
        f'<path class="concept-gridline" d="M{position(t,0)[0]} 28V264 M121 {position(0,t)[1]}H352"/>'
        for t in ticks
    )
    grid += ('<path class="concept-axis" d="M96 264H352 M121 28V277"/>'
             '<text class="concept-hint" x="109" y="280">0</text>'
             '<text class="concept-hint" x="351" y="281">X₁</text>'
             '<text class="concept-hint" x="102" y="23">X₂</text>')
    line = (pca_vector(position(-.45, -.45), position(9.8, 9.8), 2)
            + '<text class="concept-hint projection-unit-text" x="328" y="68">Direction u₁</text>')
    blue_points = "".join(concept_point(*position(*point), 0, 5) for point in points)
    individual_projections = ""
    for i, (point, projection) in enumerate(zip(points, projected, strict=True)):
        start, end = position(*point), position(*projection)
        individual_projections += (
            guide(start, end)
            + f'<circle class="concept-p1 pca-mean-moving" cx="{end[0]:g}" cy="{end[1]:g}" r="5" '
              f'style="{movement(start, end)};--delay:{i*110}ms"/>'
        )
    original_center = position(*original_mean)
    projected_center = position(*mean_projection)
    cards = []
    routes = (
        ("Project the points, then average",
         "The blue points first move onto the diagonal. Their orange projections have a mean at (4, 4).",
         f'<g class="pca-mean-first pca-mean-individual">{individual_projections}</g>',
         "", projected_mean),
        ("Average the points, then project",
         "First find the mean of the blue points at (2, 6). Project that mean onto the diagonal to reach (4, 4).",
         f'<g class="pca-mean-first"><circle class="pca-mean-original" cx="{original_center[0]:g}" cy="{original_center[1]:g}" r="6"/>'
         f'<text class="concept-hint pca-mean-original-label" x="{original_center[0]-12:g}" y="{original_center[1]-10:g}" '
         f'text-anchor="end">Mean ({original_mean[0]:g}, {original_mean[1]:g})</text></g>',
         guide(original_center, projected_center), mean_projection),
    )
    for title, description, first, second, result in routes:
        x, y = position(*result)
        shift = movement(original_center, (x, y)) if second else movement((x, y), (x, y))
        end = (f'<g class="pca-mean-second">{second}'
               f'<circle class="pca-mean-moving concept-p2" cx="{x:g}" cy="{y:g}" r="6" style="{shift}"/></g>'
               f'<g class="pca-mean-match"><circle cx="{x:g}" cy="{y:g}" r="12"/>'
               f'<text class="concept-hint projection-unit-text" x="{x+16:g}" y="{y+14:g}">({result[0]:g}, {result[1]:g})</text></g>')
        plot = concept_plot(description, grid + line + blue_points + first + end, 450, 288)
        cards.append(f'<article class="pca-sequence-card"><header><h3>{title}</h3></header>{plot}</article>')
    stages = ("Start with the same points", "Project each point on the left. Find the mean on the right.",
              "Average the projections on the left. Project the mean on the right.",
              "Both calculations land at the same point")
    return pca_sequence(stages, "".join(cards), "pca-mean-sequence")


def pca_component_order():
    points, angle = pca_diagonal_cloud()
    origin = (224, 120)
    u, v = cos(angle), sin(angle)
    dx, dy = 82 * u, 82 * v
    dots = "".join(concept_point(origin[0] + 15*x, origin[1] - 15*y, "neutral", 2) for x, y in points)
    tip_first = (origin[0] + dx, origin[1] - dy)
    tip_second = (origin[0] - dy, origin[1] - dx)
    direction = (
        '<path class="concept-gridline" d="M37 120H411 M224 16V220"/>'
        f'<g opacity=".42">{dots}</g>'
        + pca_vector(origin, tip_first, 2)
        + pca_vector(origin, tip_second, 0)
        + f'<text class="concept-hint projection-unit-text" x="{tip_first[0]+10:.2f}" y="{tip_first[1]-7:.2f}">First PC</text>'
        + f'<text class="concept-hint projection-point-text" x="{tip_second[0]-10:.2f}" y="{tip_second[1]-6:.2f}" text-anchor="end">Second PC</text>'
    )
    plot = concept_plot(
        "The first principal component points along the longest spread of the cloud. The second is perpendicular to it.",
        direction, 450, 233,
    )
    ranks = (
        ("First PC", "The largest eigenvalue gives the direction with the most spread."),
        ("Second PC", "The second-largest eigenvalue gives the direction with the most spread among directions perpendicular to the first PC."),
        ("j-th PC", "Use the eigenvector that goes with the j-th largest eigenvalue."),
    )
    cards = "".join(f'<div><dt>{label}</dt><dd>{description}</dd></div>' for label, description in ranks)
    return '<div class="pca-figure-pair pca-order-figure">' + plot + f'<dl class="pca-order-ranks">{cards}</dl></div>'


def pca_projection_visual(equation):
    origin = (104, 151)
    plot = concept_plot(
        "The dashed perpendicular from observation x i lands on the orange projection point. "
        "The signed distance from the origin along the green unit direction is the PCA score.",
        '<path class="concept-axis" d="M38 151H385 M104 20V190"/>'
        '<path class="projection-direction" d="M76 179L231 24"/>'
        '<path class="projection-distance" d="M104 151L184 71"/>'
        '<path class="concept-dash" d="M224 111L184 71"/>'
        '<path class="projection-right-angle" d="M176 79l8 8 8 -8"/>'
        + pca_vector(origin, (132,123), 2)
        + concept_point(224,111,0,6) + concept_point(184,71,1,6)
        + '<path class="projection-unit-leader" d="M122 95L128 117"/>'
        '<text class="concept-hint projection-unit-text" x="118" y="92" text-anchor="end">Unit direction u₁</text>'
        '<text class="concept-hint projection-point-text" x="240" y="115">Observation xᵢ</text>'
        '<text class="concept-hint projection-foot-text" x="201" y="70">Projection point</text>'
        '<text class="concept-hint" x="90" y="172">0</text>', 420, 200)
    return ('<div class="pca-figure-pair pca-score-figure">' + plot
            + '<div class="concept-card pca-formula-card">'
            + equation(r"\text{Score}=u_1^\top x_i") + '</div></div>')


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


@lru_cache(maxsize=1)
def pca_digits():
    path = Path(__file__).resolve().parents[1] / "data" / "pca-digits.json"
    return loads(path.read_text(encoding="utf-8"))


def digit_pixels(values, label, slot=""):
    pixels = "".join(
        f'<rect x="{i%8}" y="{i//8}" width="1" height="1" fill="rgb({gray},{gray},{gray})"/>'
        for i, value in enumerate(values)
        for gray in [round(255 * min(16, max(0, value)) / 16)]
    )
    return f'<svg class="digit-pixels" viewBox="0 0 8 8" role="img" aria-label="{label}" {slot}>{pixels}</svg>'


def pca_application_overview():
    reconstruction = pca_digits()["reconstructions"]["8"]["images"][3]
    thumb = digit_pixels(reconstruction, "A handwritten three reconstructed from eight components")
    scatter = concept_plot(
        "An example of a two-dimensional view of component scores.",
        '<path class="concept-axis" d="M22 124H234 M22 124V16"/>'
        + "".join(concept_point(57 + x,151 - y, color, 3.2)
                  for color,x,y in [(0,2,68),(0,15,67),(0,4,91),(0,26,79),(0,21,92),
                                     (1,90,65),(1,95,86),(1,111,63),(1,124,80),
                                     (2,139,112),(2,154,115),(2,154,130),(2,145,128)]),256,145)
    whitened = concept_plot(
        "A tilted cloud before preprocessing and a more evenly spread one afterward.",
        '<path class="concept-axis" d="M17 76H101 M59 37V119 M155 76H239 M197 37V119 M113 76h28m-7 -6l7 6l-7 6"/>'
        + "".join(concept_point(59+10*x, 76-10*y, 0, 3.1)
                  for x,y in [(-3,-2),(-2,-1),(-1,-1.5),(0,0),(1,.5),(2,1.3),(3,2)])
        + "".join(concept_point(197+10*x, 76-10*y, 2, 3.1)
                  for x,y in [(-2,-1),(-2,1),(-1,-2),(0,0),(1,2),(2,-1),(2,1)]),256,145)
    return '<div class="pca-application-overview">' + concept_grid(
        concept_card("Compression", "Keep a short list of scores.", f'<div class="digit-thumb">{thumb}</div>'),
        concept_card("Visualization", "Plot two or three scores.", scatter),
        concept_card("Preprocessing", "Change the geometry for another method.", whitened),
    ) + '</div>'


def pca_compression_story():
    return concept_grid(
        concept_card("Store", "Save one score per retained component. Each score measures how far and in which direction the observation lies from the mean along that component."),
        concept_card("Reconstruct", "Start at the original mean because the scores measure departures from that center. Move along each component by its saved score, reversing direction for negative scores. If all the saved scores are zero, you get the mean itself."),
    )


def pca_compression_demo():
    data = pca_digits()
    first, default_count = 3, 8
    frame = data["reconstructions"][str(default_count)]
    counts = data["components"]
    sample_size = len(data["labels"])
    payload = dumps({key:data[key] for key in ("originals", "components", "reconstructions")}, separators=(",",":"))
    options = "".join(f'<option value="{i}"{" selected" if i==first else ""}>{i}</option>' for i in range(10))
    return (
        '<div class="pca-digit-demo" data-digit-compression data-no-slide-wheel>'
        '<div class="pca-digit-toolbar"><label>Digit <select data-digit-choice>' + options + '</select></label>'
        f'<label>Components kept <input type="range" min="0" max="{len(counts)-1}" value="{counts.index(default_count)}" data-digit-components>'
        f'<output data-digit-count>{default_count}</output></label></div>'
        '<div class="pca-digit-compression-grid"><figure>'
        + digit_pixels(data["originals"][first], "Original handwritten digit", "data-digit-original")
        + '<figcaption>Original image</figcaption></figure><figure>'
        + digit_pixels(data["meanImage"], f"Mean image of the {sample_size} handwritten digits used to fit PCA", "data-digit-mean")
        + f'<figcaption>Mean image · all {sample_size} digits</figcaption></figure><figure>'
        + digit_pixels(frame["images"][first], "Reconstructed handwritten digit", "data-digit-reconstructed")
        + '<figcaption>Reconstruction</figcaption></figure>'
        '<div class="pca-digit-stats" aria-live="polite">'
        f'<div><span>Variance retained across all images</span><strong data-digit-variance>{frame["variance"]:g}%</strong></div>'
        f'<div><span>Pixel RMSE for this image</span><strong data-digit-error>{frame["rmse"][first]:g}</strong></div>'
        '</div></div>'
        f'<script type="application/json">{payload}</script></div>'
    )


PCA_VISUAL_DIGIT = 2


def pca_visualization_example():
    data = pca_digits()
    digit = PCA_VISUAL_DIGIT
    pc1, pc2 = data["embeddings"]["PCA"][data["selected"][digit]]
    x, y = 186 + 9 * pc1, 100 - 9 * pc2
    image = '<div class="pca-visual-frame digit-thumb">' + digit_pixels(data["originals"][digit], f"Original handwritten digit {digit}") + '</div>'
    scores = (
        '<div class="pca-visual-frame pca-visual-scores">'
        f'<div><span>PC1</span><strong>{pc1:.2f}</strong></div>'
        f'<div><span>PC2</span><strong>{pc2:.2f}</strong></div></div>'
    )
    plot = concept_plot(
        f"The digit lands at PC1 {pc1:.2f} and PC2 {pc2:.2f}.",
        '<path class="concept-axis" d="M52 100H310 M186 18V162"/>'
        f'<path class="concept-dash" d="M{x:.2f} 100V{y:.2f}H186"/>'
        + concept_point(x, y, 2, 7)
        + '<text class="concept-hint" x="303" y="120">PC1</text>'
        '<text class="concept-hint" x="195" y="22">PC2</text>'
        '<text class="concept-hint" x="194" y="119">0</text>'
        f'<text class="concept-hint" x="{x:.2f}" y="{y-13:.2f}" text-anchor="middle">Digit {digit}</text>',
        360, 178,
    )
    return '<div class="pca-application-overview">' + concept_grid(
        concept_card("Start with one image", "Each pixel is a feature. One image becomes one point on the map.", image),
        concept_card("Keep two scores", "PC1 captures the most variance. PC2 captures the most remaining variance in a perpendicular direction.", scores),
        concept_card("Use the scores as coordinates", "Nearby points are similar along these two directions. Differences along other components can disappear from the plot.",
                     '<div class="pca-visual-frame">' + plot + '</div>'),
    ) + '</div>'


def pca_tsne_reading():
    return concept_grid(
        concept_card("PCA", "PCA gives reusable coordinates. Use the same projection to compute coordinates for new points."),
        concept_card("t-SNE", "Use t-SNE mainly to explore which points are similar."),
    )


def pca_digit_comparison():
    data = pca_digits()
    data_keys = ("labels", "selected", "originalNeighbors", "originals", "embeddings", "pcaAxes")
    payload = dumps({key:data[key] for key in data_keys}, separators=(",",":"))
    options = "".join(f'<option value="{i}"{" selected" if i == PCA_VISUAL_DIGIT else ""}>{i}</option>' for i in range(10))
    colors = ("#8fadff", "#ffae85", "#7ee4d0", "#ffc95c", "#e7a5f8",
              "#91d780", "#ff8db8", "#72c9fc", "#c2aafa", "#b8c5d3")
    key = "".join(f'<span><i style="background:{color}"></i>{digit}</span>' for digit,color in enumerate(colors))
    figures = "".join(
        f'<figure class="pca-embedding-panel"><figcaption>{title}<output data-retained-neighbors></output></figcaption>'
        f'<svg viewBox="0 0 430 285" role="img" aria-label="{title} map" data-embedding="{kind}"></svg>'
        + ('<p class="pca-selected-scores" data-selected-pca-scores aria-live="polite"></p>' if kind == "PCA" else "")
        + '</figure>'
        for title,kind in (("PCA · first two components","PCA"),("t-SNE · local similarities","tsne"))
    )
    return (
        '<div class="pca-digit-demo" data-digit-embedding data-no-slide-wheel>'
        '<div class="pca-digit-toolbar"><label>Highlight digit <select data-digit-choice>' + options + '</select></label>'
        '<label>t-SNE setting <select data-tsne-setting>'
        '<option value="5 / 17">Perplexity 5 · seed 17</option>'
        '<option value="30 / 17" selected>Perplexity 30 · seed 17</option>'
        '<option value="60 / 17">Perplexity 60 · seed 17</option>'
        '<option value="30 / 43">Perplexity 30 · seed 43</option></select></label>'
        + digit_pixels(data["originals"][PCA_VISUAL_DIGIT], "Selected handwritten digit", "data-digit-original")
        + '</div><div class="pca-embedding-grid">' + figures + '</div>'
        '<div class="pca-embedding-legend"><span>Digit labels · used only for coloring</span>' + key
        + '</div>' + f'<script type="application/json">{payload}</script></div>'
    )


def preprocessing_methods():
    entries = (
        ("Normalization", "Put each feature on a common fitted range.",
         [(32,90),(63,100),(110,73),(151,96),(195,55)], 0),
        ("Standardization", "Give each original feature mean zero and variance one.",
         [(55,114),(82,84),(112,75),(132,55),(154,35)], 1),
        ("PCA Whitening", "Rotate to principal axes and give every retained direction unit variance.",
         [(75,103),(78,59),(112,77),(148,53),(151,104)], 2),
    )
    cards = []
    for heading, description, points, group in entries:
        axes = '<path class="concept-axis" d="M22 125H202 M22 125V22"/>' if group==0 else (
            '<path class="concept-axis" d="M24 77H202 M112 20V135"/>')
        chart = concept_plot(heading, axes + "".join(concept_point(x,y,group,5) for x,y in points), 224,145)
        cards.append(concept_card(heading, description, chart))
    return '<div class="pca-application-overview">' + concept_grid(*cards) + '</div>'


PREPROCESSING_RAW_TICKS = ((-15, -10, -5, 0, 5, 10, 15, 20), (-3, -2, -1, 0, 1, 2, 3))
PREPROCESSING_UNIT_TICKS = ((0, .5, 1), (0, .5, 1))
PREPROCESSING_Z_TICKS = ((-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2))


@lru_cache
def preprocessing_course_points():
    source = Path(__file__).resolve().parents[1] / "data" / "two_gaussian_blobs.json"
    traces = loads(source.read_text(encoding="utf-8"))["data"]
    return tuple(tuple(zip(trace["x"], trace["y"], strict=True)) for trace in traces)


def preprocessing_coordinates(point):
    return "(" + ", ".join(f"{value:.2f}".replace("-", "−") for value in point) + ")"


def preprocessing_scatter_plot(title, points, ticks, selected, wide, scaled, equal=False, center_line=(),
                               axis_labels=("X₁", "X₂")):
    width = 620 if wide else 414
    bounds = (width / 2 - 99, width / 2 + 99, 14, 212) if scaled else (48, width - 25, 14, 212)
    left, right, top, bottom = bounds
    xs, ys = ticks
    # Leave room for markers at the fitted endpoints, and keep the range fixed while selecting points.
    margins = (.06, .06) if scaled else (.08, .1)
    xmin, xmax = xs[0] - (xs[-1] - xs[0]) * margins[0], xs[-1] + (xs[-1] - xs[0]) * margins[0]
    ymin, ymax = ys[0] - (ys[-1] - ys[0]) * margins[1], ys[-1] + (ys[-1] - ys[0]) * margins[1]
    if equal:
        units_per_pixel = max((xmax - xmin) / (right - left), (ymax - ymin) / (bottom - top))
        mean_x, mean_y = (xmin + xmax) / 2, (ymin + ymax) / 2
        x_half, y_half = (right - left) * units_per_pixel / 2, (bottom - top) * units_per_pixel / 2
        xmin, xmax = mean_x - x_half, mean_x + x_half
        ymin, ymax = mean_y - y_half, mean_y + y_half
        if y_half > ys[-1] - ys[0]:
            # Use a coarser scale to label the extra vertical space.
            ys = tuple(y for y in range(-50, 51, 5) if ymin < y < ymax)

    def xy(x, y):
        return left + (x - xmin) / (xmax - xmin) * (right - left), bottom - (y - ymin) / (ymax - ymin) * (bottom - top)

    grid = []
    for tick in xs:
        x, _ = xy(tick, 0)
        grid.append(f'<path class="{"concept-axis" if tick == 0 else "concept-gridline"}" d="M{x:.2f} {top}V{bottom}"/>'
                    f'<text class="concept-hint" x="{x:.2f}" y="{bottom+16}" text-anchor="middle">{fmt(tick)}</text>')
    for tick in ys:
        _, y = xy(0, tick)
        grid.append(f'<path class="{"concept-axis" if tick == 0 else "concept-gridline"}" d="M{left} {y:.2f}H{right}"/>'
                    f'<text class="concept-hint" x="{left-8:g}" y="{y+4:.2f}" text-anchor="end">{fmt(tick)}</text>')
    dots = " ".join(f"M{x:.2f} {y:.2f}h.01" for x, y in (xy(*point) for point in points))
    markers = []
    for point, label, kind in selected:
        x, y = xy(*point)
        markers.append(f'<circle class="preprocess-marker {kind}" cx="{x:.2f}" cy="{y:.2f}" r="5.2"/>')
        if label:
            label_x = x - 9 if x > right - 35 else x + 9
            anchor = "end" if x > right - 35 else "start"
            label_y = y + 15 if y < top + 16 else y - 8
            markers.append(f'<text class="concept-hint preprocess-marker-label {kind}" x="{label_x:.2f}" '
                           f'y="{label_y:.2f}" text-anchor="{anchor}">{escape(label)}</text>')
    connector = ""
    if center_line:
        (x1, y1), (x2, y2) = (xy(*point) for point in center_line)
        connector = f'<path class="preprocess-center-line" d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}"/>'
    horizontal, vertical = axis_labels
    graphic = ("".join(grid) + f'<path class="preprocess-observations" d="{dots}"/>' + connector
               + "".join(markers)
               + f'<text class="concept-hint" x="{(left+right)/2:g}" y="249" text-anchor="middle">{horizontal}</text>'
               f'<text class="concept-hint" x="{left-33:g}" y="112" text-anchor="middle" '
               f'transform="rotate(-90 {left-33:g} 112)">{vertical}</text>')
    description = f"{title}. Scatterplot of {len(points)} observations on axes {horizontal} and {vertical}."
    if selected:
        description += " Highlighted: " + ", ".join(
            f"{label or 'selected point'} {preprocessing_coordinates(point)}" for point, label, _ in selected
        ) + "."
    return concept_plot(description, graphic, width, 255)


def preprocessing_scatter(title, points, ticks, selected=(), *, wide=False, scaled=False, center_line=(),
                          axis_labels=("X₁", "X₂")):
    fit = preprocessing_scatter_plot(title, points, ticks, selected, wide, scaled,
                                     center_line=center_line, axis_labels=axis_labels)
    if scaled:
        return fit
    equal = preprocessing_scatter_plot(title, points, ticks, selected, wide, scaled, equal=True,
                                       center_line=center_line, axis_labels=axis_labels)
    return f'<div data-aspect-plot="fit">{fit}</div><div data-aspect-plot="equal">{equal}</div>'


def preprocessing_aspect_control():
    return '<button type="button" class="preprocess-aspect-button" data-aspect-toggle aria-pressed="false">Equal axis scale</button>'


def preprocessing_original():
    points = sum(preprocessing_course_points(), ())
    return ('<div class="preprocess-original" data-preprocess-aspect="fit">'
            + '<div class="example-toolbar">' + preprocessing_aspect_control() + '</div>'
            + preprocessing_scatter("Raw feature values", points, PREPROCESSING_RAW_TICKS, wide=True)
            + '</div>')


def preprocessing_pca_comparison():
    points = sum(preprocessing_course_points(), ())
    x_values, y_values = zip(*points)
    mean_x, mean_y = sample_mean(x_values), sample_mean(y_values)
    variance_x, variance_y = stdev(x_values)**2, stdev(y_values)**2
    angle = .5 * atan2(2 * covariance(x_values, y_values), variance_x - variance_y)
    along, across = cos(angle), sin(angle)
    centered = ((x - mean_x, y - mean_y) for x, y in points)
    scores = tuple((along*x + across*y, -across*x + along*y) for x, y in centered)
    selected = min(range(len(points)), key=lambda index: dist(points[index], (13, 2.4)))

    panels = []
    for title, coordinates, axis_labels in (
        ("Before PCA", points, ("X₁", "X₂")),
        ("After PCA", scores, ("PC1", "PC2")),
    ):
        xs, ys = zip(*coordinates)
        center_x, center_y = sample_mean(xs), sample_mean(ys)
        slope = covariance(xs, ys) / stdev(xs)**2
        trend = tuple((x, center_y + slope * (x - center_x)) for x in (min(xs), max(xs)))
        value = round(correlation(xs, ys), 2) or 0
        coefficient = f"{value:+.2f}" if value else "0.00"
        chart = preprocessing_scatter(
            title, coordinates, PREPROCESSING_RAW_TICKS, ((coordinates[selected], "", "pca-match"),),
            wide=True, center_line=trend, axis_labels=axis_labels,
        )
        panels.append(f'<figure><figcaption>{title}<span>Correlation {coefficient}</span></figcaption>'
                      f'{chart}</figure>')

    return ('<div class="preprocess-original preprocessing-pca-comparison" data-preprocess-aspect="fit">'
            + '<div class="example-toolbar">' + preprocessing_aspect_control()
            + '<span>Dashed line shows the overall trend. Orange marks the same point.</span></div>'
            + '<div class="preprocess-pair">' + "".join(panels) + '</div></div>')


def preprocessing_pair(original, transformed, title):
    return ('<div class="preprocess-pair">'
            f'<figure><figcaption>Original features</figcaption>{original}</figure>'
            f'<figure><figcaption>{escape(title)}</figcaption>{transformed}</figure></div>')


def preprocessing_row_example(standardized):
    groups = preprocessing_course_points()
    points = sum(groups, ())
    axes = tuple(zip(*points))
    if standardized:
        origins, scales = tuple(map(sample_mean, axes)), tuple(map(stdev, axes))
        title, ticks = "Standardized features", PREPROCESSING_Z_TICKS
        origin_label, scale_label = "mean", "sample SD"
    else:
        origins, scales = tuple(map(min, axes)), tuple(max(axis) - min(axis) for axis in axes)
        title, ticks = "Min–max normalized features", PREPROCESSING_UNIT_TICKS
        origin_label, scale_label = "minimum", "range"

    def transform(point):
        return tuple((value - origin) / scale for value, origin, scale in zip(point, origins, scales, strict=True))

    transformed = tuple(map(transform, points))
    candidates = (
        ("Point in the lower-left cloud", min(groups[1], key=lambda p: dist(p, (-10, -2)))),
        ("Point in the upper-right cloud", min(groups[0], key=lambda p: dist(p, (10, 2)))),
        ("Smallest X₁", min(points)),
        ("Largest X₂", max(points, key=lambda p: p[1])),
    )
    stats = " · ".join(f"{axis} {origin_label} {origin:.2f}, {scale_label} {scale:.2f}" for axis, origin, scale in
                       zip(("X₁", "X₂"), origins, scales, strict=True))
    views = []
    for name, point in candidates:
        selected = transform(point)
        before = preprocessing_scatter("Original features", points, PREPROCESSING_RAW_TICKS, ((point, "Selected", "tracked"),))
        after = preprocessing_scatter(title, transformed, ticks, ((selected, "Selected", "tracked"),), scaled=True)
        views.append((name, f"{preprocessing_coordinates(point)} becomes {preprocessing_coordinates(selected)}",
                      f"{stats}.", preprocessing_pair(before, after, title)))
    return "Highlight an observation", views


def preprocessing_outlier_example():
    groups = preprocessing_course_points()
    points = sum(groups, ())
    anchors = (min(groups[1], key=lambda p: dist(p, (-10, -2))), min(groups[0], key=lambda p: dist(p, (10, 2))))
    selected = tuple((point, label, "tracked") for point, label in zip(anchors, ("A", "B"), strict=True))
    raw_ticks = (tuple(range(-20, 101, 20)), PREPROCESSING_RAW_TICKS[1])
    xs, ys = zip(*points)
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    original_gap = (anchors[1][0] - anchors[0][0]) / (xmax - xmin)
    views = []
    for outlier_x in (None, 25, 45, 70, 100):
        high = xmax if outlier_x is None else outlier_x
        span = high - xmin

        def transform(point):
            x, y = point
            return (x - xmin) / span, (y - ymin) / (ymax - ymin)

        raw_marks = list(selected)
        if outlier_x is not None:
            raw_marks.append(((outlier_x, 0), "Outlier", "outlier"))
        before = preprocessing_scatter("Raw observations", points, raw_ticks, raw_marks)
        marks = [(transform(point), label, kind) for point, label, kind in raw_marks]
        horizontal_gap = transform(anchors[1])[0] - transform(anchors[0])[0]
        after = preprocessing_scatter("After refitting min–max", tuple(map(transform, points)),
                                      PREPROCESSING_UNIT_TICKS, marks, scaled=True)
        comparison = f"{horizontal_gap:.2f}" if outlier_x is None else f"{original_gap:.2f} → {horizontal_gap:.2f}"
        views.append(("No outlier" if outlier_x is None else str(outlier_x),
                      f"Horizontal gap from A to B after scaling: {comparison}",
                      f"The fitted X₁ maximum is {high:.2f}. The original 600 observations keep the same raw coordinates.",
                      preprocessing_pair(before, after, "After refitting min–max")))
    return "Outlier’s original X₁", views


def preprocessing_shape_example():
    random = Random(23)
    gaussian = tuple((random.gauss(3, 3.3), random.gauss(1.2, 1.1)) for _ in range(240))
    skewed = tuple((x, .1*x + random.gauss(0, .68)) for x in (random.gammavariate(2, 2.8) for _ in range(240)))
    views = []
    for name, points, raw_ticks, explanation in (
        ("Gaussian cloud", gaussian, ((-10, -5, 0, 5, 10, 15, 20), (-3, -2, -1, 0, 1, 2, 3, 4)),
         "The cloud stays roughly elliptical. The feature axes are now measured in standard deviations."),
        ("Right-skewed cloud", skewed, ((0, 5, 10, 15, 20, 25), (-2, -1, 0, 1, 2, 3, 4)),
         "Most points are on the left. The long tail to the right remains after changing units."),
        ("Two clouds", sum(preprocessing_course_points(), ()), PREPROCESSING_RAW_TICKS,
         "The two separated groups remain visible after both features are centered and scaled."),
    ):
        axes = tuple(zip(*points))
        centered = tuple(map(sample_mean, axes))
        scales = tuple(map(stdev, axes))
        transformed = tuple(tuple((v - m) / s for v, m, s in zip(point, centered, scales, strict=True)) for point in points)
        extent = max(2, ceil(max(abs(value) for point in transformed for value in point)))
        step = 1 if extent <= 3 else 2
        extent = ceil(extent / step) * step
        z_ticks = tuple(range(-extent, extent + 1, step))
        before = preprocessing_scatter("Original features", points, raw_ticks)
        after = preprocessing_scatter("Standardized features", transformed, (z_ticks, z_ticks), scaled=True)
        views.append((name, name, explanation, preprocessing_pair(before, after, "Standardized features")))
    return "Choose a 2D dataset", views


@lru_cache
def preprocessing_panel_groups():
    source = Path(__file__).resolve().parents[1] / "data" / "two_gaussian_blobs_panel.json"
    traces = loads(source.read_text(encoding="utf-8"))["data"]
    return tuple(tuple(zip(trace["x"], trace["y"], strict=True)) for trace in traces)


def preprocessing_whitened_tilt():
    groups = tuple(reversed(preprocessing_panel_groups()[-2:]))
    centers = tuple(tuple(map(sample_mean, zip(*group))) for group in groups)
    all_points = sum(groups, ())
    ticks = ((-3, -2, -1, 0, 1, 2, 3),) * 2
    names = ("Left cloud only", "Right cloud only")
    views = []
    for label, points, indices in (
        ("Both groups", all_points, (0, 1)),
        (names[0], groups[0], (0,)),
        (names[1], groups[1], (1,)),
    ):
        value = covariance(*zip(*points))
        marks = tuple((centers[i], f"Mean {i + 1}", "tracked") for i in indices)
        detail = ("The two clouds each lean down. The dashed line joining their centers leans up."
                  if points is all_points else "This cloud leans down. As you move right, the points tend to get lower.")
        chart = preprocessing_scatter("Whitened scores", points, ticks, marks, scaled=True,
                                      center_line=centers if points is all_points else (), axis_labels=("PC1", "PC2"))
        views.append((label, f"Sample covariance: {value:.2f}".replace("-0.00", "0.00"), detail, chart))
    return "Observations to display", views


def preprocessing_media(kind):
    controls = {
        "image": ('<label>Channel <select data-media-channel>'
                  '<option value="0">Red</option><option value="1">Green</option><option value="2">Blue</option>'
                  '</select></label><label>Inspect pixel <input aria-label="Inspect pixel" data-media-pixel '
                  'type="range" min="1" max="64" value="28"><output data-media-pixel-index>28</output></label>'),
        "audio": ('<button type="button" data-media-audio="original">Play original</button>'
                  '<button type="button" data-media-audio="transformed">Play transformed</button>'
                  '<button type="button" data-media-audio="stop" disabled>Stop</button>'),
        "cloud": ('<label>Rotate view <input type="range" min="-180" max="180" value="-26" data-media-angle></label>'
                  '<button type="button" class="preprocess-aspect-button" data-media-scale aria-pressed="false">Shared plot scale</button>'),
    }[kind]
    descriptions = {
        "image": "Channel of the same 8-by-8 pixel image",
        "audio": "Two channel waveforms over the first 25 milliseconds",
        "cloud": "3D points in a shared rotatable camera view",
    }
    data = f'<script type="application/json">{dumps(pca_digits()["originals"][3])}</script>' if kind == "image" else ""
    height = 425 if kind == "cloud" else 300
    return (
        f'<div class="pca-media-demo" data-preprocessing-media="{kind}" data-no-slide-wheel>'
        '<div class="example-toolbar"><label>Transformation <select data-media-mode>'
        '<option value="minmax">Min–max normalization</option><option value="standard">Standardization</option>'
        '<option value="whiten">PCA whitening</option></select></label>' + controls
        + '</div><div class="pca-media-panels">'
        + "".join(f'<figure><figcaption>{title}</figcaption><canvas width="640" height="{height}" '
                  f'role="img" aria-label="{descriptions[kind]}"></canvas><p data-media-summary></p></figure>'
                  for title in ("Original", "Transformed"))
        + '</div><p class="pca-media-detail" data-media-detail aria-live="polite"></p>'
        + data + '</div>'
    )


def whitening_mesh():
    return (
        '<div class="pca-media-demo pca-whitening-mesh" data-whitening-mesh data-no-slide-wheel><div class="example-toolbar">'
        '<button type="button" data-whitening-play>Animate steps</button>'
        '<label>Step <select data-whitening-stage><option value="0">Centered mesh</option>'
        '<option value="1">Apply Uᵀ</option><option value="2" selected>Apply L⁻¹ᐟ²</option></select></label>'
        '<label>Rotate camera <input type="range" min="-180" max="180" value="-30" data-media-angle></label>'
        '</div><div class="pca-media-panels">'
        + "".join(
            f'<figure><figcaption>{title}<span>{operation}</span></figcaption>'
            f'<canvas width="480" height="405" role="img" aria-label="{title} of the same spacecraft mesh"></canvas>'
            '<p data-whitening-stats></p></figure>'
            for title, operation in (
                ("Centered vertices", "Subtract the mean vector x̄"),
                ("Principal coordinates", "Multiply by Uᵀ"),
                ("Whitened coordinates", "Multiply by L⁻¹ᐟ²"),
            )
        ) + '</div><p class="pca-media-detail" data-whitening-detail aria-live="polite"></p></div>'
    )


def pca_standardized_tilt():
    points, _ = pca_diagonal_cloud()
    spread = [sqrt(sum(row[j]**2 for row in points)/(len(points)-1)) for j in (0,1)]
    return concept_grid(*(
        concept_card(
            heading, description,
            concept_plot(heading, '<path class="concept-axis" d="M20 110H310 M165 19V201"/>'
                         + "".join(concept_point(165+factor*x/sx,110-factor*y/sy,color,1.9) for x,y in points),
                         330,218),
        )
        for heading,description,sx,sy,factor,color in (
            ("Original feature axes", "The features tend to increase together.", 1,1,13,0),
            ("Standardized feature axes", "Each feature has unit variance. The upward tilt remains.", *spread,27,1),
        )
    ))


def whitening_quiz():
    def pair(values):
        return f"({fmt(values[0])}, {fmt(values[1])})"

    cases = (
        ((6, 2), ((6, 2), (.67, 2), (18, 2)), 2),
        ((-3, 1), ((-3, 1), (-9, 1), (-1, .33)), 0),
        ((0, -2), ((0, -.67), (0, 2), (0, -6)), 3),
        ((3, 0), ((3, 0), (9, 0), (.33, 0)), 1),
    )
    views = []
    for scores, distractors, answer_index in cases:
        choices = list(distractors)
        choices.insert(answer_index, (scores[0] / 3, scores[1]))
        buttons = "".join(
            f'<button type="button" data-whitening-answer="{str(index == answer_index).lower()}">'
            f'{pair(choice)}</button>'
            for index, choice in enumerate(choices)
        )
        quiz = ('<div class="whitening-quiz" data-whitening-quiz>'
                f'<div class="whitening-answers" role="group" aria-label="Whitened scores">{buttons}</div>'
                '<div class="whitening-feedback" role="status"></div></div>')
        views.append((pair(scores), f"Scores before whitening {pair(scores)}",
                      "The first number is the PC1 score. The second is the PC2 score.", quiz))
    return "Choose starting scores", views


def distance_scale_view(factor):
    def comparison_plot(title, a_x):
        origin_x, origin_y, unit = 48, 169, 37
        distance_a, distance_b = hypot(a_x, 1), 3
        nearest = "A" if distance_a < distance_b else "B"
        body = '<path class="concept-axis" d="M48 18V169H395"/>'
        for tick in (2, 4, 6, 8):
            x = origin_x + unit * tick
            body += (f'<path class="concept-gridline" d="M{x} 18V169"/>'
                     f'<text class="concept-hint" x="{x}" y="190" text-anchor="middle">{tick}</text>')
        for tick in range(1, 5):
            y = origin_y - unit * tick
            body += (f'<path class="concept-gridline" d="M48 {y}H395"/>'
                     f'<text class="concept-hint" x="35" y="{y + 5}" text-anchor="end">{tick}</text>')

        body += ('<text class="concept-hint" x="400" y="174">X₁</text>'
                 '<text class="concept-hint" x="38" y="14">X₂</text>')
        for label, x, y, color in (("A", a_x, 1, 0), ("B", 0, 3, 1)):
            px, py = origin_x + x * unit, origin_y - y * unit
            style = f"neighbor-link neighbor-color-{color}"
            if label == nearest:
                style += " is-nearest"
            body += f'<path class="{style}" d="M{origin_x} {origin_y}L{px:g} {py:g}"/>'
            body += concept_point(px, py, color, 6)
            body += (f'<text class="concept-hint concept-p{color}" x="{px + 11:g}" y="{py - 8:g}">'
                     f'{label} ({fmt(x)}, {y})</text>')
        body += (f'<circle class="concept-selected" cx="{origin_x}" cy="{origin_y}" r="6"/>'
                 f'<text class="concept-hint" x="{origin_x}" y="200" text-anchor="middle">Q (0, 0)</text>')
        plot = concept_plot(
            f"{title}. Point A at ({fmt(a_x)}, 1) is {distance_a:.2f} from Q. "
            f"Point B at (0, 3) is {distance_b:.2f} from Q. {nearest} is closer.", body, 436, 210
        )
        distances = []
        for label, value, color in (("A", distance_a, 0), ("B", distance_b, 1)):
            result = " · closest" if label == nearest else ""
            style = f"neighbor-color-{color}" + (" is-nearest" if result else "")
            distances.append(f'<span class="{style}">Q to {label} <strong>{value:.2f}</strong>{result}</span>')
        return (f'<figure><figcaption>{title}</figcaption>{plot}'
                f'<div class="neighbor-distances">{"".join(distances)}</div></figure>')

    rescaled_x = 8 * factor
    heading = "A becomes the nearest point" if hypot(rescaled_x, 1) < 3 else "B is still the nearest point"
    if factor == 1:
        detail = "Multiplying by 1 leaves the coordinates and distances the same."
    else:
        detail = f"A moves left from X₁ = 8 to X₁ = {fmt(rescaled_x)}. B stays put because its X₁ is zero."
    visual = ('<div class="preprocess-pair neighbor-comparison">'
              + comparison_plot("Original coordinates", 8)
              + comparison_plot(f"After multiplying X₁ by {fmt(factor)}", rescaled_x)
              + '</div>')
    return heading, detail, visual


def pca_whitening_stages(equation):
    points, theta = pca_diagonal_cloud()
    cos_theta, sin_theta = cos(theta), sin(theta)
    coordinates = [(cos_theta*x + sin_theta*y, -sin_theta*x + cos_theta*y) for x,y in points]
    sx, sy = [sqrt(sum(row[j]**2 for row in coordinates)/(len(points)-1)) for j in (0,1)]
    principal = [(3*x/sx, y/sy) for x,y in coordinates]
    highlighted = min(range(len(principal)), key=lambda i: dist(principal[i], (3.4, .8)))
    angle = pi/6
    u,v = cos(angle),sin(angle)
    centered = [(u*x-v*y,v*x+u*y) for x,y in principal]
    original = [(x+1.1,y+.75) for x,y in centered]
    whitened = [(x/3,y) for x,y in principal]
    all_positions = original + centered + principal + whitened
    scale = min(180 / max(abs(x) for x, _ in all_positions),
                88 / max(abs(y) for _, y in all_positions))
    views = []
    stages = (
        ("Original", "Start with the original coordinates",
         "The cloud is offset from the origin and tilted.", original, ("Feature 1", "Feature 2")),
        ("1 · Center", "Subtract the mean vector",
         "Take the mean away from each point. The cloud moves to the origin.", centered, ("Feature 1", "Feature 2")),
        ("2 · Rotate", "Multiply by the transpose of U",
         "Take a dot product with each principal direction to get its score. The new scores have zero covariance.", principal, ("PC1", "PC2")),
        ("3 · Rescale", "Divide each score by its standard deviation",
         "Multiply by the inverse square-root of L. Here we divide the first score by 3 and the second by 1.", whitened, ("Whitened 1", "Whitened 2")),
    )
    for index, (step, title, detail, points, axes) in enumerate(stages):
        terms = [r"x_i", r"(x_i-\bar x)", r"\boldsymbol U^\top", r"\boldsymbol L^{-1/2}"]
        terms[index] = rf"\textcolor{{whitening-active}}{{{terms[index]}}}"
        source, center, rotate, rescale = terms
        formula = equation(rf"{source}\mapsto {rescale}{rotate}{center}")
        ox,oy = 239,119
        x,y=points[highlighted]
        body = '<path class="concept-axis" d="M54 119H420 M239 21V220"/>'
        body += f'<text class="concept-hint" x="420" y="144" text-anchor="end">{axes[0]}</text>'
        body += f'<text class="concept-hint" x="248" y="35">{axes[1]}</text>'
        body += "".join(concept_point(ox+scale*a,oy-scale*b,0,3.3) for a,b in points)
        body += f'<circle class="concept-selected" cx="{ox+scale*x:g}" cy="{oy-scale*y:g}" r="8"/>'
        body += f'<text class="concept-hint" x="36" y="229">Selected point ({x:.2f}, {y:.2f})</text>'
        chart = concept_plot(f"{title}. Selected point ({x:.2f}, {y:.2f}).", body, 448, 242)
        views.append((step, title, detail, chart, formula))
    return "Transformation step", views


def lesson_visual(key, equation):
    if key.startswith("pca-feature-space-"):
        return pca_feature_space(int(key.rsplit("-", 1)[1]))
    if key == "pca-spread-recap":
        return pca_spread_recap()
    if key == "pca-space-basis":
        return pca_basis_visual()
    if key == "unit-projection-intro":
        return unit_projection_intro(equation)
    if key == "pca-eigen-recap":
        return pca_eigen_visual(equation)
    if key == "pca-notation":
        return pca_notation(equation)
    if key == "pca-maximum-variance":
        return pca_maximum_variance()
    if key == "pca-projected-mean-visual":
        return pca_projected_mean_visual()
    if key == "pca-component-order":
        return pca_component_order()
    if key in {"preprocessing-image", "preprocessing-audio", "preprocessing-cloud"}:
        return preprocessing_media(key.removeprefix("preprocessing-"))
    if key == "whitening-mesh":
        return whitening_mesh()
    pca_application_visuals = {
        "pca-applications": pca_application_overview,
        "pca-compression-story": pca_compression_story,
        "pca-digits-compression": pca_compression_demo,
        "pca-visualization-example": pca_visualization_example,
        "pca-digits-comparison": pca_digit_comparison,
        "pca-tsne-reading": pca_tsne_reading,
        "preprocessing-methods": preprocessing_methods,
        "preprocessing-pca-comparison": preprocessing_pca_comparison,
        "pca-standardized-tilt": pca_standardized_tilt,
    }
    if key in pca_application_visuals:
        return pca_application_visuals[key]()
    if key == "pca-projection":
        return pca_projection_visual(equation)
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
    cases["neighbor-scale"] = ("Multiply X₁ by", [(fmt(factor), *distance_scale_view(factor))
                             for factor in (.25, .5, .75, 1)])
    cases["minmax"] = preprocessing_row_example(standardized=False)
    cases["outlier"] = preprocessing_outlier_example()
    cases["standardize"] = preprocessing_row_example(standardized=True)
    cases["shape"] = preprocessing_shape_example()
    cases["whitened-tilt"] = preprocessing_whitened_tilt()
    cases["whiten"] = whitening_quiz()
    return cases
