"""Build the published clustering and feature analysis decks, handouts and course entries.

Requires latex2mathml. Run with Python from any directory.
"""

from functools import lru_cache
from html import escape, unescape
from importlib import import_module
from json import dumps, loads
from pathlib import Path
import re
from unicodedata import lookup, name

from latex2mathml.converter import convert

CONTENT_MODULE = import_module("lecture-content")
LECTURES = CONTENT_MODULE.LECTURES
EXAMPLES_MODULE = import_module("lecture-examples")
EXAMPLES = EXAMPLES_MODULE.examples()
COURSE = Path(__file__).resolve().parents[3]
SHARED = "../_shared/clustering"
LEGACY_FEATURE_FOLDERS = {4: "18_Clustering_Part_4", 5: "19_Clustering_Part_5"}
PCA_APPLICATION_QUESTIONS = ("L07-O02",)
COURSE_CLOSE_TITLE = "Thank you for participating in the course!"
COURSE_CLOSE_MESSAGE = "I hope you enjoyed it. See you during the labs!"
COURSE_HOME_LINK = (
    '<a aria-label="Course home — all slides and handouts" class="course-home-button" href="../index.html" title="All slides and handouts">'
    '<svg aria-hidden="true" fill="none" height="18" stroke="currentColor" stroke-linecap="round" '
    'stroke-linejoin="round" stroke-width="1.8" viewBox="0 0 24 24" width="18">'
    '<path d="M3 10.5 12 3l9 7.5M5 9v12h5v-7h4v7h5V9"></path></svg><span>Course home</span></a>'
)
QUESTION_PARTS = [
    ("L07-C01", "L07-C02", "L07-C03", "L07-C04", "L07-O01"),
    ("L07-C05", "L07-C06"),
    ("L07-C07", "L07-O03"),
    ("L07-C12", "L07-C17", "L07-C13", "L07-C11", "L07-C14", "L07-C08"),
    PCA_APPLICATION_QUESTIONS + ("L07-C15", "L07-C09", "L07-C16", "L07-C10"),
]
DECK_QUESTION_EXCLUSIONS = {
    2: ("L07-C05", "L07-C06"),
    4: ("L07-C14",),
    5: ("L07-C15", "L07-C09", "L07-C10"),
}
FORMULA_BUILDS = {
    "objective": ("rows", ("Choose centroids and assignments",
                            "Expand the distortion", "Require one assignment per observation")),
    "assign": ("rows", ("Optimize the assignments", "Expand the distortion",
                         "Require one assignment per observation")),
    "update": ("rows", ("Optimize the centroids",
                         "Expand the distortion with assignments fixed",
                         "Each new center is the mean of all points in its cluster")),
    "mean-derivative": ("implications", ("Differentiate with respect to the centroid",
                                         "Set the derivative to zero",
                                         "Collect the centroid terms", "Isolate the centroid")),
    "silhouette": ("equalities", ("Define the within-cluster average", "Expand the average")),
    "silhouette-other": ("equalities", ("Choose the nearest alternative cluster",
                                         "Expand each cluster’s average")),
    "silhouette-reading": ("clauses", ("Compute the point’s score", "Read the range")),
    "silhouette-coefficient": ("clauses", ("Average the scores for one K",
                                           "Find the highest average")),
}
FORMULA_LABELS = {
    "gaussian": r"$p_{X\mid Y}(x\mid k)$ = likelihood",
    "mixture-prior": r"$p_Y(k)=\pi_k$ = prior",
    "mixture": r"$p_X(x)$ = evidence",
    "posterior": r"$p_{Y\mid X}(k\mid x)$ = posterior",
}
BAYES_HIGHLIGHTS = {
    "posterior-preview": "posterior",
    "gaussian": "likelihood",
    "mixture-prior": "prior",
    "mixture": "evidence",
    "posterior": "posterior",
}
BAYES_TERMS = (
    ("Posterior", r"$p_{Y\mid X}(y\mid x)$",
     "Chance that this point came from cluster $y$ after we see its features $x$."),
    ("Likelihood", r"$p_{X\mid Y}(x\mid y)$",
     "How densely points from cluster $y$ fall near $x$."),
    ("Prior", r"$p_Y(y)$",
     "Chance that a random point came from cluster $y$ before we see its features."),
    ("Evidence", r"$p_X(x)$",
     "Density of the whole mixture at $x$. Add each cluster’s density weighted by its prior."),
)
POSTERIOR_NOTATION = (
    ("Cluster indices",
     "$k$ is the cluster we are asking about. Keep it fixed in the numerator.",
     "$y$ runs over all $K$ clusters in the denominator, including $k$."),
    ("Point and membership",
     "$X$ is the random feature vector, $x$ is the observed vector, and $Y$ is the hidden cluster label.",
     r"$p_{Y\mid X}(k\mid x)$ is the probability that $x$ belongs to cluster $k$.",
     "$c$ is the hard label. Argmax picks the cluster with the largest posterior."),
    ("Gaussian contributions",
     r"$\pi_k$, $\mu_k$, and $\Sigma_k$ are cluster $k$’s prior, mean, and covariance matrix. Use the same meanings for subscript $y$.",
     r"$\mathcal N$ gives the Gaussian density at $x$. The denominator adds the weighted densities to give the evidence $p_X(x)$."),
)
INTERACTIVE_VISUALS = {
    "silhouette-worked": ("Average the squared distances to the other points in its cluster",
                          "Find the closest alternative cluster",
                          "Combine both averages into one score"),
}
SWEEP_SLIDERS = {
    "mean", "assignment", "weighted", "merge-count", "cut", "projection", "outlier", "neighbor-scale",
}
PREPROCESSING_EXAMPLES = {"minmax", "outlier", "standardize", "shape"}
TAKEAWAYS = (
    ["Assign points to centroids and recompute the means.",
     "Explain why distortion falls as more centroids are allowed.",
     "Use an elbow or mean silhouette to compare useful values of K."],
    ["Calculate a posterior from weighted component densities.",
     "Interpret each parameter update as a weighted calculation.",
     "Alternate between calculating soft memberships and updating the mixture."],
    ["Connect soft memberships and Gaussian mixture updates through EM.",
     "Build a dendrogram and choose a partition by cutting it.",
     "Explain how the linkage rule can change the next merge."],
    ["Calculate a score along a principal direction.",
     "Connect an eigenvalue to the variance that its component captures.",
     "Order the principal directions by the variance they capture."],
    ["Use principal component scores for compression, reconstruction, and visualization.",
     "Distinguish range scaling, variance scaling and whitening.",
     "Explain how whitening uses the PCA directions and eigenvalues.",
     "Apply the same fitted transformation to new observations."],
)
READING = (
    "G. James et al., <cite>An Introduction to Statistical Learning with Applications in Python</cite>, chapter 12.",
    "C. M. Bishop, <cite>Pattern Recognition and Machine Learning</cite>, chapters 9 and 12.",
    '<a href="https://www.jmlr.org/beta/papers/v9/vandermaaten08a.html">Van der Maaten and Hinton, <cite>Visualizing Data using t-SNE</cite></a>.',
    '<a href="https://doi.org/10.23915/distill.00002">Wattenberg, Viégas, and Johnson, <cite>How to Use t-SNE Effectively</cite></a>.',
    '<a href="https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html">scikit-learn handwritten digits dataset</a>.',

)


