(() => {
  'use strict';

  const palette = ['#78b4ff', '#ffd08a', '#79ead5'];
  const modeNames = { minmax: 'Min–max', standard: 'Standardized', whiten: 'Whitened' };
  const modes = {
    minmax: 'Each feature uses its own fitted minimum and maximum.',
    standard: 'Each original feature has mean 0 and sample variance 1.',
    whiten: 'The principal components have sample variance 1 and zero pairwise covariance.',
  };
  const dot = (a, b) => a.reduce((sum, value, i) => sum + value * b[i], 0);
  const multiply = (matrix, point) => matrix.map(row => dot(row, point));
  const format = value => Math.abs(value) < .005 ? '0.00' : value.toFixed(2);
  const greatest = data => data.reduce((high, row) => Math.max(high, ...row.map(Math.abs)), 0);
  const radius = rows => Math.max(...rows.map(row => Math.hypot(...row)));

  function moments(rows) {
    const mean = rows[0].map((_, j) => rows.reduce((sum, row) => sum + row[j], 0) / rows.length);
    const centered = rows.map(row => row.map((value, j) => value - mean[j]));
    const covariance = mean.map((_, j) => mean.map((_, k) =>
      centered.reduce((sum, row) => sum + row[j] * row[k], 0) / (rows.length - 1)));
    return { centered, covariance };
  }

  function principalDirections(covariance) {
    // Jacobi rotations diagonalize these small symmetric covariance matrices.
    const matrix = covariance.map(row => [...row]);
    const size = matrix.length;
    const vectors = matrix.map((row, i) => row.map((_, j) => Number(i === j)));
    for (let iteration = 0; iteration < 32; iteration++) {
      let p = 0;
      let q = 1;
      for (let i = 0; i < size; i++) {
        for (let j = i + 1; j < size; j++) {
          if (Math.abs(matrix[i][j]) > Math.abs(matrix[p][q])) {
            p = i;
            q = j;
          }
        }
      }
      const cross = matrix[p][q];
      if (Math.abs(cross) < 1e-12) break;
      const pp = matrix[p][p];
      const qq = matrix[q][q];
      const angle = .5 * Math.atan2(2 * cross, qq - pp);
      const cos = Math.cos(angle);
      const sin = Math.sin(angle);
      for (let i = 0; i < size; i++) {
        if (i !== p && i !== q) {
          const a = matrix[i][p];
          const b = matrix[i][q];
          matrix[i][p] = matrix[p][i] = cos * a - sin * b;
          matrix[i][q] = matrix[q][i] = sin * a + cos * b;
        }
        const a = vectors[i][p];
        const b = vectors[i][q];
        vectors[i][p] = cos * a - sin * b;
        vectors[i][q] = sin * a + cos * b;
      }
      matrix[p][p] = cos ** 2 * pp - 2 * cos * sin * cross + sin ** 2 * qq;
      matrix[q][q] = sin ** 2 * pp + 2 * cos * sin * cross + cos ** 2 * qq;
      matrix[p][q] = matrix[q][p] = 0;
    }
    return matrix.map((row, j) => {
      const direction = vectors.map(vector => vector[j]);
      const strongest = direction.reduce((a, b) => Math.abs(a) >= Math.abs(b) ? a : b);
      return { variance: row[j], direction: direction.map(value => value * Math.sign(strongest)) };
    }).sort((a, b) => b.variance - a.variance);
  }

  function transform(rows) {
    const { centered, covariance } = moments(rows);
    const axes = rows[0].map((_, j) => rows.map(row => row[j]));
    const mins = axes.map(axis => Math.min(...axis));
    const spans = axes.map((axis, j) => Math.max(...axis) - mins[j]);
    const principal = principalDirections(covariance);
    return {
      original: rows,
      minmax: rows.map(row => row.map((value, j) => (value - mins[j]) / spans[j])),
      standard: centered.map(row => row.map((value, j) => value / Math.sqrt(covariance[j][j]))),
      whiten: centered.map(row => principal.map(({ variance, direction }) => dot(row, direction) / Math.sqrt(variance))),
    };
  }

  function featureSummary(rows) {
    const { covariance } = moments(rows);
    const variances = covariance.map((row, j) => format(row[j]));
    const cross = Math.max(...covariance.flatMap((row, j) => row.slice(j + 1).map(Math.abs)));
    return 'Variance ' + variances.join(' / ') + ' · largest |covariance| ' + format(cross);
  }

  function clear(canvas) {
    const context = canvas.getContext('2d');
    context.fillStyle = '#0c141f';
    context.fillRect(0, 0, canvas.width, canvas.height);
    return context;
  }

  function line(context, from, to, color, width = 1) {
    context.beginPath();
    context.moveTo(from[0], from[1]);
    context.lineTo(to[0], to[1]);
    context.strokeStyle = color;
    context.lineWidth = width;
    context.stroke();
  }

  function label(context, text, x, y, color = '#bfcfe1') {
    context.fillStyle = color;
    context.font = '17px Segoe UI, sans-serif';
    context.fillText(text, x, y);
  }

  function imageRows(pixels) {
    return pixels.map((pixel, i) => {
      const ink = pixel / 16;
      const x = (i % 8) / 7;
      const y = Math.floor(i / 8) / 7;
      return [.13 + .65 * ink + .14 * x, .19 + .52 * ink + .17 * y, .36 + .42 * ink + .14 * (1 - x) * y];
    });
  }

  function drawImage(canvas, rows, channel, pixel, signed) {
    const context = clear(canvas);
    const cell = 31;
    const left = canvas.width / 2 - 4 * cell;
    const top = 14;
    rows.forEach((row, i) => {
      const value = row[channel];
      if (signed) {
        const amount = Math.min(1, Math.abs(value) / 3);
        const tone = value < 0 ? [101, 165, 255] : [255, 170, 104];
        context.fillStyle = 'rgb(' + tone.map((v, j) => Math.round([29, 42, 57][j] * (1 - amount) + v * amount)).join(',') + ')';
      } else {
        const gray = Math.round(255 * value);
        context.fillStyle = 'rgb(' + [gray, gray, gray].join(',') + ')';
      }
      const x = left + (i % 8) * cell;
      const y = top + Math.floor(i / 8) * cell;
      context.fillRect(x, y, cell, cell);
      if (i === pixel) {
        context.lineWidth = 3;
        context.strokeStyle = '#79ead5';
        context.strokeRect(x + 1.5, y + 1.5, cell - 3, cell - 3);
      }
    });
    label(context, signed ? 'Blue −   ·   neutral 0   ·   orange +' : 'Dark 0   ·   bright 1', left, 286);
  }

  const sampleRate = 8000;
  function audioRows() {
    return Array.from({ length: 6400 }, (_, i) => {
      const t = 2 * Math.PI * i / sampleRate;
      const shared = Math.sin(220 * t);
      return [.12 + .49 * shared + .11 * Math.sin(440 * t), -.08 + .23 * shared + .08 * Math.sin(330 * t)];
    });
  }

  function drawAudio(canvas, rows, names, extent) {
    const context = clear(canvas);
    const count = 200;
    names.forEach((name, j) => {
      const base = 78 + 126 * j;
      label(context, name, 55, base - 45, palette[j]);
      line(context, [55, base], [canvas.width - 26, base], '#40536b');
      label(context, '0', 31, base + 5);
      context.beginPath();
      for (let i = 0; i < count; i++) {
        const x = 55 + i * (canvas.width - 81) / (count - 1);
        const y = base - 49 * rows[i][j] / extent;
        if (i === 0) context.moveTo(x, y);
        else context.lineTo(x, y);
      }
      context.strokeStyle = palette[j];
      context.lineWidth = 2.6;
      context.stroke();
    });
    label(context, '0 ms', 55, 282);
    label(context, '25 ms', canvas.width - 76, 282);
  }

  function cloudRows() {
    let seed = 145;
    function uniform() {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      return (seed + .5) / 4294967296;
    }
    function normal() {
      return Math.sqrt(-2 * Math.log(uniform())) * Math.cos(2 * Math.PI * uniform());
    }
    return Array.from({ length: 420 }, () => {
      const a = normal(), b = normal(), c = normal();
      return [2.4 * a + .66 * b + 1.2, 1.15 * a + .72 * b - .4, .55 * a + .3 * b + .85 * c + .7];
    });
  }

  function projector(canvas, yaw, extent) {
    const radians = yaw * Math.PI / 180;
    const a = Math.cos(radians), b = Math.sin(radians);
    const tilt = .41;
    const scale = canvas.height * .41 / extent;
    return ([x, y, z]) => {
      const across = a * x - b * y;
      const depth = b * x + a * y;
      return [canvas.width / 2 + scale * across,
        canvas.height / 2 - scale * (Math.cos(tilt) * z - Math.sin(tilt) * depth),
        Math.cos(tilt) * depth + Math.sin(tilt) * z];
    };
  }

  function drawCloud(canvas, rows, yaw, extent, names) {
    const context = clear(canvas);
    const project = projector(canvas, yaw, extent * .92);
    const origin = project([0, 0, 0]);
    names.forEach((name, i) => {
      const end = project(names.map((_, j) => i === j ? .88 * extent : 0));
      line(context, origin, end, palette[i], 1.5);
      label(context, name, end[0] + 8, end[1] + 4, palette[i]);
    });
    for (const [x, y, depth] of rows.map(project).sort((a, b) => a[2] - b[2])) {
      context.beginPath();
      context.arc(x, y, 2.6, 0, Math.PI * 2);
      context.fillStyle = 'rgba(126, 223, 208, ' + Math.max(.22, Math.min(.9, .53 + depth / (3 * extent))) + ')';
      context.fill();
    }
  }

  function renderOnSlideEntry(demo, render) {
    const deck = window.Reveal;
    const slide = demo.closest('.slides section');
    if (!deck || !slide) {
      render();
      return;
    }

    function onEntry({ currentSlide }) {
      if (currentSlide !== slide) return;
      requestAnimationFrame(() => {
        if (deck.getCurrentSlide() === slide) render();
      });
    }

    deck.on('ready', onEntry);
    deck.on('slidechanged', onEntry);
    if (deck.isReady()) onEntry({ currentSlide: deck.getCurrentSlide() });
  }

  function mountMedia(demo) {
    const kind = demo.dataset.preprocessingMedia;
    const originals = kind === 'image' ? imageRows(JSON.parse(demo.querySelector('script').textContent))
      : kind === 'audio' ? audioRows() : cloudRows();
    const datasets = transform(originals);
    const summaries = Object.fromEntries(Object.entries(datasets).map(([name, rows]) => [name, featureSummary(rows)]));
    const [before, after] = demo.querySelectorAll('canvas');
    const [beforeInfo, afterInfo] = demo.querySelectorAll('[data-media-summary]');
    const beforeTitle = before.closest('figure').querySelector('figcaption');
    const afterTitle = after.closest('figure').querySelector('figcaption');
    const mode = demo.querySelector('[data-media-mode]');
    const sameScale = demo.querySelector('[data-media-scale]');
    const detail = demo.querySelector('[data-media-detail]');
    const maximum = Math.max(...Object.values(datasets).map(greatest));
    const radii = kind === 'cloud' ? Object.fromEntries(Object.entries(datasets).map(([name, rows]) => [name, radius(rows)])) : {};
    let context, playing;

    function stopAudio() {
      if (!playing) return;
      const source = playing;
      playing = undefined;
      source.stop();
      demo.querySelector('[data-media-audio="stop"]').disabled = true;
    }

    async function playAudio(rows) {
      stopAudio();
      try {
        context ??= new AudioContext();
        await context.resume();
        const buffer = context.createBuffer(2, rows.length, sampleRate);
        const gain = .75 / maximum;
        for (let j = 0; j < 2; j++) {
          const output = buffer.getChannelData(j);
          rows.forEach((row, i) => {
            const fade = Math.min(1, i / 160, (rows.length - 1 - i) / 160);
            output[i] = gain * fade * row[j];
          });
        }
        stopAudio();
        const source = context.createBufferSource();
        source.buffer = buffer;
        source.connect(context.destination);
        playing = source;
        const stop = demo.querySelector('[data-media-audio="stop"]');
        stop.disabled = false;
        source.onended = () => {
          if (playing === source) {
            playing = undefined;
            stop.disabled = true;
          }
          source.disconnect();
        };
        source.start();
      } catch {
        detail.textContent = 'Audio playback is unavailable in this browser. You can still compare the waveforms.';
      }
    }

    function render() {
      const selected = mode.value;
      const rows = datasets[selected];
      const pcs = selected === 'whiten';
      afterTitle.textContent = modeNames[selected];
      beforeInfo.textContent = summaries.original;
      afterInfo.textContent = summaries[selected];
      detail.textContent = modes[selected];
      if (kind === 'image') {
        const channelInput = demo.querySelector('[data-media-channel]');
        const channel = Number(channelInput.value);
        const names = ['Red', 'Green', 'Blue'];
        Array.from(channelInput.options).forEach((option, i) => {
          option.textContent = pcs ? names[i] + ' / PC' + (i + 1) : names[i];
        });
        beforeTitle.textContent = 'Original · ' + names[channel];
        afterTitle.textContent = modeNames[selected] + ' · ' + (pcs ? 'PC' + (channel + 1) : names[channel]);
        const pixel = Number(demo.querySelector('[data-media-pixel]').value) - 1;
        demo.querySelector('[data-media-pixel-index]').textContent = pixel + 1;
        drawImage(before, originals, channel, pixel, false);
        drawImage(after, rows, channel, pixel, selected !== 'minmax');
        detail.textContent = 'Pixel ' + (pixel + 1) + ' · Original ' + format(originals[pixel][channel])
          + ' / transformed ' + format(rows[pixel][channel]) + '. '
          + (pcs ? 'Each PC combines all three color channels.' : modes[selected]);
      } else if (kind === 'audio') {
        drawAudio(before, originals, ['Left', 'Right'], maximum);
        drawAudio(after, rows, pcs ? ['PC1', 'PC2'] : ['Left', 'Right'], maximum);
        detail.textContent += ' Both waveforms and clips use the same gain for comparison.';
      } else {
        const yaw = Number(demo.querySelector('[data-media-angle]').value);
        const shared = sameScale.getAttribute('aria-pressed') === 'true';
        const commonRadius = Math.max(radii.original, radii[selected]);
        drawCloud(before, originals, yaw, shared ? commonRadius : radii.original, ['X', 'Y', 'Z']);
        drawCloud(after, rows, yaw, shared ? commonRadius : radii[selected], pcs ? ['PC1', 'PC2', 'PC3'] : ['X', 'Y', 'Z']);
        detail.textContent += shared ? ' Both clouds use the same plot scale.' : ' Each view is fitted to its own cloud.';
      }
    }

    demo.addEventListener('input', () => { stopAudio(); render(); });
    sameScale?.addEventListener('click', () => {
      sameScale.setAttribute('aria-pressed', String(sameScale.getAttribute('aria-pressed') !== 'true'));
      render();
    });
    if (kind === 'audio') {
      demo.querySelectorAll('[data-media-audio]').forEach(button => button.addEventListener('click', () => {
        const action = button.dataset.mediaAudio;
        if (action === 'stop') stopAudio();
        else playAudio(datasets[action === 'original' ? 'original' : mode.value]);
      }));
      window.Reveal?.on('slidechanged', stopAudio);
    }
    renderOnSlideEntry(demo, render);
  }

  function spacecraft() {
    const points = [];
    const faces = [];
    const ringSize = 12;
    const rings = [
      [-2.8, .25, -.13], [-2.3, .46, -.09], [-1.3, .57, 0],
      [-.1, .52, .03], [1.3, .42, .07], [2.4, .27, .11], [3.15, .05, .13],
    ];
    rings.forEach(([x, width, offset], ring) => {
      for (let side = 0; side < ringSize; side++) {
        const angle = 2 * Math.PI * side / ringSize;
        points.push([x, width * Math.cos(angle), offset + .83 * width * Math.sin(angle)]);
        if (ring > 0) {
          const a = (ring - 1) * ringSize + side;
          const b = (ring - 1) * ringSize + (side + 1) % ringSize;
          faces.push({ ids: [a, b, b + ringSize, a + ringSize], color: side < ringSize / 2 ? '#75bafa' : '#627dab' });
        }
      }
    });
    const cap = Array.from({ length: ringSize }, (_, i) => i);
    faces.push({ ids: cap, color: '#b5c5e1' }, { ids: cap.map(i => i + (rings.length - 1) * ringSize), color: '#9ad9ef' });

    function prism(outline, displacement, color) {
      const start = points.length;
      const ids = outline.map((_, i) => start + i);
      const other = ids.map(i => i + ids.length);
      points.push(...outline, ...outline.map(point => point.map((value, j) => value + displacement[j])));
      faces.push({ ids, color }, { ids: other, color });
      ids.forEach((a, i) => {
        const j = (i + 1) % ids.length;
        faces.push({ ids: [a, ids[j], other[j], other[i]], color });
      });
    }

    for (const sign of [-1, 1]) {
      prism([[1.1, .35, 0], [-.8, 2.2, -.09], [-1.76, 2.07, -.15], [-1.64, .37, -.18]]
        .map(([x, y, z]) => [x, sign*y, z]), [0, 0, .13], '#79ead5');
      prism([[-1.85, .26, -.05], [-2.55, .91, -.08], [-2.82, .79, -.09], [-2.73, .21, -.12]]
        .map(([x, y, z]) => [x, sign*y, z]), [0, 0, .10], '#a6b3f9');
    }
    prism([[-.85, -.06, .38], [-1.83, -.06, 1.48], [-2.29, -.06, 1.36], [-2.46, -.06, .21]],
      [0, .12, 0], '#b6a8ff');
    prism([[1.72, 0, .41], [.83, -.25, .48], [.19, -.22, .58], [.19, .22, .58], [.83, .25, .48]],
      [0, 0, .10], '#ffd08a');

    const bank = -.24, pitch = -.43, yaw = .49;
    const rotated = points.map(([x, y, z]) => {
      const yBank = y * Math.cos(bank) - z * Math.sin(bank);
      const zBank = y * Math.sin(bank) + z * Math.cos(bank);
      const xPitch = x * Math.cos(pitch) + zBank * Math.sin(pitch);
      return [xPitch * Math.cos(yaw) - yBank * Math.sin(yaw),
        xPitch * Math.sin(yaw) + yBank * Math.cos(yaw), -x * Math.sin(pitch) + zBank * Math.cos(pitch)];
    });
    return { points: rotated, faces, tip: (rings.length - 1) * ringSize };
  }

  const cross = ([a, b, c], [d, e, f]) => [b*f - c*e, c*d - a*f, a*e - b*d];

  function fittedMeshFrames(mesh) {
    const { centered, covariance } = moments(mesh.points);
    const principal = principalDirections(covariance);
    const rotation = principal.map(component => component.direction);
    if (dot(rotation[0], cross(rotation[1], rotation[2])) < 0) {
      // Eigenvector signs are arbitrary. Choose a right-handed frame for a pure rotation.
      rotation[2] = rotation[2].map(value => -value);
    }
    const rotated = centered.map(point => multiply(rotation, point));
    const factors = principal.map(component => 1 / Math.sqrt(component.variance));
    const whitened = rotated.map(point => point.map((value, j) => value * factors[j]));
    const axisVector = [rotation[2][1] - rotation[1][2], rotation[0][2] - rotation[2][0], rotation[1][0] - rotation[0][1]];
    const axisLength = Math.hypot(...axisVector);
    const axis = axisVector.map(value => value / axisLength);
    const trace = rotation.reduce((sum, row, j) => sum + row[j], 0);
    const angle = Math.atan2(axisLength / 2, (trace - 1) / 2);

    function interpolateRotation(progress) {
      if (progress === 0) return centered;
      if (progress === 1) return rotated;
      const cos = Math.cos(progress * angle);
      const sin = Math.sin(progress * angle);
      return centered.map(point => {
        const perpendicular = cross(axis, point);
        const parallel = dot(axis, point);
        return point.map((value, j) => cos * value + sin * perpendicular[j] + (1 - cos) * parallel * axis[j]);
      });
    }

    return { centered, rotated, whitened, rotation, covariance, principal, factors, interpolateRotation };
  }

  function mountWhiteningMesh(demo) {
    const mesh = spacecraft();
    const { centered, rotated, whitened, rotation, covariance, principal, factors, interpolateRotation } = fittedMeshFrames(mesh);
    const figures = [...demo.querySelectorAll('figure')];
    const canvases = figures.map(figure => figure.querySelector('canvas'));
    const steps = demo.querySelector('[data-whitening-stage]');
    const view = demo.querySelector('[data-media-angle]');
    const detail = demo.querySelector('[data-whitening-detail]');
    const play = demo.querySelector('[data-whitening-play]');
    const captions = ['Subtract the mean position from each vertex to center the mesh. Track the white ring on the nose.',
      'Multiply by Uᵀ. A dot product with each principal direction gives the new coordinates of a vertex.',
      'Multiply by L⁻¹ᐟ². Divide each component score by its standard deviation to give every axis variance 1.'];
    const extent = Math.max(...[centered, rotated, whitened].map(radius));
    const sizes = [
      covariance.map((row, j) => row[j]),
      principal.map(component => component.variance),
      moments(whitened).covariance.map((row, j) => row[j]),
    ];
    figures.forEach((figure, index) => {
      const stats = figure.querySelector('[data-whitening-stats]');
      stats.textContent = 'Variances ' + sizes[index].map(format).join(' / ');
      if (index === 2) stats.textContent += ' · scale factors ' + factors.map(format).join(' / ');
    });
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    let progress = 2, request, pause;

    function drawMesh(canvas, points, axes, names) {
      const context = clear(canvas);
      const project = projector(canvas, Number(view.value), extent * .86);
      const positions = points.map(project);
      const origin = project([0, 0, 0]);
      axes.forEach((axis, j) => {
        const start = project(axis.map(value => -.72 * extent * value));
        const end = project(axis.map(value => .91 * extent * value));
        line(context, start, end, palette[j] + '75', 1.3);
        label(context, names[j], end[0] + 4, end[1] - 4, palette[j]);
      });
      const polygons = mesh.faces.map(({ ids, color }) => {
        const vertices = ids.map(index => positions[index]);
        return { vertices, color,
          depth: vertices.reduce((sum, vertex) => sum + vertex[2], 0) / vertices.length };
      });
      polygons.sort((a, b) => a.depth - b.depth).forEach(({ vertices, color }) => {
        context.beginPath();
        vertices.forEach(([x, y], i) => i ? context.lineTo(x, y) : context.moveTo(x, y));
        context.closePath();
        context.fillStyle = color + '62';
        context.fill();
        context.strokeStyle = color;
        context.lineWidth = 1.15;
        context.stroke();
      });
      context.beginPath();
      context.arc(positions[mesh.tip][0], positions[mesh.tip][1], 6, 0, 2 * Math.PI);
      context.strokeStyle = '#fff';
      context.lineWidth = 2;
      context.stroke();
      context.fillStyle = '#c9dbeb';
      context.fillRect(origin[0] - 1, origin[1] - 1, 2, 2);
    }

    function render() {
      const pcAxes = [[1,0,0], [0,1,0], [0,0,1]];
      const intermediate = interpolateRotation(Math.min(1, progress));
      let scaled = intermediate;
      if (progress === 2) scaled = whitened;
      else if (progress > 1) {
        scaled = rotated.map(point => point.map((value, j) => value * (1 + (progress - 1) * (factors[j] - 1))));
      }
      drawMesh(canvases[0], centered, rotation, ['u₁','u₂','u₃']);
      drawMesh(canvases[1], intermediate, pcAxes, ['PC1','PC2','PC3']);
      drawMesh(canvases[2], scaled, pcAxes, ['PC1','PC2','PC3']);
      figures.forEach((figure, i) => figure.toggleAttribute('data-awaiting-stage', i > Math.ceil(progress)));
    }

    function cancel() {
      cancelAnimationFrame(request);
      window.clearTimeout(pause);
      demo.removeAttribute('aria-busy');
    }

    function show(stage, done) {
      cancel();
      const initial = progress;
      const started = performance.now();
      steps.value = stage;
      detail.textContent = captions[stage];
      demo.setAttribute('aria-busy', 'true');
      function draw(now) {
        const t = reducedMotion.matches ? 1 : Math.min(1, (now - started) / 930);
        progress = t === 1 ? stage : initial + (stage - initial) * (1 - (1 - t) ** 3);
        render();
        if (t < 1) request = requestAnimationFrame(draw);
        else {
          demo.removeAttribute('aria-busy');
          done?.();
        }
      }
      request = requestAnimationFrame(draw);
    }

    steps.addEventListener('change', () => show(Number(steps.value)));
    view.addEventListener('input', render);
    play.addEventListener('click', () => {
      cancel();
      progress = 0;
      render();
      show(1, () => { pause = window.setTimeout(() => show(2), 950); });
    });
    window.Reveal?.on('slidechanged', event => {
      if (event.previousSlide === demo.closest('section')) {
        cancel();
        progress = Number(steps.value);
        render();
      }
    });
    detail.textContent = captions[2];
    renderOnSlideEntry(demo, render);
  }

  for (const holder of document.querySelectorAll('[data-preprocess-aspect]')) {
    const toggle = holder.querySelector('[data-aspect-toggle]');
    toggle.addEventListener('click', () => {
      const equal = holder.dataset.preprocessAspect !== 'equal';
      holder.dataset.preprocessAspect = equal ? 'equal' : 'fit';
      toggle.setAttribute('aria-pressed', String(equal));
    });
  }
  document.querySelectorAll('[data-preprocessing-media]').forEach(mountMedia);
  document.querySelectorAll('[data-whitening-mesh]').forEach(mountWhiteningMesh);
})();
