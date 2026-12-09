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

  function drawFlower(preview, [stem, length, width, red, green, blue]) {
    const soil = 278;
    const center = 229 - 2.1 * stem;
    const tip = 24 + 6.1 * length;
    const halfWidth = 5 + 3.1 * width;

    const color = [red, green, blue];
    const blend = (target, amount) => 'rgb(' +
      color.map(channel => Math.round(channel + (target - channel) * amount)).join(',') + ')';
    const stemColor = preview.id + '-stem';
    const petalColor = preview.id + '-petal';
    const pollenColor = preview.id + '-pollen';

    const leaves = [[-1, .62], [1, .38]].map(([side, fraction]) => {
      const y = center + (soil - center) * fraction;
      return '<g transform="translate(145 ' + y + ') scale(' + side + ' 1)">' +
        '<path d="M0 0Q18 -34 61 -25Q35 3 0 0Z" fill="' + (side < 0 ? '#3d865f' : '#599873') + '"/>' +
        '<path d="M0 0Q26 -14 52 -23" fill="none" stroke="#9fca90" stroke-width="1.2"/></g>';
    }).join('');

    const outline = 'M0 -4 C' + [-halfWidth*.6,-tip*.26,-halfWidth*1.45,-tip*.76,-halfWidth*.62,-tip*.91].join(' ') +
      ' Q' + [-halfWidth*.1,-tip*1.09,halfWidth*.52,-tip*.94].join(' ') +
      ' C' + [halfWidth*1.45,-tip*.77,halfWidth*.82,-tip*.38,0,-4].join(' ') + 'Z';
    const petals = Array.from({length: 7}, (_, i) =>
      '<g transform="rotate(' + 360*i/7 + ')">' +
      '<path d="' + outline + '" fill="url(#' + petalColor + ')" stroke="' + blend(255, .43) + '" stroke-width="1.15"/>' +
      '<path d="M0 -12Q' + [halfWidth*.18,-tip*.56,0,-tip*.83].join(' ') + '" fill="none" stroke="' +
      blend(255, .25) + '" stroke-width=".9"/></g>').join('');
    const pollen = Array.from({length: 13}, (_, i) => {
      const angle = i * 2.39996;
      const radius = 3.05 * Math.sqrt(i);
      return '<circle cx="' + radius*Math.cos(angle) + '" cy="' + radius*Math.sin(angle) +
        '" r="1.2" fill="#ffe4a0"/>';
    }).join('');

    preview.innerHTML =
      '<defs><linearGradient id="' + stemColor + '" gradientUnits="userSpaceOnUse" x1="126" x2="158" y1="0" y2="0">' +
      '<stop stop-color="#2e6750"/><stop offset="1" stop-color="#9cc989"/></linearGradient>' +
      '<linearGradient id="' + petalColor + '" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="0" y2="' + -tip + '">' +
      '<stop stop-color="' + blend(0, .4) + '"/><stop offset=".51" stop-color="' + blend(255, 0) +
      '"/><stop offset="1" stop-color="' + blend(255, .36) + '"/></linearGradient>' +
      '<radialGradient id="' + pollenColor + '" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="14" fx="-4" fy="-5">' +
      '<stop stop-color="#ffdf91"/><stop offset="1" stop-color="#b36e38"/></radialGradient></defs>' +
      '<ellipse cx="145" cy="' + (soil+2) + '" rx="48" ry="7" fill="#172b2b"/>' +
      '<path d="M143 ' + soil + 'C127 ' + (soil-34) + ' 157 ' + (center+40) + ' 151 ' + center +
      '" fill="none" stroke="url(#' + stemColor + ')" stroke-width="5" stroke-linecap="round"/>' + leaves +
      '<g transform="translate(151 ' + center + ')">' + petals +
      '<circle r="14" fill="url(#' + pollenColor + ')"/>' + pollen + '</g>' +
      '<path d="M37 ' + soil + 'V' + center + 'M32 ' + soil + 'h11M32 ' + center +
      'h11" fill="none" stroke="#81b6a3" stroke-width=".9"/>' +
      '<text transform="translate(26 ' + (soil+center)/2 + ') rotate(-90)" text-anchor="middle" fill="#c9e2d9" ' +
      'font-family="Segoe UI, sans-serif" font-size="12">' + stem + ' cm</text>';
  }

  const flowerDemos = Array.from(document.querySelectorAll('[data-feature-space]'), demo => ({
    demo,
    dimensions: Number(demo.dataset.featureSpace),
    coordinates: Array.from(demo.querySelectorAll('[data-feature-coordinate]')),
    angle: demo.querySelector('[data-feature-angle]'),
    plot: demo.querySelector('.feature-plot'),
    preview: demo.querySelector('.feature-flower'),
    swatch: demo.querySelector('.feature-swatch'),
    vector: demo.querySelector('.feature-readout'),
  }));
  const flowerValues = flowerDemos[0]?.coordinates.map(input => Number(input.defaultValue));

  function renderFlowerFeatures({dimensions, coordinates, angle, plot, preview, swatch, vector}) {
    const recorded = flowerValues.slice(0, dimensions);
    const maximums = coordinates.slice(0, dimensions).map(input => Number(input.max));
    const axisNames = coordinates.map(input => input.dataset.axis);
    const rgb = 'rgb(' + flowerValues.slice(3).join(', ') + ')';
    coordinates.forEach((input, i) => {
      input.value = flowerValues[i];
      input.parentElement.querySelector('output').textContent = input.value;
    });
    swatch.firstElementChild.style.backgroundColor = rgb;
    swatch.querySelector('output').textContent = rgb.toUpperCase();
    preview.setAttribute('aria-label', 'Flower with ' + coordinates.map((input, i) =>
      input.dataset.name.toLowerCase() + ' ' + flowerValues[i] + ' ' + input.dataset.unit).join(', '));
    drawFlower(preview, flowerValues);
    vector.textContent = '(' + recorded.join(', ') + ')';
    plot.setAttribute('aria-label', 'Recorded flower coordinates. ' + coordinates.slice(0, dimensions).map((input, i) =>
      input.dataset.name + ' ' + recorded[i] + ' ' + input.dataset.unit).join(', '));

    const line = (points, kind) => '<polyline class="' + kind + '" points="' +
      points.map(point => point.map(n => n.toFixed(2)).join(',')).join(' ') + '"/>';
    const words = ([x, y], label, anchor = 'middle') =>
      '<text x="' + x + '" y="' + y + '" text-anchor="' + anchor + '">' + label + '</text>';
    const dot = ([x, y], kind, size) =>
      '<circle cx="' + x + '" cy="' + y + '" r="' + size + '" class="' + kind + '"/>';

    if (dimensions === 6) {
      // Parallel coordinates let each measurement keep its own units.
      const ends = maximums.map((_, i) => 50 + 80 * i);
      const positions = recorded.map((value, i) => [ends[i], 237 - 181 * value / maximums[i]]);
      plot.innerHTML = ends.map((x, i) =>
        line([[x, 56], [x, 237]], 'feature-axis') +
        words([x, 37], maximums[i]) + words([x, 257], '0') +
        words([x, 282], axisNames[i])).join('') +
        line(positions, 'feature-profile') + positions.map(point => dot(point, 'feature-selected', 5.5)).join('');
      return;
    }

    if (angle) angle.parentElement.querySelector('output').textContent = angle.value + '°';
    const radians = (angle ? Number(angle.value) : 0) * Math.PI / 180;
    const origin = angle ? [225, 167] : [63, dimensions === 1 ? 145 : 237];
    const directions = angle
      ? [[3.65 * Math.cos(radians), 1.53 * Math.sin(radians)], [-18 * Math.sin(radians), 8 * Math.cos(radians)], [0, -25]]
      : [[6.2, 0], [0, -21]];
    const project = coords => coords.reduce(([x, y], value, i) =>
      [x + value * directions[i][0], y + value * directions[i][1]], origin);
    const axisPosition = (axis, value) => project(maximums.map((_, i) => i === axis ? value : 0));

    const ticks = [[15, 30, 45, 60], [3, 6, 9], [1, 3, 5]];
    const axes = maximums.map((max, i) => {
      const [x, y] = axisPosition(i, max);
      const axisLabel = angle ? [[x + 5, y + 24], [x - 6, y + 24], [x, y - 20]][i]
        : [[260, dimensions === 1 ? 199 : 286], [86, 28]][i];
      const offset = (angle ? [[12, -9], [-15, -7], [19, 4]] : [[0, 22], [-19, 4]])[i];
      const markers = ticks[i].map(value => {
        const [tx, ty] = axisPosition(i, value);
        return dot([tx, ty], 'feature-tick', 2.8) + words([tx + offset[0], ty + offset[1]], value);
      }).join('');
      return line([origin, [x, y]], 'feature-axis') + markers +
        words(axisLabel, coordinates[i].dataset.name + ' (cm)');
    }).join('');

    const [stem, length] = recorded;
    const base = project([stem, length, 0].slice(0, dimensions));
    const guides = dimensions < 2 ? '' : line(
      [axisPosition(0, stem), base, axisPosition(1, length)], 'feature-guide');
    const widthGuide = angle ? line([base, project(recorded)], 'feature-guide') : '';
    plot.innerHTML = axes + guides + widthGuide + dot(project(recorded), 'feature-selected', 7);
  }

  for (const flower of flowerDemos) {
    flower.coordinates.forEach((input, i) => input.addEventListener('input', () => {
      flowerValues[i] = Number(input.value);
      flowerDemos.forEach(renderFlowerFeatures);
    }));
    flower.angle?.addEventListener('input', () => renderFlowerFeatures(flower));
    flower.demo.querySelector('[data-feature-reset]').addEventListener('click', () => {
      flower.coordinates.forEach((input, i) => { flowerValues[i] = Number(input.defaultValue); });
      if (flower.angle) flower.angle.value = flower.angle.defaultValue;
      flowerDemos.forEach(renderFlowerFeatures);
    });
    renderFlowerFeatures(flower);
  }

  function paintDigit(canvas, values, label) {
    Array.from(canvas.children).forEach((pixel, index) => {
      const gray = Math.round(255 * Math.max(0, Math.min(16, values[index])) / 16);
      pixel.setAttribute('fill', 'rgb(' + gray + ',' + gray + ',' + gray + ')');
    });
    canvas.setAttribute('aria-label', label);
  }

  for (const demo of document.querySelectorAll('[data-digit-compression]')) {
    const data = JSON.parse(demo.querySelector('script').textContent);
    const digit = demo.querySelector('[data-digit-choice]');
    const slider = demo.querySelector('[data-digit-components]');
    const original = demo.querySelector('[data-digit-original]');
    const reconstructed = demo.querySelector('[data-digit-reconstructed]');
    const count = demo.querySelector('[data-digit-count]');
    const variance = demo.querySelector('[data-digit-variance]');
    const error = demo.querySelector('[data-digit-error]');

    function draw() {
      const k = data.components[Number(slider.value)];
      const current = data.reconstructions[k];
      const index = Number(digit.value);
      paintDigit(original, data.originals[index], 'Original handwritten digit ' + digit.value);
      paintDigit(reconstructed, current.images[index], 'Digit ' + digit.value + ' reconstructed from ' + k + ' components');
      count.value = k;
      slider.setAttribute('aria-valuetext', k + ' components');
      variance.textContent = current.variance.toFixed(1) + '%';
      error.textContent = current.rmse[index].toFixed(2);
    }

    digit.addEventListener('change', draw);
    slider.addEventListener('input', draw);
    draw();
  }

  for (const demo of document.querySelectorAll('[data-digit-embedding]')) {
    const data = JSON.parse(demo.querySelector('script').textContent);
    const digit = demo.querySelector('[data-digit-choice]');
    const settings = demo.querySelector('[data-tsne-setting]');
    const original = demo.querySelector('[data-digit-original]');
    const panels = Array.from(demo.querySelectorAll('[data-embedding]'));
    const scores = demo.querySelector('[data-selected-pca-scores]');
    const mapColors = Array.from(demo.querySelectorAll('.pca-embedding-legend i'), node => node.style.backgroundColor);

    function drawPlot(svg, key, selected, neighbors) {
      const coordinates = data.embeddings[key];
      const columns = [coordinates.map(point => point[0]), coordinates.map(point => point[1])];
      const mins = columns.map(values => Math.min(...values));
      const maxs = columns.map(values => Math.max(...values));
      // One aspect ratio per map. PCA coordinates and t-SNE coordinates use different units.
      const scale = Math.min(375 / (maxs[0] - mins[0]), 225 / (maxs[1] - mins[1]));
      const position = ([x, y]) => [
        215 + (x - (mins[0] + maxs[0]) / 2) * scale,
        125 - (y - (mins[1] + maxs[1]) / 2) * scale
      ];
      const mapped = coordinates.map(position);
      const [cx, cy] = mapped[selected];
      const distance2 = ([x, y]) => (x - cx) ** 2 + (y - cy) ** 2;
      const nearest = mapped.map((point, index) => [distance2(point), index])
        .filter(([, index]) => index !== selected)
        .sort(([a],[b]) => a - b).slice(0, 5).map(([, index]) => index);
      const overlap = neighbors.filter(index => nearest.includes(index)).length;
      let axes = '';
      if (key === 'PCA') {
        const [zeroX, zeroY] = position([0, 0]);
        const ticks = [-20, 0, 20].map(tick => {
          const [x, y] = position([tick, tick]);
          const gridClass = tick === 0 ? 'concept-axis' : 'pca-map-grid';
          return '<path class="' + gridClass + '" d="M' + x + ' 32V246 M30 ' + y + 'H408"/>'
            + '<text class="pca-map-tick" x="' + x + '" y="259" text-anchor="middle">' + tick + '</text>'
            + '<text class="pca-map-tick" x="25" y="' + (y + 3) + '" text-anchor="end">' + tick + '</text>';
        }).join('');
        axes = '<path class="concept-axis" d="M30 32V246H408"/>' + ticks
          + '<text class="concept-hint" x="215" y="279" text-anchor="middle">PC1 · ' + data.pcaAxes[0] + '% variance</text>'
          + '<text class="concept-hint" x="32" y="24">PC2 · ' + data.pcaAxes[1] + '% variance</text>'
          + '<path class="pca-map-score-guide" d="M' + cx + ' ' + zeroY + 'V' + cy + 'H' + zeroX + '"/>';
      }
      const points = mapped.map(([x,y], i) => '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1)
        + '" r="2.55" fill="' + mapColors[data.labels[i]] + '" opacity=".69"/>').join('');
      const links = neighbors.map(i => {
        const [x,y] = mapped[i];
        return '<path class="pca-map-neighbor" d="M' + cx + ' ' + cy + 'L' + x + ' ' + y + '"/>'
          + '<circle class="pca-map-neighbor-end" cx="' + x + '" cy="' + y + '" r="4.3"/>';
      }).join('');
      svg.innerHTML = axes + points + links + '<circle class="pca-map-focus" cx="' + cx + '" cy="' + cy + '" r="8"/>';
      svg.setAttribute('aria-label', (key === 'PCA' ? 'PCA' : 't-SNE') + ' map. ' + overlap
        + ' of the five closest original neighbors are also among the five closest on this map.');
      svg.parentElement.querySelector('[data-retained-neighbors]').value = overlap + ' / 5 nearest neighbors kept';
    }

    function draw() {
      const index = Number(digit.value);
      const selected = data.selected[index];
      const neighbors = data.originalNeighbors[index];
      const [pc1, pc2] = data.embeddings.PCA[selected];
      scores.textContent = 'Digit ' + index + ' scores · PC1 ' + pc1.toFixed(2) + ' · PC2 ' + pc2.toFixed(2);
      paintDigit(original, data.originals[index], 'Selected handwritten digit ' + index);
      panels.forEach(svg => drawPlot(svg, svg.dataset.embedding === 'PCA' ? 'PCA' : settings.value, selected, neighbors));
    }

    digit.addEventListener('change', draw);
    settings.addEventListener('change', draw);
    draw();
  }

  for (const sequence of document.querySelectorAll('[data-pca-sequence]')) {
    const captions = Array.from(sequence.querySelectorAll('[data-pca-stage-text]'));
    const play = sequence.querySelector('[data-pca-play]');
    const back = sequence.querySelector('[data-pca-back]');
    const next = sequence.querySelector('[data-pca-next]');
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const intervals = [0, 1150, 1300, 1900];
    let timer;
    let stage = captions.length;

    function show(step) {
      stage = step;
      sequence.dataset.stage = step;
      captions.forEach((caption, i) => { caption.hidden = i !== step - 1; });
      back.disabled = step === 1;
      next.disabled = step === captions.length;
    }

    function pause() {
      window.clearTimeout(timer);
      timer = undefined;
      play.textContent = stage === captions.length ? 'Replay animation' : 'Play animation';
    }

    function advance() {
      if (stage === captions.length) {
        pause();
        return;
      }
      timer = window.setTimeout(() => {
        show(stage + 1);
        advance();
      }, intervals[stage]);
    }

    function restart() {
      pause();
      // Reapply the first stage even when replaying it from a paused state.
      sequence.removeAttribute('data-stage');
      sequence.getBoundingClientRect();
      show(1);
      play.textContent = 'Pause animation';
      advance();
    }

    play.addEventListener('click', () => { if (timer) pause(); else restart(); });
    back.addEventListener('click', () => { pause(); show(stage - 1); });
    next.addEventListener('click', () => { pause(); show(stage + 1); });
    const deck = window.Reveal;
    if (deck && sequence.closest('.reveal')) {
      const currentSlide = sequence.closest('section');
      function onSlide(event) {
        pause();
        if (event.currentSlide !== currentSlide) return;
        if (reducedMotion.matches) show(1);
        else restart();
      }
      deck.on('ready', onSlide);
      deck.on('slidechanged', onSlide);
    }
  }

  for (const demo of document.querySelectorAll('[data-eigen-demo]')) {
    const toolbar = demo.querySelector('.eigen-toolbar');
    const vectorSelection = toolbar.querySelector('fieldset');
    const apply = demo.querySelector('[data-eigen-apply]');
    const derive = demo.querySelector('[data-eigen-derive]');
    const showDerivationLabel = derive.textContent;
    const derivation = demo.querySelector('.eigen-derivation');
    const plotPanels = demo.querySelector('.eigen-panels');
    const panels = Array.from(demo.querySelectorAll('[data-eigen-case]'));

    function render() {
      const selected = toolbar.querySelector('input:checked').value;
      const applied = apply.getAttribute('aria-pressed') === 'true';
      demo.toggleAttribute('data-eigen-applied', applied);
      panels.forEach(panel => {
        panel.hidden = panel.dataset.eigenCase !== selected;
        panel.querySelector('[data-eigen-result]').hidden = !applied;
        const label = applied ? panel.dataset.eigenAfterLabel : panel.dataset.eigenBeforeLabel;
        panel.querySelector('svg').setAttribute('aria-label', label);
      });
    }

    toolbar.addEventListener('change', render);
    apply.addEventListener('click', () => {
      apply.setAttribute('aria-pressed', String(apply.getAttribute('aria-pressed') === 'false'));
      render();
    });
    derive.addEventListener('click', () => {
      const showDerivation = derivation.hidden;
      derivation.hidden = !showDerivation;
      plotPanels.hidden = showDerivation;
      vectorSelection.disabled = showDerivation;
      apply.disabled = showDerivation;
      derive.setAttribute('aria-expanded', String(showDerivation));
      derive.textContent = showDerivation ? 'Back to the plot' : showDerivationLabel;
    });
  }

  for (const example of document.querySelectorAll('.lesson-example:not([data-feature-space], [data-gmm-demo], [data-voronoi], [data-gaussian-density-demo])')) {
    const control = example.querySelector('[data-choice]');
    const output = example.querySelector('[data-choice-output]');
    const previous = example.querySelector('[data-prev]');
    const next = example.querySelector('[data-next]');
    const views = Array.from(example.querySelectorAll('[data-view]'));
    const presets = Array.from(example.querySelectorAll('[data-choice-index]'));

    function show(index) {
      control.value = index;
      views.forEach((panel, i) => { panel.hidden = i !== index; });
      if (output) {
        output.textContent = views[index].dataset.value;
        control.setAttribute('aria-valuetext', views[index].dataset.value);
      }
      previous.disabled = index === 0;
      next.disabled = index === views.length - 1;
      presets.forEach(button => button.setAttribute('aria-pressed', String(Number(button.dataset.choiceIndex) === index)));
    }

    control.addEventListener('input', () => show(Number(control.value)));
    previous.addEventListener('click', () => show(Number(control.value) - 1));
    next.addEventListener('click', () => show(Number(control.value) + 1));
    presets.forEach(button => button.addEventListener('click', () => show(Number(button.dataset.choiceIndex))));
    show(Number(example.dataset.initial || 0));
  }

  for (const quiz of document.querySelectorAll('[data-whitening-quiz]')) {
    const answers = [...quiz.querySelectorAll('[data-whitening-answer]')];
    const feedback = quiz.querySelector('[role="status"]');
    for (const answer of answers) {
      answer.addEventListener('click', () => {
        answers.forEach(button => button.removeAttribute('data-result'));
        const correct = answer.dataset.whiteningAnswer === 'true';
        answer.dataset.result = correct ? 'correct' : 'incorrect';
        feedback.textContent = correct
          ? 'Correct. Divide the PC1 score by 3 and the PC2 score by 1.'
          : 'Try again. Use the standard deviation of each component.';
      });
    }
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