def folder(part):
    if part <= 3:
        return f"{part + 14:02d}_Clustering_Part_{part}"
    return f"{part + 14:02d}_Feature_Analysis_Part_{part - 3}"


def category_and_part(part):
    return ("Clustering", part) if part <= 3 else ("Feature analysis", part - 3)


def title(part):
    category, number = category_and_part(part)
    return f"{category} · Part {number}"


def write(path, content):
    target = COURSE / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() or target.read_text(encoding="utf-8") != content:
        target.write_text(content, encoding="utf-8", newline="\n")


def styled_math_letter(match):
    variant, entity = match.groups()
    character = unescape(entity)
    alphabet = "BOLD ITALIC" if variant == "bold-italic" else variant.upper()
    letter = name(character).removeprefix("LATIN ").removeprefix("GREEK ").replace(" LETTER ", " ")
    special = {("script", "L"): "ℒ", ("double-struck", "P"): "ℙ", ("double-struck", "R"): "ℝ"}
    styled = special.get((variant, character))
    if styled is None:
        styled = lookup(f"MATHEMATICAL {alphabet} {letter}")
    return f'<mi>{styled}</mi>'


@lru_cache
def math(source, display="inline"):
    # Native Chromium MathML ignores linebreak="newline" inside an mrow.
    # A one-column MathML table preserves the authored equation rows.
    source = source.replace(r"\begin{gathered}", r"\begin{matrix}")
    source = source.replace(r"\end{gathered}", r"\end{matrix}")
    source = source.replace(r"\begin{aligned}", r"\begin{array}{rl}")
    source = source.replace(r"\end{aligned}", r"\end{array}")
    for op in ("min", "max"):
        marker = rf"\operatorname*{{arg{op}}}_{{"
        while marker in source:
            start = source.index(marker)
            i = start + len(marker)
            end, depth = i, 1
            while depth:
                character = source[end]
                if character in "{}" and source[end-1] != "\\":
                    depth += 1 if character == "{" else -1
                end += 1
            source = source[:start] + rf"\underset{{{source[i:end-1]}}}{{\mathrm{{arg\,{op}}}}}\;" + source[end:]
    source = source.replace(r"\ln p", r"\ln\,p")
    rendered = convert(source, display=display)
    # Encode styled alphabet letters as glyphs so native MathML renders them
    # consistently, including browsers that support only the normal variant.
    rendered = re.sub(r'<mi mathvariant="(bold-italic|double-struck|script)">([^<]+)</mi>',
                      styled_math_letter, rendered)
    rendered = rendered.replace('<mi>&#x0007E;</mi>', '<mo>∼</mo>')
    for accent in ("gaussian-density", "bayes-active", "whitening-active"):
        rendered = rendered.replace(f'mathcolor="{accent}"', f'class="{accent}"')
    if "<mtext>\\" in rendered or "<mi>\\" in rendered:
        raise ValueError(f"Unrendered math command in {source}")
    return rendered


def prose(value):
    pieces = value.split("$")
    for index, piece in enumerate(pieces):
        if index % 2:
            pieces[index] = math(piece)
        else:
            text = escape(piece)
            text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
            pieces[index] = text.replace("&lt;br&gt;", "<br>").replace("&lt;em&gt;", "<em>").replace("&lt;/em&gt;", "</em>")
    return "".join(pieces)


def equation(value, label="", context=""):
    if not value:
        return ""
    classes = "lesson-formula"
    if context:
        classes += " with-bayes-context"
    footer = ""
    if label:
        classes += " with-label"
        footer = f'<div class="formula-label">{prose(label)}</div>'
    return f'<div class="{classes}">{context}{math(value, "block")}{footer}</div>'


def bayes_context(highlight):
    terms = {
        "posterior": r"p_{Y\mid X}(k\mid x)",
        "likelihood": r"p_{X\mid Y}(x\mid k)",
        "prior": r"p_Y(k)",
        "evidence": r"p_X(x)",
    }
    terms[highlight] = rf"\textcolor{{bayes-active}}{{{terms[highlight]}}}"
    rule = rf"{terms['posterior']}=\frac{{{terms['likelihood']}\,{terms['prior']}}}{{{terms['evidence']}}}"
    return (
        f'<div class="bayes-context" role="group" aria-label="Bayes’ rule, highlighting the {highlight}">'
        f'<span>Bayes’ rule</span>{math(rule, "block")}</div>'
    )


