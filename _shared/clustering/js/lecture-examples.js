(() => {
  const activeExample = new URLSearchParams(location.search).get('example');
  if (activeExample && document.body.hasAttribute('data-clustering-deck')) {
    const slides = document.querySelectorAll('.reveal .slides > section');
    const focus = Array.from(slides).find(slide => slide.id === activeExample && slide.querySelector('.rg-widget'));
    if (focus) {
      document.body.classList.add('single-clustering-example');
      focus.parentElement.dataset.wooclapMounted = 'true';
      for (const slide of slides) if (slide !== focus) slide.remove();
    }
  }

  function splitFormula(elements, separator, {skip = 0, limit = Infinity} = {}) {
    const steps = [[]];
    for (const element of elements) {
      if (element.textContent === separator && steps.length < limit) {
        if (skip > 0) skip--;
        else steps.push([]);
      }
      steps.at(-1).push(element);
    }
    return steps;
  }

  function formulaSteps(formula, count) {
    if (formula.dataset.formulaBuild === 'parts') {
      return Array.from({length: count}, (_, index) =>
        Array.from(formula.querySelectorAll('[data-formula-part="' + index + '"]')));
    }
    const expression = formula.querySelector('math > mrow');
    const elements = Array.from(expression.children);
    if (formula.dataset.formulaBuild === 'rows') {
      return Array.from(elements[0].children, row => [row]);
    }
    if (formula.dataset.formulaBuild === 'implications') {
      const [gradient, solve] = elements[0].children;
      return [[gradient], ...splitFormula(solve.firstElementChild.children, '⟹')];
    }
    if (formula.dataset.formulaBuild === 'clauses') return splitFormula(elements, ',', {limit: count});
    return splitFormula(elements, '=', {skip: 1});
  }

  for (const formula of document.querySelectorAll('[data-formula-build]')) {
    const labels = JSON.parse(formula.dataset.formulaLabels);
    const steps = formulaSteps(formula, labels.length);
    if (steps.length !== labels.length) continue;

    const toolbar = formula.querySelector('.formula-toolbar');
    const previous = toolbar.querySelector('[data-formula-prev]');
    const next = toolbar.querySelector('[data-formula-next]');
    const count = toolbar.querySelector('[data-formula-count]');
    const label = toolbar.querySelector('[data-formula-label]');
    let current = 0;

    function showStep(step) {
      current = step;
      steps.forEach((elements, index) => {
        for (const element of elements) {
          element.toggleAttribute('data-formula-hidden', index > step);
          element.toggleAttribute('data-formula-current', index === step);
          if (index > step) element.setAttribute('aria-hidden', 'true');
          else element.removeAttribute('aria-hidden');
        }
      });
      count.textContent = (step + 1) + ' of ' + steps.length;
      label.textContent = labels[step];
      previous.disabled = step === 0;
      next.disabled = step === steps.length - 1;
    }

    previous.addEventListener('click', () => showStep(current - 1));
    next.addEventListener('click', () => showStep(current + 1));
    showStep(0);
    toolbar.hidden = false;
  }

  for (const example of document.querySelectorAll('.lesson-example:not([data-gmm-demo])')) {
    const control = example.querySelector('[data-choice]');
    const output = example.querySelector('[data-choice-output]');
    const previous = example.querySelector('[data-prev]');
    const next = example.querySelector('[data-next]');
    const views = Array.from(example.querySelectorAll('[data-view]'));

    function show(index) {
      control.value = index;
      views.forEach((panel, i) => { panel.hidden = i !== index; });
      if (output) {
        output.textContent = views[index].dataset.value;
        control.setAttribute('aria-valuetext', views[index].dataset.value);
      }
      previous.disabled = index === 0;
      next.disabled = index === views.length - 1;
    }

    control.addEventListener('input', () => show(Number(control.value)));
    previous.addEventListener('click', () => show(Number(control.value) - 1));
    next.addEventListener('click', () => show(Number(control.value) + 1));
    show(0);
  }

  const xPixel = x => 66 + 50 * (x + 6);
  const yPixel = density => 220 - 420 * density;
  const normalizer = Math.sqrt(2 * Math.PI);
  const weightedDensity = (x, mean, prior) => prior * Math.exp(-0.5 * (x - mean) ** 2) / normalizer;
  const formatDensity = value => value > 0 && value < 0.0001 ? value.toExponential(2) : value.toFixed(4);
  const formatPoint = value => String(value).replace('-', '−');

  for (const demo of document.querySelectorAll('[data-gmm-demo]')) {
    const preset = demo.querySelector('[data-gmm-preset]');
    const inputs = Array.from(demo.querySelectorAll('[data-gmm-input]'));
    const outputs = Array.from(demo.querySelectorAll('.gmm-controls output'));
    const otherPrior = demo.querySelector('[data-gmm-prior]');
    const plot = demo.querySelector('svg');
    const curves = [0, 1, 2].map(k => plot.querySelector('.curve-' + k));
    const guide = plot.querySelector('.guide');
    const markers = Array.from(plot.querySelectorAll('circle'));
    const results = Array.from(demo.querySelectorAll('[data-gmm-result]'));

    function draw() {
      const values = inputs.map(input => input.valueAsNumber);
      const [mean1, mean2, priorPercent, observation] = values;
      const prior = priorPercent / 100;
      const densities = x => {
        const first = weightedDensity(x, mean1, prior);
        const second = weightedDensity(x, mean2, 1 - prior);
        return [first, second, first + second];
      };
      const activePreset = values.join(',');
      preset.value = Array.from(preset.options).some(option => option.value === activePreset) ? activePreset : '';
      values.forEach((value, index) => {
        const formatted = index === 2 ? value + '%' : formatPoint(value);
        outputs[index].value = formatted;
        inputs[index].setAttribute('aria-valuetext', formatted);
      });
      otherPrior.textContent = 'Cluster 2 prior π₂ = ' + (100 - priorPercent) + '%.';

      const paths = [[], [], []];
      for (let i = 0; i <= 120; i++) {
        const x = -6 + i / 10;
        densities(x).forEach((density, k) => paths[k].push(xPixel(x) + ',' + yPixel(density).toFixed(2)));
      }
      curves.forEach((curve, k) => curve.setAttribute('points', paths[k].join(' ')));

      if (guide) {
        const x = xPixel(observation);
        const [first, second, evidence] = densities(observation);
        guide.setAttribute('x1', x);
        guide.setAttribute('x2', x);
        [first, second, evidence].forEach((density, k) => {
          markers[k].setAttribute('cx', x);
          markers[k].setAttribute('cy', yPixel(density));
        });
        const firstText = formatDensity(first);
        const secondText = formatDensity(second);
        const evidenceText = formatDensity(evidence);
        results[0].textContent = firstText + ' + ' + secondText + ' ≈ ' + evidenceText;
        results[1].textContent = firstText + ' / ' + evidenceText + ' ≈ ' + (100 * first / evidence).toFixed(1) + '%';
        results[2].textContent = secondText + ' / ' + evidenceText + ' ≈ ' + (100 * second / evidence).toFixed(1) + '%';
        plot.setAttribute('aria-label', 'Weighted Gaussian curves and evidence at x = ' + formatPoint(observation));
      }
    }

    for (const input of inputs) input.addEventListener('input', draw);
    preset.addEventListener('change', () => {
      if (!preset.value) return;
      preset.value.split(',').forEach((value, index) => { inputs[index].value = value; });
      draw();
    });
    draw();
  }

  for (const button of document.querySelectorAll('[data-show-lab]')) {
    button.addEventListener('click', () => {
      const panel = button.parentElement;
      const frame = document.createElement('iframe');
      frame.title = panel.closest('section').querySelector('h2').textContent;
      frame.src = button.dataset.src;
      panel.append(frame);
      panel.classList.add('has-live-example');
      button.remove();
    }, { once: true });
  }
})();
