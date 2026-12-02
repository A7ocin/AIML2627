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

  for (const example of document.querySelectorAll('.lesson-example:not([data-gmm-demo], [data-voronoi], [data-gaussian-density-demo])')) {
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

  for (const demo of document.querySelectorAll('[data-voronoi]')) {
    const plot = demo.querySelector('svg');
    const markers = [...plot.querySelectorAll('[data-voronoi-marker]')];
    const probe = markers.pop();
    const cells = [...plot.querySelectorAll('[data-voronoi-cell]')];
    const guides = [...plot.querySelectorAll('[data-voronoi-guide]')];
    const rows = [...demo.querySelectorAll('[data-voronoi-distance]')];
    const pointOutput = demo.querySelector('[data-voronoi-point]');
    const assignment = demo.querySelector('[data-voronoi-result]');
    const initialCentroids = [[2.5, 2], [7.5, 2], [5, 5]];
    const corners = [[0, 0], [10, 0], [10, 6], [0, 6]];
    const arrowSteps = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowDown: [0, -1], ArrowUp: [0, 1]};
    const position = ([x, y]) => [62 + 50 * x, 332 - 50 * y];
    const squaredDistance = ([x1, y1], [x2, y2]) => (x1 - x2) ** 2 + (y1 - y2) ** 2;
    const coordinates = point => '(' + point.map(value => Number(value.toFixed(3))).join(', ') + ')';
    let point;
    let centroids;
    let drag = null;

    // Each perpendicular bisector keeps the half-plane nearer to this center.
    function cellFor(center, others) {
      let polygon = corners;
      for (const other of others) {
        const side = vertex => squaredDistance(vertex, center) - squaredDistance(vertex, other);
        const clipped = [];
        for (let i = 0; i < polygon.length; i++) {
          const start = polygon[i], end = polygon[(i + 1) % polygon.length];
          const a = side(start), b = side(end);
          if (a <= 0) clipped.push(start);
          if ((a < 0 && b > 0) || (a > 0 && b < 0)) {
            const t = a / (a - b);
            clipped.push(start.map((value, axis) => value + t * (end[axis] - value)));
          }
        }
        polygon = clipped;
      }
      return polygon;
    }

    function draw(updateCells) {
      const distances = centroids.map(center => squaredDistance(point, center));
      const shortest = Math.min(...distances);
      const nearest = distances.map(distance => Math.abs(distance - shortest) < 1e-8);
      const winner = nearest.indexOf(true) + 1;
      const tied = nearest.filter(Boolean).length > 1;
      rows.forEach((row, i) => {
        row.querySelector('dd').textContent = Math.sqrt(distances[i]).toFixed(2);
        row.toggleAttribute('data-nearest', nearest[i]);
      });
      pointOutput.textContent = 'Point x = ' + coordinates(point);
      assignment.textContent = (tied ? 'Tie, assigned to cluster ' : 'Assigned to cluster ') + winner;
      assignment.dataset.cluster = winner;

      const [x, y] = position(point);
      probe.setAttribute('transform', `translate(${x} ${y})`);
      probe.setAttribute('aria-label', 'Probe at ' + coordinates(point) + '. Use arrow keys to move.');
      centroids.forEach((center, i) => {
        const [cx, cy] = position(center);
        // Centroid handles appear before the probe so the probe can be dragged on top.
        markers[i].setAttribute('transform', `translate(${cx} ${cy})`);
        markers[i].setAttribute('aria-label', 'Centroid ' + (i + 1) + ' at ' + coordinates(center) + '. Use arrow keys to move.');
        for (const [attribute, value] of Object.entries({x1: x, y1: y, x2: cx, y2: cy})) {
          guides[i].setAttribute(attribute, value);
        }
        guides[i].toggleAttribute('data-nearest', nearest[i]);
        if (updateCells) {
          const vertices = cellFor(center, centroids.filter((_, j) => j !== i));
          cells[i].setAttribute('points', vertices.map(vertex => position(vertex).join(',')).join(' '));
        }
      });
    }

    function reset() {
      centroids = initialCentroids.map(center => [...center]);
      point = [4, 1.25];
      draw(true);
    }

    function showTie() {
      // The midpoint of the closest pair is on their shared boundary.
      const pairs = [[centroids[0], centroids[1]], [centroids[0], centroids[2]], [centroids[1], centroids[2]]];
      const [a, b] = pairs.reduce((closest, pair) =>
        squaredDistance(...pair) < squaredDistance(...closest) ? pair : closest);
      point = a.map((coordinate, axis) => (coordinate + b[axis]) / 2);
      draw(false);
    }

    function move(index, x, y) {
      const withinPlot = (value, max) => Math.round(Math.max(.3, Math.min(max - .3, value)) * 20) / 20;
      const next = [withinPlot(x, 10), withinPlot(y, 6)];
      if (index === 0) {
        point = next;
      } else {
        const overlaps = centroids.some((center, i) => i !== index - 1 && squaredDistance(center, next) < .16);
        if (overlaps) return;
        centroids[index - 1] = next;
      }
      draw(index !== 0);
    }

    function pointerLocation(event) {
      const screen = new DOMPoint(event.clientX, event.clientY);
      const pixel = screen.matrixTransform(plot.getScreenCTM().inverse());
      return [(pixel.x - 62) / 50, (332 - pixel.y) / 50];
    }

    plot.addEventListener('pointerdown', event => {
      if (event.button !== 0 || drag) return;
      const marker = event.target.closest('[data-voronoi-marker]');
      const [x, y] = pointerLocation(event);
      if (!marker && (x < 0 || x > 10 || y < 0 || y > 6)) return;
      event.preventDefault();
      drag = {pointer: event.pointerId, index: Number(marker?.dataset.voronoiMarker ?? 0)};
      plot.setPointerCapture(event.pointerId);
      if (!marker) move(0, x, y);
    });
    plot.addEventListener('pointermove', event => {
      if (drag?.pointer === event.pointerId) move(drag.index, ...pointerLocation(event));
    });
    plot.addEventListener('lostpointercapture', () => { drag = null; });
    [...markers, probe].forEach(marker => marker.addEventListener('keydown', event => {
      const direction = arrowSteps[event.key];
      if (!direction) return;
      event.preventDefault();
      event.stopPropagation();
      const index = Number(marker.dataset.voronoiMarker);
      const position = index ? centroids[index - 1] : point;
      const step = event.shiftKey ? .05 : .25;
      move(index, position[0] + direction[0] * step, position[1] + direction[1] * step);
    }));
    demo.querySelector('[data-voronoi-tie]').addEventListener('click', showTie);
    demo.querySelector('[data-voronoi-reset]').addEventListener('click', reset);
    reset();
  }

  const xPixel = x => 66 + 50 * (x + 6);
  const yPixel = density => 220 - 420 * density;
  const normalizer = Math.sqrt(2 * Math.PI);
  const gaussianDensity = (x, mean, variance = 1) =>
    Math.exp(-0.5 * (x - mean) ** 2 / variance) / (normalizer * Math.sqrt(variance));
  const formatDensity = value => value > 0 && value < 0.0001 ? value.toExponential(2) : value.toFixed(4);
  const formatPoint = value => String(value).replace('-', '−');

  for (const demo of document.querySelectorAll('[data-gaussian-density-demo]')) {
    const point = demo.querySelector('[data-gaussian-x]');
    const spread = demo.querySelector('[data-gaussian-variance]');
    const height = demo.querySelector('[data-gaussian-height]');
    const curve = demo.querySelector('.density-mini-curve');
    const guide = demo.querySelector('.density-mini-guide');
    const marker = demo.querySelector('.density-mini-point');
    const miniX = x => 58 + 48 * (x + 5);
    const miniY = density => 170 - 220 * density;

    function draw(updateCurve) {
      const x = point.valueAsNumber, variance = spread.valueAsNumber;
      const density = gaussianDensity(x, 0, variance);
      const screenX = miniX(x), screenY = miniY(density);
      height.value = formatDensity(density);
      point.closest('label').querySelector('output').value = formatPoint(x.toFixed(1));
      spread.closest('label').querySelector('output').value = variance.toFixed(1);
      guide.setAttribute('d', `M${screenX} 170V${screenY}H58`);
      marker.setAttribute('cx', screenX);
      marker.setAttribute('cy', screenY);
      if (updateCurve) {
        const points = Array.from({length: 101}, (_, i) => {
          const value = -5 + i / 10;
          return miniX(value) + ',' + miniY(gaussianDensity(value, 0, variance)).toFixed(2);
        });
        curve.setAttribute('points', points.join(' '));
      }
    }

    point.addEventListener('input', () => draw(false));
    spread.addEventListener('input', () => draw(true));
    draw(true);
  }

  for (const demo of document.querySelectorAll('[data-gmm-demo]')) {
    const preset = demo.querySelector('[data-gmm-preset]');
    const inputs = Array.from(demo.querySelectorAll('[data-gmm-input]'));
    const outputs = Array.from(demo.querySelectorAll('.gmm-controls output'));
    const otherPrior = demo.querySelector('[data-gmm-prior]');
    const plot = demo.querySelector('svg');
    const curves = [0, 1, 2].map(k => plot.querySelector('.curve-' + k));
    const guide = plot.querySelector('.guide');
    const markers = Array.from(plot.querySelectorAll('circle'));
    const results = Object.fromEntries([...demo.querySelectorAll('[data-gmm-result]')]
      .map(value => [value.dataset.gmmResult, value]));
    const observationLabel = demo.querySelector('[data-gmm-observation]');

    function draw() {
      const values = inputs.map(input => input.valueAsNumber);
      const [mean1, mean2, priorPercent, observation] = values;
      const prior = priorPercent / 100;
      const likelihoods = x => [gaussianDensity(x, mean1), gaussianDensity(x, mean2)];
      const weightedDensities = ([likelihood1, likelihood2]) => {
        const first = prior * likelihood1;
        const second = (1 - prior) * likelihood2;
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
        weightedDensities(likelihoods(x)).forEach((density, k) => paths[k].push(xPixel(x) + ',' + yPixel(density).toFixed(2)));
      }
      curves.forEach((curve, k) => curve.setAttribute('points', paths[k].join(' ')));

      if (guide) {
        const x = xPixel(observation);
        const atPoint = likelihoods(observation);
        const [first, second, evidence] = weightedDensities(atPoint);
        guide.setAttribute('x1', x);
        guide.setAttribute('x2', x);
        [first, second, evidence].forEach((density, k) => {
          markers[k].setAttribute('cx', x);
          markers[k].setAttribute('cy', yPixel(density));
        });
        const firstText = formatDensity(first);
        const secondText = formatDensity(second);
        const evidenceText = formatDensity(evidence);
        observationLabel.textContent = 'x = ' + formatPoint(observation);
        results.weighted1.textContent = prior.toFixed(2) + ' × ' + formatDensity(atPoint[0]) + ' ≈ ' + firstText;
        results.weighted2.textContent = (1 - prior).toFixed(2) + ' × ' + formatDensity(atPoint[1]) + ' ≈ ' + secondText;
        results.evidence.textContent = firstText + ' + ' + secondText + ' ≈ ' + evidenceText;
        results.posterior1.textContent = firstText + ' ÷ ' + evidenceText + ' ≈ ' + (100 * first / evidence).toFixed(1) + '%';
        results.posterior2.textContent = secondText + ' ÷ ' + evidenceText + ' ≈ ' + (100 * second / evidence).toFixed(1) + '%';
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