def lesson_equation(key, value):
    previous = {
        "pca-lagrange": CONTENT_MODULE.PCA_CONSTRAINED_OBJECTIVE,
        "eigen-variance": EXAMPLES_MODULE.WALKTHROUGHS["pca-eigen-derivation"][-1][1],
    }.get(key)
    if previous:
        return (
            '<div class="lesson-formula with-previous-step">'
            f'<div class="walkthrough-previous"><span>Previous step</span>{math(previous, "block")}</div>'
            f'{math(value, "block")}</div>'
        )
    if key == "bayes-mixture":
        words = r"\text{Posterior}=\frac{\text{Likelihood}\,\times\,\text{Prior}}{\text{Evidence}}"
        return (
            '<div class="lesson-formula bayes-translation">'
            f'<div><span>In symbols</span>{math(value, "block")}</div>'
            f'<div><span>In words</span>{math(words, "block")}</div></div>'
        )
    context = bayes_context(BAYES_HIGHLIGHTS[key]) if key in BAYES_HIGHLIGHTS else ""
    formula = equation(value, FORMULA_LABELS.get(key, ""), context)
    if key == "gaussian":
        return f'<div class="gaussian-equation-demo">{formula}{EXAMPLES_MODULE.gaussian_density_demo()}</div>'
    return formula


def notation_box(groups, modifier="", summary=""):
    columns = "".join(
        f'<div><h3>{escape(title)}</h3>' + "".join(f'<p>{prose(line)}</p>' for line in lines) + "</div>"
        for title, *lines in groups
    )
    footer = f'<p class="notation-summary">{prose(summary)}</p>' if summary else ""
    return (
        f'<div class="lesson-note posterior-notation{modifier}" role="group" aria-label="Notation">'
        f'{columns}{footer}</div>'
    )


def equation_note(key, detail, handout=False):
    if key == "bayes-mixture":
        return notation_box(BAYES_TERMS, modifier=" bayes-notation", summary=detail)
    if key == "posterior":
        return notation_box(POSTERIOR_NOTATION)
    visual = EXAMPLES_MODULE.note_visual(key)
    if visual:
        return f'<div class="lesson-note illustrated-note"><p>{prose(detail)}</p>{visual}</div>'
    classes = "" if handout else ' class="lesson-note"'
    return f'<p{classes}>{prose(detail)}</p>'


def staged_equation(value, mode, labels):
    return staged_markup(math(value, "block"), mode, labels, "lesson-formula")


def staged_markup(markup, mode, labels, classes):
    labels = escape(dumps(labels, ensure_ascii=False), quote=True)
    return (
        f'<div class="{classes} formula-build" data-formula-build="{mode}" data-formula-labels="{labels}">'
        '<div class="formula-toolbar" hidden>'
        '<div class="formula-status" role="status">'
        '<span data-formula-count></span><span data-formula-label></span></div>'
        '<div class="formula-actions">'
        '<button type="button" data-formula-prev>Back</button>'
        '<button type="button" data-formula-next>Reveal next step</button></div></div>'
        f'{markup}</div>'
    )


def render_lead(lead):
    if not lead:
        return ""
    if lead.startswith("1. "):
        steps = re.split(r"(?:^| )\d+\. ", lead)[1:]
        return '<ol class="lesson-steps">' + ''.join(f'<li>{prose(step)}</li>' for step in steps) + '</ol>'
    return f'<p class="lesson-lead">{prose(lead)}</p>'


def parse(raw):
    chapter = ""
    slides = []
    for row in raw.strip().splitlines():
        if row.startswith("@"):
            chapter = row[1:]
            continue
        key, heading, lead, detail, *extras = row.split(" | ")
        assert chapter and len(extras) <= 1, row
        slides.append(dict(key=key, title=heading, lead=lead, detail=detail,
                           topic=chapter, extra=extras[0] if extras else ""))
    return slides


@lru_cache(maxsize=1)
def gmm_em_references():
    formulas = {slide["key"]: slide["extra"] for slide in parse(LECTURES[1][3])}
    return {
        "em-e": (
            "Gaussian mixture · Posterior formula",
            (("Probability for point i and cluster k", r"p_{ik}=" + CONTENT_MODULE.posterior_formula("x_i")),),
            "Use the current means, covariances, and priors.",
        ),
        "em-m": (
            "Gaussian mixture · Update formulas",
            (("Mean", formulas["mstep"]), ("Covariance", formulas["mstep-cov"]), ("Prior", formulas["mstep-weight"])),
            r"Use $p_{ik}$ from the E-step as weights. In the covariance formula, $\mu_k$ is the new mean.",
        ),
        "em-repeat": (
            "Gaussian mixture · Parameters for the next round",
            (("Replace the current parameters with the new estimates", formulas["training-parameters"]),),
            "Use these values in the next E-step.",
        ),
    }


def gmm_em_disclosure(key):
    reference = gmm_em_references().get(key)
    if reference is None:
        return ""
    title, formulas, caption = reference
    blocks = "".join(f'<div><h3>{escape(label)}</h3>{math(formula, "block")}</div>' for label, formula in formulas)
    return (f'<details class="gmm-step-formulas"><summary>{escape(title)}</summary>'
            f'<div class="gmm-step-body"><div class="gmm-step-equations">{blocks}</div>'
            f'<p>{prose(caption)}</p></div></details>')


def walkthrough_markup(key, handout, first_previous):
    steps = EXAMPLES_MODULE.WALKTHROUGHS[key]
    if handout:
        return '<ol class="handout-walkthrough">' + "".join(
            f'<li><strong>{escape(label)}</strong>{equation(formula)}<p>{prose(detail)}</p></li>'
            for label, formula, detail in steps
        ) + "</ol>"

    choices = []
    panels = []
    for index, (label, formula, detail) in enumerate(steps):
        title = f"{index + 1}. {label}"
        choices.append(f'<option value="{index}">{escape(title)}</option>')
        previous_formula = steps[index - 1][1] if index else first_previous
        previous = (f'<div class="walkthrough-previous"><span>Previous step</span>{equation(previous_formula)}</div>'
                    if previous_formula else '')
        panels.append(
            f'<div class="walkthrough-stage" data-view{" hidden" if index else ""}>'
            f'<div class="walkthrough-equation"><h3>{escape(label)}</h3>{previous}{equation(formula)}</div>'
            f'<p class="walkthrough-explanation">{prose(detail)}</p></div>'
        )
    choices_markup = "".join(choices)
    return (
        f'<div class="lesson-example training-walkthrough" data-example="{key}">'
        f'<div class="example-toolbar"><label>Derivation step <select data-choice>{choices_markup}</select></label>'
        '<button type="button" data-prev disabled>Back</button><button type="button" data-next>Next step</button></div>'
        f'<div class="walkthrough-stages" aria-live="polite">{"".join(panels)}</div></div>'
    )


def example_markup(key, handout=False, *, first_previous=''):
    if key == "voronoi":
        return EXAMPLES_MODULE.voronoi_markup()
    if key in EXAMPLES_MODULE.GMM_PRESETS:
        return EXAMPLES_MODULE.mixture_demo(key)
    if key in EXAMPLES_MODULE.WALKTHROUGHS:
        return walkthrough_markup(key, handout, first_previous)

    if key == "assignment":
        label, views = EXAMPLES_MODULE.assignment_example(equation)
    elif key == "weighted":
        label, views = EXAMPLES_MODULE.weighted_update_example()
    elif key == "first-merge":
        label, views = EXAMPLES_MODULE.first_merge_example(equation)
    elif key == "gram-schmidt":
        label, views = EXAMPLES_MODULE.gram_schmidt_example()
    elif key == "projection":
        label, views = EXAMPLES_MODULE.unit_projection_example()
    elif key == "whitening-stages":
        label, views = EXAMPLES_MODULE.pca_whitening_stages(equation)
    else:
        label, views = EXAMPLES[key]
    slider = key in SWEEP_SLIDERS
    initial_view = {"projection": "45°"}.get(key)
    initial = next((i for i, view in enumerate(views) if view[0] == initial_view), 0)
    if slider:
        control = (f'<input type="range" min="0" max="{len(views)-1}" step="1" value="{initial}" data-choice>'
                   f'<output data-choice-output>{escape(views[initial][0])}</output>')
    else:
        choices = "".join(f'<option value="{i}"{" selected" if i == initial and initial else ""}>{escape(item[0])}</option>'
                          for i, item in enumerate(views))
        control = f'<select data-choice>{choices}</select>'
    panels = []
    for index, (_, heading, detail, visual, *calculation) in enumerate(views):
        panels.append(
            f'<div class="example-panel{" with-visual" if visual else ""}"'
            f' data-view data-value="{escape(views[index][0], quote=True)}"{" hidden" if index != initial else ""}>'
            f'<div class="example-copy"><h3>{escape(heading)}</h3><p>{escape(detail)}</p>'
            f'{"".join(calculation)}</div>{visual}</div>'
        )
    print_steps = ""
    if handout and key in {"em-rounds", "gram-schmidt"}:
        print_steps = '<ol class="print-proof">' + "".join(
            f'<li><strong>{escape(name)}</strong>{visual}<p>{escape(detail)}</p>{"".join(calculation)}</li>'
            for name, _, detail, visual, *calculation in views
        ) + "</ol>"
    reference = EXAMPLES_MODULE.weighted_update_reference(equation) if key == "weighted" else ""
    initial_attr = f' data-initial="{initial}"' if initial else ""
    presets = ""
    if key == "projection":
        labels = {"0°": "Aligned", "90°": "Perpendicular", "180°": "Opposite"}
        presets = '<div class="projection-presets">' + "".join(
            f'<button type="button" data-choice-index="{i}" aria-pressed="false">{labels[view[0]]}</button>'
            for i, view in enumerate(views) if view[0] in labels
        ) + '</div>'
    aspect = ' data-preprocess-aspect="fit"' if key in PREPROCESSING_EXAMPLES else ""
    aspect_button = EXAMPLES_MODULE.preprocessing_aspect_control() if aspect else ""
    return (f'<div class="lesson-example" data-example="{key}"{initial_attr}{aspect} data-no-slide-wheel>'
            f'<div class="example-toolbar"><label>{escape(label)} {control}</label>'
            f'<button type="button" data-prev disabled>Back</button><button type="button" data-next>Next</button>{presets}{aspect_button}</div>'
            f'{reference}<div aria-live="polite">{"".join(panels)}</div></div>{print_steps}')


def lab_markup(key):
    kind, _, source = key.partition(":")
    return f'<div class="rg-widget" data-kind="{kind}" data-source="{source}"></div>'


def header(label, styles):
    links = "".join(f'<link rel="stylesheet" href="{link}">' for link in styles)
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(label)}</title>{links}</head>')


def scripts(*paths):
    return "".join(f'<script src="{path}"></script>' for path in paths)


def section(key, topic, heading, body, classes="", note=""):
    return (f'<section id="{key}" data-slide="{key}" class="{classes}">'
            f'<div class="slide-body"><header class="lesson-heading">'
            f'<span class="kicker">{escape(topic)}</span><h2>{prose(heading)}</h2></header>{body}</div>'
            f'{f"""<aside class="notes">{prose(note)}</aside>""" if note else ""}</section>')


def course_links(part, handout=False):
    filename, companion = ("handout.html", "index.html") if handout else ("index.html", "handout.html")
    previous = (f'../{folder(part-1)}/{filename}', LECTURES[part-2][0]) if part > 1 else (
        f"../15_Classification_Part_5/{filename}", "Classification · Part 5")
    next_link = (f'../{folder(part+1)}/{filename}', LECTURES[part][0]) if part < 5 else (
        "../index.html", "Course home")
    links = [
        ("Previous lecture", *previous),
        ("Read the handout" if not handout else "Open the slides", companion, "This lecture"),
        ("Next lecture" if part < 5 else "All lectures", *next_link),
    ]
    return '<nav class="lesson-links" aria-label="Continue the course">' + "".join(
        f'<a href="{url}"><span>{label}</span><strong>{escape(name)}</strong></a>'
        for label, url, name in links
    ) + '</nav>'


def migration(part, handout=False):
    """Keep external links to topics that moved between packs working."""
    if part not in {1, 2, 4, 5}:
        return ""
    old = [
        "unlabeled data-lab meaning centroids objective assign update source-animation kmeans-lab initialization limits "
        "choose-k elbow-source elbow silhouette silhouette-reading selection-lab silhouette-lab soft gaussian mixture "
        "posterior likelihood em mstep gmm-lab em-limits em-kmeans",
        "em em-data em-likelihood em-e em-m em-repeat em-rounds em-kmeans "
        "hierarchical dendrogram-source cut linkage hierarchy-lab hierarchy-limits pca-intro aligned-lab rotated-lab "
        "center variance eigen pca-lab reconstruct applications scale-source scaling preprocessing-lab whitening workflow "
        "practice answers summary references",
    ]
    positions = {slide['key']: (i, slide['key']) for i, lecture in enumerate(LECTURES, 1)
                 for slide in parse(lecture[3])}
    positions.update(limits=(1, "initialization"), answers=(5, "course-close"), references=(5, "part-references"),
                     elbow=(1, "elbow-source"), alternation=(1, "objective"), workflow=(5, "preprocessing-lab"),
                     practice=(5, "course-close"), summary=(5, "course-close"),
                     **{"pca-lab": (4, "pca-component-order"), "lu-mesh": (5, "whitening-mesh"),
                        "whitening-dependence": (5, "whitening"), "whitening-small": (5, "whitening"),
                        "compare-pipeline": (5, "preprocessing-lab"), "fit-transform": (5, "course-close")})
    mapping = {}
    prefix = "chapter-" if handout else "/"
    page = "handout.html" if handout else "index.html"
    if part == 4:
        moved_keys = ['pca-lab', *(slide['key'] for slide in parse(LECTURES[4][3])
                                 if slide['topic'] == '7.6.1 · Applications')]
    elif part == 5:
        moved_keys = ["lu-mesh", "whitening-dependence", "whitening-small", "compare-pipeline",
                      "fit-transform", "practice", "summary"]
    else:
        moved_keys = old[part-1].split()
    for key in moved_keys:
        dest, anchor = positions[key]
        if dest != part or anchor != key:
            mapping[prefix + key] = f"../{folder(dest)}/{page}#{prefix}{anchor}"
    if not handout and part != 5:
        question_groups = ((5, PCA_APPLICATION_QUESTIONS),) if part == 4 else enumerate(QUESTION_PARTS, 1)
        for i, ids in question_groups:
            if i == part:
                continue
            for question in ids:
                mapping[f"/wooclap-{question.lower()}"] = f"../{folder(i)}/index.html#/wooclap-{question}"
    redirect = ('const path=paths[location.hash.slice(1).toLowerCase()]'
                ';if(path){const target=new URL(path,location.href);target.search=location.search;location.replace(target)}')
    if part in {2, 4, 5}:
        redirect = 'const follow=()=>{' + redirect + '};addEventListener("hashchange",follow);follow()'
    return ('<script>(()=>{const paths=' + dumps(mapping, ensure_ascii=False) + ';' + redirect + '})();</script>')


def render_deck(part, title_text, intro, topics, slides):
    styles = [f"{SHARED}/lib/reveal/{name}.min.css" for name in ["reset", "reveal"]]
    styles += [f"{SHARED}/css/{name}.css" + ("?v=2" if part == 2 and name == "clustering" else "") for name in
               ["theme-base", "search", "regression", "classification", "classification2", "clustering"]]
    styles += [f"../wooclap/slides-wooclap.css?v={2 if part == 4 else 1}", "../course-parts.css?v=9",
               f"{SHARED}/css/lectures.css" + {1: "?v=9", 2: "?v=23", 3: "?v=9", 4: "?v=18", 5: "?v=15"}.get(part, "")]
    lecture = part + 15
    label = f"AIML · Lecture {lecture} · {title(part)}"
    topics_html = "".join(f'<div><strong>{escape(t)}</strong></div>' for t in topics)
    topic_class = "part-topics part-topics-four" if len(topics) == 4 else "part-topics"
    cover = ('<section class="part-cover" id="part-cover" data-slide="part-cover">'
             f'<span class="kicker">Artificial Intelligence and Machine Learning · Lecture {lecture} of 20</span>'
             '<div class="part-shell">'
             f'<p class="part-label">{title(part)}</p>'
             f'<h1>{escape(title_text)}</h1><p class="part-intro">{escape(intro)}</p>'
             f'<div class="{topic_class}">{topics_html}</div></div></section>')
    excluded = DECK_QUESTION_EXCLUSIONS.get(part, ())
    exclusion = f' data-wooclap-exclude="{" ".join(excluded)}"' if excluded else ""
    out = [header(f"{title(part)} · Lecture {lecture} · AIML", styles),
           f'<body data-lecture-label="{label}" data-clustering-deck>{COURSE_HOME_LINK}',
           migration(part), f'<div class="reveal"><div class="slides"{exclusion}>', cover]
    roadmap = '<ol class="lesson-list">' + ''.join(f'<li>{escape(t)}</li>' for t in TAKEAWAYS[part-1]) + '</ol>'
    if part not in {1, 2}:
        out.append(section("part-roadmap", title(part), "What we will learn", roadmap, "clustering-slide"))
    for slide in slides:
        key, heading, lead, detail, topic, extra = [slide[x] for x in ("key","title","lead","detail","topic","extra")]
        content = render_lead(lead)
        if extra.startswith("@"):
            content += lab_markup(extra[1:])
            classes = "lab-slide clustering-slide"
        elif extra.startswith("%"):
            previous = CONTENT_MODULE.PCA_LAGRANGIAN if key == "eigen" else ""
            content += example_markup(extra[1:], first_previous=previous)
            if (key in {"elbow-rule", "distortion-example", "em-rounds", "voronoi", "projection-example", "gram-schmidt", "neighbor-scale", "whitening-walkthrough", "whitening-calc"}
                    or extra[1:] in PREPROCESSING_EXAMPLES or extra[1:] in {"whitened-tilt", *EXAMPLES_MODULE.WALKTHROUGHS}):
                content += f'<p class="lesson-note">{prose(detail)}</p>'
            classes = "clustering-slide example-slide"
        elif extra.startswith("!"):
            visual = extra[1:]
            markup = EXAMPLES_MODULE.lesson_visual(visual, equation)
            if visual in INTERACTIVE_VISUALS:
                markup = staged_markup(markup, "parts", INTERACTIVE_VISUALS[visual], "silhouette-build")
            content += markup
            if detail:
                content += f'<p class="lesson-note">{prose(detail)}</p>'
            classes = "clustering-slide concept-slide"
        elif extra:
            build = FORMULA_BUILDS.get(key) if part == 1 else None
            if key in EXAMPLES_MODULE.LINKAGE_METHODS:
                content += EXAMPLES_MODULE.linkage_worked(key, extra, equation)
            else:
                content += staged_equation(extra, *build) if build else lesson_equation(key, extra)
            content += equation_note(key, detail)
            classes = "clustering-slide theory-slide"
        else:
            content += equation_note(key, detail)
            classes = "clustering-slide story-slide"
        out.append(section(key, topic, heading, content + gmm_em_disclosure(key), classes, detail))
        if key == "pca-preview":
            out.append(section("part-roadmap", title(part), "What we will learn", roadmap, "clustering-slide"))
    if part == 5:
        out.append(section("part-references", "Further reading", "Textbook chapters on clustering and PCA",
                           '<ul class="lesson-list">' + ''.join(f'<li>{item}</li>' for item in READING) + '</ul>',
                           "clustering-slide"))
    if part != 4:
        out.append(section("part-takeaways", title(part), "What to remember", roadmap, "clustering-slide"))
    if part == 5:
        out.append(section("course-close", "", COURSE_CLOSE_TITLE,
                           render_lead(COURSE_CLOSE_MESSAGE), "clustering-slide course-close"))
    out.append(section("course-navigation", title(part), "Continue the course", course_links(part), "clustering-slide"))
    out.append('</div></div><div class="lesson-tag"></div>')
    out.append('<nav class="deck-nav" aria-label="Slide navigation">'
               '<button data-nav="prev" aria-label="Previous slide">←</button>'
               '<button data-nav="overview" aria-label="Slide overview">Overview</button>'
               '<button data-nav="next" aria-label="Next slide">→</button></nav>')
    examples_script = f"{SHARED}/js/lecture-examples.js" + {1: "?v=3", 2: "?v=4", 4: "?v=9", 5: "?v=4"}.get(part, "")
    widget_versions = {1: {"engine": "?v=2", "widgets": "?v=2"}, 2: {"widgets": "?v=5"}, 3: {"widgets": "?v=3"}, 4: {"widgets": "?v=9"}, 5: {"widgets": "?v=2"}}.get(part, {})
    question_data_version = {3: 6, 4: 22, 5: 10}.get(part, 5)
    out.append(scripts(f"{SHARED}/lib/reveal/reveal.min.js", examples_script,
                       f"{SHARED}/lib/plotly.min.js",
                       *(f"{SHARED}/js/{name}.js" + widget_versions.get(name, "")
                         for name in ("course-data","models","engine","visuals","widgets")),
                       f"../wooclap/slides-data.js?v={question_data_version}", f"../wooclap/slides-wooclap.js?v={3 if part == 4 else 1}",
                       "../course-parts.js?v=8", f"{SHARED}/js/deck.js"))
    if part == 5:
        out.append(scripts(f"{SHARED}/js/preprocessing.js?v=5"))
    out.append("</body></html>\n")
    return "\n".join(out)


def render_handout(part, title_text, intro, slides):
    styles = [f"{SHARED}/css/lectures.css" + {1: "?v=9", 2: "?v=23", 3: "?v=9", 4: "?v=18", 5: "?v=15"}.get(part, "")]
    contents = []
    chapters = []
    previous = None
    for slide in slides:
        key, heading, lead, detail, topic, extra = [slide[x] for x in ("key","title","lead","detail","topic","extra")]
        if topic != previous:
            contents.append([topic, []])
            previous = topic
        contents[-1][1].append((key, heading))
        if extra.startswith("@"):
            printable = {
                "data-lab":"04-data-lab", "source-animation":"10-source-animation", "kmeans-lab":"11-kmeans-lab",
                "elbow-source":"15-elbow-source", "selection-lab":"19-selection-lab",
                "dendrogram-source":"32-dendrogram-source",
                "hierarchy-lab":"35-hierarchy-lab", "aligned-lab":"38-aligned-lab",
                "rotated-lab":"39-rotated-lab",
                "preprocessing-lab":"48-preprocessing-lab",
            }
            image = (f'<img class="print-plot" src="{SHARED}/_review/{printable[key]}.png" '
                     f'alt="Static preview of the plot on this slide">' if key in printable else "")
            if key == "gmm-lab":
                image = (f'<img class="print-plot" src="{SHARED}/images/gmm-density-contours.png" '
                         'alt="Three fitted Gaussian components, each with three nested density contours">')
            elif key == "scale-source":
                image = f'<div class="print-plot">{EXAMPLES_MODULE.preprocessing_original()}</div>'
            body = ('<div class="handout-lab"><button type="button" data-show-lab '
                    f'data-src="index.html?example={key}">Load interactive plot</button> '
                    f'<a href="index.html#/{key}">Open on its slide</a>{image}</div>')
        elif extra.startswith("%"):
            body = example_markup(extra[1:], handout=True)
        elif extra.startswith("!"):
            body = EXAMPLES_MODULE.lesson_visual(extra[1:], equation)
        elif key in EXAMPLES_MODULE.LINKAGE_METHODS:
            body = EXAMPLES_MODULE.linkage_worked(key, extra, equation)
        else:
            body = lesson_equation(key, extra)
        explanation = equation_note(key, detail, handout=True) if detail else ""
        chapters.append(f'<section class="chapter" id="chapter-{key}" data-source-slide="{key}">'
                        f'<span class="chapter-topic">{escape(topic)}</span><h2>{prose(heading)}</h2>'
                        f'{render_lead(lead)}{body}{explanation}{gmm_em_disclosure(key)}</section>')
    if part == 5:
        chapters.append('<section class="chapter" id="chapter-part-references"><h2>Further reading</h2><ul>'
                        + "".join(f'<li>{item}</li>' for item in READING) + '</ul></section>')
        contents.append(("Further reading", [("part-references", "Textbook chapters")]))
        contents.append(("Course close", [("course-close", COURSE_CLOSE_TITLE)]))
    nav = '<nav class="handout-contents" aria-label="Contents"><h2>In this handout</h2>'
    for topic, links in contents:
        nav += f'<p>{escape(topic)}</p><ul>' + ''.join(
            f'<li><a href="#chapter-{key}">{prose(text)}</a></li>' for key, text in links) + '</ul>'
    nav += '</nav>'
    return '\n'.join([
        header(f"{title(part)} · Full-text handout", styles),
        '<body class="clustering-handout"><a class="skip-link" href="#reading">Skip to the handout</a>',
        migration(part, handout=True),
        '<header class="handout-top"><a href="../index.html">Course home</a>',
        f'<span>{title(part)}</span><a href="index.html">Open slides</a></header>',
        '<div class="handout-page">', nav, '<main id="reading">',
        '<header class="handout-hero">',
        f'<p class="chapter-topic">Lecture {part+15} of 20</p><p>{title(part)}</p>',
        f'<h1>{escape(title_text)}</h1><p>{escape(intro)}</p></header>',
        *chapters,
        *(['<section class="chapter"><h2>What to remember</h2><ul>',
           *(f'<li>{escape(t)}</li>' for t in TAKEAWAYS[part-1]),
           '</ul></section>'] if part != 4 else []),
        (f'<section class="chapter course-close" id="chapter-course-close"><h2>{COURSE_CLOSE_TITLE}</h2>'
         f'{render_lead(COURSE_CLOSE_MESSAGE)}</section>') if part == 5 else "",
        course_links(part, handout=True),
        '</main></div>',
        scripts(f"{SHARED}/js/lecture-examples.js" + {2: "?v=4", 4: "?v=9", 5: "?v=4"}.get(part, "")),
        scripts(f"{SHARED}/js/preprocessing.js?v=5") if part == 5 else "", '</body></html>\n',
    ])


def moved_page(part, filename, page_label):
    destination = f"../{folder(part)}/{filename}"
    label = escape(f"{title(part)} · {page_label}")
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{label}</title>\n'
        f'<link rel="canonical" href="{destination}">\n'
        f'<script>location.replace({dumps(destination)} + location.search + location.hash);</script>\n'
        f'</head><body><p><a href="{destination}">Open {label}</a></p></body></html>\n'
    )


def records():
    result = []
    for part, (subtitle, intro, topics, raw) in enumerate(LECTURES, 1):
        slides = parse(raw)
        path = folder(part)
        write(Path(path) / "index.html", render_deck(part, subtitle, intro, topics, slides))
        write(Path(path) / "handout.html", render_handout(part, subtitle, intro, slides))
        write(Path(path) / "availability.js", "// Presence marker used by the course landing page.\n")
        if part in LEGACY_FEATURE_FOLDERS:
            old_path = Path(LEGACY_FEATURE_FOLDERS[part])
            write(old_path / "index.html", moved_page(part, "index.html", "Slides"))
            write(old_path / "handout.html", moved_page(part, "handout.html", "Handout"))
        category, number = category_and_part(part)
        result.append(dict(number=part+15, pack=path, source="07_Clustering", half=part,
                           category=category, part=number,
                           title=title(part), subtitle=subtitle, topics=topics, intro=intro,
                           takeaways=TAKEAWAYS[part-1], source_slides=[s['key'] for s in slides], recap=[],
                           questions=[q for q in QUESTION_PARTS[part-1] if q not in DECK_QUESTION_EXCLUSIONS.get(part, ())],
                           slides=len(slides)+2+(part!=2)+(part!=4)+2*(part==5),
                           chapters=len(slides)+(part!=4)+2*(part==5),
                           labs=sum(s["key"] in {"gaussian", "eigen-recap", "max-variance-visual", "projected-mean-visual", "preprocessing-bridge",
                                                "preprocessing-image", "preprocessing-audio", "preprocessing-cloud", "whitening-mesh"} or s["extra"].startswith(("@", "%"))
                                    or (part == 1 and s["key"] in FORMULA_BUILDS)
                                    or s["extra"].startswith(("!pca-feature-space-", "!pca-digits-"))
                                    or (s["extra"].startswith("!") and s["extra"][1:] in INTERACTIVE_VISUALS)
                                    for s in slides)))
    return result


def update_course(entries):
    pos = Path("course-structure.json")
    structure = loads((COURSE / pos).read_text(encoding="utf-8"))
    structure["lectures"] = [l for l in structure["lectures"] if l["number"] < 16] + entries
    lectures = structure["lectures"]
    structure["interactive_examples"] = sum(l["labs"] for l in lectures)
    write(pos, dumps(structure, ensure_ascii=False, indent=2) + "\n")

    pos = Path("course-structure.md")
    doc = (COURSE / pos).read_text(encoding="utf-8")
    doc = re.sub(r"\b\d+-lecture structure", "20-lecture structure", doc, count=1)
    rows = "".join(
        f'| {l["number"]:02d} | [{l["title"]}]({l["pack"]}/index.html) | {l["subtitle"]} | '
        f'{l["slides"]} | {len(l["questions"])} | {l["labs"]} |\n' for l in lectures)
    doc = re.sub(r"(?m)(?:^\| \d+ \|[^\n]*\n)+", lambda _: rows, doc, count=1)
    write(pos, doc)

    pos = Path("index.html")
    index = (COURSE / pos).read_text(encoding="utf-8")
    cards = {}
    for l in lectures:
        topics = " · ".join(map(escape, l["topics"]))
        n, path = l["number"], l["pack"]
        question_count = len(l["questions"])
        question_label = "question" if question_count == 1 else "questions"
        cards.setdefault(l["category"], []).append(
            f'<article class="lecture-card" id="lecture-{n}"><div class="lecture-meta"><span>Lecture {n:02d}</span>'
            f'<span>{l["slides"]} slides + {question_count} {question_label} · {l["labs"]} interactive examples</span></div>'
            f'<h4>{escape(l["title"])}</h4><p>{escape(l["subtitle"])}</p><div class="topics">{topics}</div>'
            f'<div class="lecture-actions"><a class="primary" href="{path}/index.html">Open slides ↗</a>'
            f'<a href="{path}/handout.html">Read handout →</a></div></article>')
    short_labels = {
        "History of artificial intelligence": "AI history",
        "Search algorithms": "Search",
        "Constraint satisfaction": "Constraints",
        "Introduction to machine learning": "Intro to ML",
    }
    category_links = []
    category_sections = []
    for category, category_cards in cards.items():
        anchor = category.lower().replace(" ", "-")
        label = short_labels.get(category, category)
        category_links.append(f'<li><a href="#{anchor}">{escape(label)}</a></li>')
        grid_class = "lecture-grid lecture-grid-wide" if len(category_cards) > 2 else "lecture-grid"
        category_sections.append(
            f'<section class="lecture-category" id="{anchor}" aria-labelledby="{anchor}-heading">\n'
            f'<h3 id="{anchor}-heading">{escape(category)}</h3>\n'
            f'<div class="{grid_class}">\n' + "\n".join(category_cards) + '\n</div>\n</section>\n'
        )
    navigation = '<nav class="subject-nav" aria-label="Course subjects"><ul>\n' + "\n".join(category_links) + '\n</ul></nav>\n'
    index, section_count = re.subn(
        r'(<!-- Begin generated lecture categories -->\n).*?(<!-- End generated lecture categories -->)',
        lambda match: match[1] + navigation + "".join(category_sections) + match[2], index, count=1, flags=re.DOTALL,
    )
    if section_count != 1:
        raise ValueError("Missing lecture categories in the course index")
    totals = {
        "lectures": len(lectures),
        "full-text handouts": len(lectures),
        "question slides": sum(len(l["questions"]) for l in lectures),
        "interactive examples": structure["interactive_examples"],
    }
    index = re.sub(r'<strong>\d+</strong> (lectures|full-text handouts|question slides|interactive examples)</span>',
                   lambda m: f'<strong>{totals[m[1]]}</strong> {m[1]}</span>', index, count=4)
    write(pos, index)

    pos = Path("wooclap/question-bank.json")
    raw = (COURSE / pos).read_text(encoding="utf-8")
    bank = loads(raw)
    bank["lectures"] = [l for l in bank["lectures"] if l["number"] < 16] + [
        {key:l[key] for key in ("number", "pack", "title", "subtitle")} for l in entries
    ]
    bank["organization"] = ("20 lectures. Classification has five parts, Clustering has three parts, and Feature analysis has two parts. "
                            "Original question IDs are stable identifiers and do not encode the current lecture numbers.")
    for l in entries:
        for q in bank["questions"]:
            if q["id"] in l["questions"]:
                q.update(lecture=l["number"], pack=l["pack"])
    write(pos, dumps(bank, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    entries = records()
    update_course(entries)
    for item in entries:
        print(f'{item["pack"]}: {item["slides"]} slides + {len(item["questions"])} questions, {item["labs"]} examples')
