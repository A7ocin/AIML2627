(function(){'use strict';const E=ClusterEngine,C=['#6ea8fe','#f4a261','#45d6c0','#ba8cff','#f0759b','#d5d96b','#d992ef','#8bccf0','#edc69b','#97dba9','#e7dfef','#e98252'],clone=o=>JSON.parse(JSON.stringify(o)),fmt=(v,n=3)=>v===null?'not defined':Number(v).toFixed(n),pct=v=>fmt(v*100,1)+'%',xy=t=>t.x.map((x,i)=>[x,t.y[i]]);
const select=(k,label,values,value)=>`<label>${label}<select aria-label="${label}" data-setting="${k}">${values.map(v=>`<option value="${v}" ${String(v)===String(value)?'selected':''}>${v}</option>`).join('')}</select></label>`,range=(k,label,min,max,step,value)=>`<label>${label}<input aria-label="${label}" data-setting="${k}" type="range" min="${min}" max="${max}" step="${step}" value="${value}"><output data-output="${k}">${value}</output></label>`,button=(k,t)=>`<button type="button" data-action="${k}">${t}</button>`,box=(l,t)=>`<div class="rg-box"><div class="rg-heading">${l}</div>${t}</div>`,metric=(l,v)=>box(l,`<div class="rg-metric">${v}</div>`),small=t=>`<p class="rg-small">${t}</p>`;
const modernDeck = document.body.hasAttribute('data-clustering-deck');
const squaredLabel = 'Squared Euclidean';
const scoreCache = new Map();

// A small fixed cloud makes both endpoint partitions possible to see at once.
const countPoints = [
  [-3.5,.3],[-3,.9],[-2.3,.35],[-2.7,-.3],
  [-.5,2.5],[.2,2.8],[.55,1.9],[-.25,1.75],
  [1.8,-.3],[2.45,.1],[3,-.25],[2.6,-.8],
];

function countView(model, layout) {
  const {k, fit} = model;
  const n = countPoints.length;
  layout.xaxis.range = [-4.7,4.2];
  layout.yaxis.range = [-1.7,3.55];
  const pointTrace = scatter(countPoints, fit.labels);
  pointTrace.marker.size = 13;
  pointTrace.customdata = fit.labels.map((label, i) => [i+1,label+1]);
  pointTrace.hovertemplate = 'Point %{customdata[0]}<br>Cluster %{customdata[1]}<br>(%{x:.2f}, %{y:.2f})<extra></extra>';
  const centerTrace = centers(fit.centers);
  centerTrace.hovertemplate = 'Centroid %{customdata}<br>(%{x:.2f}, %{y:.2f})<extra></extra>';
  if (k === n) {
    // Rings keep the observations visible when every centroid sits on its point.
    centerTrace.marker = {symbol:'circle-open',color:'#f1f4fa',size:23,line:{width:2.4}};
  }
  const explanation = k === 1
    ? 'One centroid summarizes all 12 points. Its position is their overall mean.'
    : k === n
      ? 'Every point is a cluster of its own. Its centroid lands on it and the distortion is zero.'
      : 'Each centroid summarizes its assigned points. Compare how tightly each group fits around its center.';
  const side = metric('Fitted clusters K',k) + metric('Distortion J',fmt(fit.inertia,2)) +
    box('What the fit shows',small(explanation)) +
    box('Run result',small(fit.converged
      ? 'Assignments stabilized after ' + fit.iterations + (fit.iterations === 1 ? ' update.' : ' updates.')
      : 'The run reached its iteration limit.'));
  return {traces:[pointTrace,centerTrace],side};
}

function datasetSilhouette(model, squared) {
 if (!squared || model.silhouette === null) return model.silhouette;
 if (!scoreCache.has(model.k)) {
  const total = Models.points.reduce((sum, _, i) => sum + E.silhouette(Models.points, model.labels, i, true).s, 0);
  scoreCache.set(model.k, total / Models.points.length);
 }
 return scoreCache.get(model.k);
}
function hierarchyOutlines(points, labels) {
  return [...new Set(labels)].map(label => {
    const group = points.filter((_, index) => labels[index] === label);
    const [x, y] = [0, 1].map(axis => group.reduce((sum, point) => sum + point[axis], 0) / group.length);
    const radius = Math.max(...group.map(([px, py]) => Math.hypot(px - x, py - y))) + .067;
    const color = C[label % C.length];
    return {type:'circle', xref:'x', yref:'y', layer:'below',
      x0:x-radius, x1:x+radius, y0:y-radius, y1:y+radius,
      fillcolor:color + '24', line:{color, width:group.length > 1 ? 2.5 : 1.3}};
  });
}

function layout(){return {paper_bgcolor:'rgba(0,0,0,0)',plot_bgcolor:'#0b0f17',font:{family:'Segoe UI, sans-serif',size:19,color:'#e8ecf4'},margin:{l:84,r:30,t:30,b:104},xaxis:{title:{text:'Feature 1',standoff:14},gridcolor:'#263148',zerolinecolor:'#59647a',nticks:5},yaxis:{title:{text:'Feature 2',standoff:14},gridcolor:'#263148',zerolinecolor:'#59647a',nticks:5,scaleanchor:'x',scaleratio:1},legend:{orientation:'h',x:0,y:-.23,font:{size:17}},dragmode:'zoom',hovermode:'closest'};}
function scatter(points,labels=null,name='Observations'){return {type:'scatter',mode:'markers',name,x:points.map(p=>p[0]),y:points.map(p=>p[1]),marker:{color:labels?labels.map(k=>C[k%C.length]):C[0],size:8,opacity:.8},customdata:points.map((_,i)=>i+1),hovertemplate:'Point %{customdata}<br>x = %{x:.3f}<br>y = %{y:.3f}<extra></extra>'};}
function centers(c){return {...scatter(c,null,'Centroids'),marker:{symbol:'x',color:c.map((_,k)=>C[k]),size:18,line:{width:3,color:'#edf2fa'}}};}
function selected(points,i){return {...scatter([points[i]],null,'Selected observation'),marker:{color:'rgba(0,0,0,0)',size:20,line:{color:'#ffffff',width:2}},hoverinfo:'skip',showlegend:false};}
const gmmContourLevels = [
  {radius: 1, dash: 'solid', width: 3},
  {radius: 2, dash: 'dash', width: 2.4},
  {radius: 3, dash: 'dot', width: 2},
].map(level => ({...level, mass: Math.round(100 * (1 - Math.exp(-(level.radius ** 2) / 2)))}));

function gmmAxisRanges() {
  const outerRadius = gmmContourLevels.at(-1).radius;
  return [0, 1].map(axis => {
    const bounds = Models.points.map(point => point[axis]);
    for (const {means, covariances} of Models.gmm) {
      means.forEach((mean, k) => {
        const halfWidth = outerRadius * Math.sqrt(covariances[k][axis][axis]);
        bounds.push(mean[axis] - halfWidth, mean[axis] + halfWidth);
      });
    }
    const padding = .25;
    return [Math.floor(Math.min(...bounds) - padding), Math.ceil(Math.max(...bounds) + padding)];
  });
}

function gmmContour(mean, covariance, component, {radius, dash, width, mass}) {
  const xx = covariance[0][0], xy = covariance[0][1], yy = covariance[1][1];
  const trace = xx + yy;
  const difference = Math.hypot(xx - yy, 2 * xy);
  const a = radius * Math.sqrt((trace + difference) / 2);
  const b = radius * Math.sqrt((trace - difference) / 2);
  const theta = .5 * Math.atan2(2 * xy, xx - yy);
  const cosTheta = Math.cos(theta), sinTheta = Math.sin(theta);
  const points = Array.from({length: 81}, (_, i) => {
    const t = 2 * Math.PI * i / 80;
    const x = a * Math.cos(t), y = b * Math.sin(t);
    return [mean[0] + x * cosTheta - y * sinTheta, mean[1] + x * sinTheta + y * cosTheta];
  });
  const name = 'Component ' + (component + 1);
  return {
    type: 'scatter', mode: 'lines', name, legendgroup: name, showlegend: radius === 1,
    x: points.map(point => point[0]), y: points.map(point => point[1]),
    line: {color: C[component], width, dash},
    hovertemplate: `${name}<br>Mahalanobis radius ${radius}<br>Encloses about ${mass}% of this Gaussian<extra></extra>`,
  };
}

class Widget{
 constructor(el){this.el=el;this.kind=el.dataset.kind;this.name=el.dataset.source;this.ready=Promise.resolve();this.cursor=0;this.lines=true;let controls='';
 this.canToggleAspect = ['two_gaussian_blobs', 'two_gaussian_blobs_panel'].includes(this.name);
 this.equalAspect = false;
 if(this.kind==='frames')controls=select('frame','Frame',[0,1,2,3,4],0)+button('step','Step')+button('play','Play')+button('reset','Reset');
 if(this.kind==='kmeans')controls=select('k','K',[2,3,4],3)+select('seed','Start',[0,7,19],7)+button('step','Step')+button('play','Play')+button('reset','Reset');
 if(this.kind==='cluster-count') {
  controls=range('k','Number of clusters K',1,countPoints.length,1,3)+button('fit','Run K-means')+
    button('one','One cluster')+button('each','One per point');
  this.fitCount(3);
 }
 if(this.kind==='selection')controls=select('k','K',[1,2,3,4,5,6,7,8,9,10],3)+select('view','View',['Partition','Distortion','Silhouette'],'Partition');
 if(this.kind==='silhouette')controls=select('k','K',[2,3,4,5,6,7,8,9,10],3)+select('point','Point',Models.points.map((_,i)=>i+1),1);
 if(modernDeck&&['selection','silhouette'].includes(this.kind)) {
  controls += select('distance','Dissimilarity',[squaredLabel,'Euclidean'],squaredLabel);
 }
 if(this.kind==='gmm')controls=range('iteration','EM iteration',0,40,1,0)+select('point','Point',Models.points.map((_,i)=>i+1),1)+button('step','Step')+button('play','Play')+button('reset','Reset');
 if(this.kind==='hierarchy')controls=select('linkage','Linkage',['single','complete','average','centroid'],'average')+range('merges','Merges',0,5,1,3);
 if(this.kind==='pca')controls=select('data','Data',['Rotated','Axis-aligned'],'Rotated')+range('angle','Angle °',-90,90,1,0)+button('best','Best PC')+button('lines','Hide projections');
 if(this.kind==='panel')controls=select('panel','Transform',['Original','Min–max','Standardized','Whitened'],'Original');
 if(this.canToggleAspect)controls+='<button type="button" class="preprocess-aspect-button" data-action="aspect" aria-pressed="false">Equal axis scale</button>';
 controls+=`<span class="end">${button('zoom','Zoom')}${button('pan','Pan')}${button('view','Reset view')}</span>`;
 const original=['source','frames','panel'].includes(this.kind);el.innerHTML=`<div class="rg-toolbar">${controls}</div><div class="rg-main"><div class="rg-graphic"><div class="rg-plot" role="img" aria-label="${el.closest('section').querySelector('h2').textContent}"></div></div><div class="rg-side" aria-live="polite"></div></div><div class="rg-bottom"><span>${original?'Dataset view':'Interactive experiment'}</span><span>Hover to inspect · drag to zoom</span></div>`;this.plot=el.querySelector('.rg-plot');this.side=el.querySelector('.rg-side');
 el.querySelectorAll('[data-setting]').forEach(s=>s.addEventListener(s.type==='range'?'input':'change',()=>{this.pause();if(['k','seed'].includes(s.dataset.setting))this.cursor=0;if(s.dataset.setting==='angle'||s.dataset.setting==='data')this.exact=null;
 if(this.kind==='cluster-count'){
  this.el.querySelector('[data-output="k"]').textContent=s.value;
  return;
 }
 this.render();}));el.querySelectorAll('[data-action]').forEach(b=>b.addEventListener('click',()=>this.action(b.dataset.action)));this.render();
 }
 fitCount(k) {
  this.countModel = {k, fit: E.fitClusterCount(countPoints, k)};
 }
 setting(k){return this.el.querySelector(`[data-setting="${k}"]`);}value(k){return this.setting(k).value;}num(k){return +this.value(k);}
 pause(){clearInterval(this.timer);this.timer=null;const b=this.el.querySelector('[data-action="play"]');if(b)b.textContent='Play';}
 advance(){if(this.kind==='kmeans')this.cursor=Math.min(this.cursor+1,this.trace.length-1);if(this.kind==='frames')this.setting('frame').value=Math.min(this.num('frame')+1,4);if(this.kind==='gmm')this.setting('iteration').value=Math.min(this.num('iteration')+1,40);}
 atEnd(){return this.kind==='kmeans'?this.cursor===this.trace.length-1:this.kind==='frames'?this.num('frame')===4:this.num('iteration')===40;}
 reset(){this.cursor=0;for(const key of ['frame','iteration'])if(this.setting(key))this.setting(key).value=0;}
 action(a){if(a==='view'){this.ready=this.ready.then(()=>{const d=clone(this.plot.data);Plotly.purge(this.plot);return Plotly.newPlot(this.plot,d,clone(this.baseLayout),this.config);});return;}if(a==='zoom'||a==='pan'){this.ready=this.ready.then(()=>Plotly.relayout(this.plot,{dragmode:a}));return;}
 if(a==='aspect'){
  this.equalAspect = !this.equalAspect;
  this.el.querySelector('[data-action="aspect"]').setAttribute('aria-pressed', String(this.equalAspect));
  this.render();
  return;
 }
 if(this.kind==='cluster-count' && ['fit','one','each'].includes(a)){
  const k = a==='one' ? 1 : a==='each' ? countPoints.length : this.num('k');
  this.setting('k').value = k;
  this.fitCount(k);
 }
 if(a==='reset'){this.pause();this.reset();}if(a==='step'){this.pause();this.advance();}
 if(a==='play'){if(this.timer){this.pause();return;}if(this.atEnd())this.reset();this.el.querySelector('[data-action="play"]').textContent='Pause';this.timer=setInterval(()=>{if(this.atEnd()){this.pause();return;}this.advance();this.render();},750);}
 if(a==='best'){const p=Models.pca[this.value('data')==='Rotated'?'gaussian_points_rot30':'gaussian_points'];this.exact=Math.atan2(p.components[0][1],p.components[0][0]);this.setting('angle').value=this.exact*180/Math.PI;}
 if(a==='lines'){this.lines=!this.lines;this.el.querySelector('[data-action="lines"]').textContent=this.lines?'Hide projections':'Show projections';}this.render();
 }
 render(){this.el.querySelectorAll('[data-output]').forEach(o=>o.textContent=this.value(o.dataset.output));let l=layout(),d=[],side='';
 if(this.kind==='source'||this.kind==='frames'||this.kind==='panel'){
  const raw=CourseData[this.name];this.raw=raw;d=clone(raw.data);
  if(this.kind==='frames'){const f=raw.frames[this.num('frame')];d=d.map((t,i)=>({...t,...clone(f.data[i]),marker:{...t.marker,...f.data[i].marker}}));side=metric('Iteration snapshot',`${this.num('frame')+1} / 5`)+box('Read the animation','<p>Points are colored by assignment; crosses mark the three supplied centers.</p>')+box('Read the sequence',small('Use the next lab to separate the two update operations.'));}
  if(this.kind==='panel'){const j=['Original','Min–max','Standardized','Whitened'].indexOf(this.value('panel'));d=d.slice(2*j,2*j+2).map((t,k)=>({...t,xaxis:'x',yaxis:'y',name:'Source group '+(k+1),showlegend:true}));const s=Models.panelStats[j];l.xaxis.title.text=j===3?'Whitened component 1':'Feature 1';l.yaxis.title.text=j===3?'Whitened component 2':'Feature 2';side=metric('Transform',this.value('panel'))+box('Sample covariance',`<p>[ ${fmt(s.covariance[0][0])} &nbsp; ${fmt(s.covariance[0][1])} ]<br>[ ${fmt(s.covariance[1][0])} &nbsp; ${fmt(s.covariance[1][1])} ]</p>`)+box('All points retained',small('600 observations in each view. All original coordinates retained.'+(j>=2?' Population variances are one; sample variances are about 1.002.':' Sample covariance is reported above.')));this.panelIndex=j;}
  d.forEach((t,i)=>{if(t.mode?.includes('markers'))t.marker={...t.marker,size:t.name==='centroids'?17:8,opacity:.85,color:Array.isArray(t.marker?.color)?t.marker.color.map(c=>({'#1f77b4':C[0],'#ff7f0e':C[1],'#2ca02c':C[2]}[c]||c)):C[i%3]};if(t.mode?.includes('lines'))t.line={...t.line,color:C[i%3],width:3};if(t.mode?.includes('text'))t.textfont={size:17,color:'#e8ecf4'};});
  if(this.name==='hc_dendogram'){l=this.treeLayout();d[6].textposition='bottom center';side=metric('Observations','6')+box('Read the height','<p>A branch’s height is the supplied between-cluster distance at that merge.</p>')+box('Linkage used',small('All five merge heights and six leaf labels are retained. The tree corresponds to average linkage.'));}
  else if(this.name==='elbow'){delete l.yaxis.scaleanchor;l.xaxis.title.text='Number of clusters K';l.yaxis.title.text='Distortion';d[0].name='Source highlight';d[0].marker={color:C[2],size:16};side=metric('Candidate counts','1–10')+box('Inspect the curve','<p>Hover over a value to read the supplied distortion.</p>')+box('Interpretation',small('The bend is a heuristic. Original fit settings are not supplied; the later comparison lab uses explicitly documented new fits.'));}
  else if(this.el.closest('#aligned-lab, #rotated-lab')){
    l.xaxis.title.text='X₁ · Length deviation (cm)';
    l.yaxis.title.text='X₂ · Width deviation (cm)';
    Object.assign(l.xaxis,{range:[-9,11],autorange:false,constrain:'domain'});
    Object.assign(l.yaxis,{range:[-6,6],autorange:false,constrain:'domain'});
    const covariance = Models.pca[this.name].covariance;
    const lengthVariance = metric('X₁ sample variance', `${fmt(covariance[0][0], 2)} cm²`);
    const widthVariance = metric('X₂ sample variance', `${fmt(covariance[1][1], 2)} cm²`);
    side = `<div class="rg-metrics">${lengthVariance}${widthVariance}</div>`
      + metric('Observations', d[0].x.length)
      + box('Read the axes', small('Each coordinate is a deviation from a typical parcel dimension. Both parcel plots use the same axis ranges so you can compare their shapes directly.'));
  }
  else if (this.kind === 'source' && this.name === 'two_gaussian_blobs') {
    l.xaxis.title.text = 'X₁';
    l.yaxis.title.text = 'X₂';
    delete l.yaxis.scaleanchor;
    Object.assign(l.xaxis, {range: [-19, 20], dtick: 5});
    Object.assign(l.yaxis, {range: [-3.6, 3.6], dtick: 1});
    l.showlegend = false;
    d.forEach(trace => {
      trace.marker = {...trace.marker, color: '#b8c5d5', size: 7, opacity: .48};
      trace.hovertemplate = 'X₁ %{x:.2f}<br>X₂ %{y:.2f}<extra></extra>';
    });
    const ranges = ['x', 'y'].map(axis => {
      const values = d.flatMap(trace => trace[axis]);
      return Math.max(...values) - Math.min(...values);
    });
    side = `<div class="rg-metrics">${metric('X₁ range', fmt(ranges[0], 2))}${metric('X₂ range', fmt(ranges[1], 2))}</div>`
      + box('Why it matters for K-NN', small('A large difference along X₁ counts more in Euclidean distance. Rescaling can change which point is closest.'))
      + metric('Original observations', d.reduce((count, trace) => count + trace.x.length, 0));
  }
  else if(this.kind==='source'){const n=d.reduce((s,t)=>s+(t.x?.length||0),0);side=metric('Observations',n)+box('Explore the data','<p>Hover for coordinates. Use Pan or drag a rectangle to zoom.</p>')+box('Representation',small('Original observations, displayed with equal axis units. Reset view restores the complete dataset.'));}
 }
 if(this.kind==='kmeans'){this.trace=Models.kmeans[`${this.num('k')}-${this.num('seed')}`];const s=this.trace[this.cursor];this.result=s;d=[scatter(Models.points,s.labels),centers(s.centers)];side=metric('Distortion J',fmt(s.inertia,2))+box('Current operation',`<p>${s.phase}</p>`)+box('Progress',`<p>Iteration ${s.iteration} · state ${this.cursor+1}/${this.trace.length}</p>`)+box('Stopping',small(this.atEnd()?'Assignments are stable after a mean update. This is a local endpoint.':'Assignment and mean updates appear separately. Colors refer to cluster indices.'));}
 if(this.kind==='cluster-count'){
  this.result=this.countModel.fit;
  const view=countView(this.countModel,l);
  d=view.traces;
  side=view.side;
 }
 if(this.kind==='selection'||this.kind==='silhouette'){const s=Models.selection[this.num('k')-1],squared=modernDeck&&this.value('distance')===squaredLabel,score=datasetSilhouette(s,squared);this.result=s;d=[scatter(Models.points,s.labels),centers(s.centers)];if(this.kind==='selection'){side=metric('Distortion J',fmt(s.inertia,2))+metric('Mean silhouette',score===null?'Not defined':fmt(score))+box('Fitting protocol',small('30 initializations per K; best fitted distortion retained. All models use the same 240 raw points. K=1 has no silhouette.'));if(this.value('view')!=='Partition'){const sil=this.value('view')==='Silhouette',models=Models.selection.filter(m=>!sil||m.k>1);d=[{type:'scatter',mode:'lines+markers',name:sil?'Mean silhouette':'Distortion',x:models.map(m=>m.k),y:models.map(m=>sil?datasetSilhouette(m,squared):m.inertia),line:{color:C[0],width:3},marker:{size:9}}];if(!sil||s.k>1)d.push({type:'scatter',mode:'markers',showlegend:false,x:[s.k],y:[sil?score:s.inertia],marker:{size:16,color:C[2]}});delete l.yaxis.scaleanchor;l.xaxis.title.text='Number of clusters K';l.yaxis.title.text=sil?'Mean silhouette':'Distortion';}}
  else {const i=this.num('point')-1,r=E.silhouette(Models.points,s.labels,i,squared);this.result=r;d.push(selected(Models.points,i));side=metric('Point silhouette',fmt(r.s))+box('Average distances',`<p>a(i) = ${fmt(r.a)}<br>b(i) = ${fmt(r.b)}</p>`)+box('Membership',`<p>Own group: ${s.labels[i]+1}<br>Nearest other: ${r.neighbor+1}</p>`)+box('Distance convention',small((squared?'Squared':'Ordinary')+' Euclidean dissimilarity. The own-group average excludes the selected point.'));}}
 if (this.kind === 'gmm') {
  // Fit the frame to the observations and every contour across all iterations.
  this.gmmRanges ??= gmmAxisRanges();
  [l.xaxis, l.yaxis].forEach((axis, i) => {
    Object.assign(axis, {range: [...this.gmmRanges[i]], autorange: false, constrain: 'domain'});
  });
  l.uirevision = 'gmm-axis-ranges';
  l.legend.x = .5;
  l.legend.xanchor = 'center';
  const model = Models.gmm[this.num('iteration')];
  const selectedIndex = this.num('point') - 1;
  const responsibilities = E.responsibility(model, Models.points[selectedIndex]);
  this.result = {model, responsibilities};
  const labels = model.responsibilities.map(row => row.indexOf(Math.max(...row)));
  const contours = model.means.flatMap((mean, k) =>
    gmmContourLevels.map(level => gmmContour(mean, model.covariances[k], k, level)));
  d = [scatter(Models.points, labels), ...contours, selected(Models.points, selectedIndex)];
  const probabilities = responsibilities.map((value, k) =>
    `<div class="prob-row"><span style="color:${C[k]}">Component ${k + 1}</span><strong>${pct(value)}</strong></div>`).join('');
  const contourKey = gmmContourLevels.map(level =>
    `<span><i class="gmm-contour-${level.dash}" aria-hidden="true"></i>${level.mass}%</span>`).join('');
  side = metric('Log likelihood', fmt(model.logLikelihood, 2)) +
    box('Selected point probabilities', probabilities) +
    box('Mixture weights', `<p>${model.weights.map(pct).join(' · ')}</p>`) +
    box('Read the contours', small('Share of each Gaussian inside each line') +
      `<div class="gmm-contour-key" aria-label="Solid: 39%, dashed: 86%, dotted: 99%">${contourKey}</div>` +
      small('Point color shows its most probable component.'));
 }
 if(this.kind==='hierarchy'){const h=Models.hierarchy[this.value('linkage')],m=this.num('merges'),labels=E.partition(h.merges,6,m);this.result={labels,clusters:6-m};l=this.treeLayout();l.xaxis.range=[-.32,1.49];l.yaxis.range=[-.39,1.49];l.shapes=hierarchyOutlines(Models.hierarchyPoints,labels);d=[{...scatter(Models.hierarchyPoints,labels),mode:'markers+text',text:Models.hierarchyPoints.map((_,i)=>'P'+i),textposition:'top center',textfont:{size:17},showlegend:false}];const xpos={};h.leafOrder.forEach((v,i)=>xpos[v]=5+10*i);const heights={};for(let j=0;j<6;j++)heights[j]=0;h.merges.forEach(([a,b,height],i)=>{d.push({type:'scatter',mode:'lines',x:[xpos[a],xpos[a],xpos[b],xpos[b]],y:[heights[a],height,height,heights[b]],xaxis:'x2',yaxis:'y2',showlegend:false,line:{color:i<m?C[2]:'#65718a',width:i<m?4:2},hovertemplate:'Merge height: %{y:.4f}<extra></extra>'});xpos[6+i]=(xpos[a]+xpos[b])/2;heights[6+i]=height;});d.push({type:'scatter',mode:'text',x:h.leafOrder.map(v=>xpos[v]),y:h.leafOrder.map(()=>-.10),text:h.leafOrder.map(v=>'P'+v),textfont:{size:17,color:'#e8ecf4'},xaxis:'x2',yaxis:'y2',showlegend:false,hoverinfo:'skip'});l.yaxis2.range=[-.16,Math.max(...h.merges.map(r=>r[2]))*1.15];const below=m?h.merges[m-1][2]:0,above=m<5?h.merges[m][2]:below*1.15;if(above>below+1e-10){const cut=(below+above)/2;l.shapes.push({type:'line',xref:'x2',yref:'y2',x0:0,x1:60,y0:cut,y1:cut,line:{color:C[1],width:2,dash:'dash'}});}side=metric('Clusters remaining',6-m)+metric('Last merge height',m?fmt(h.merges[m-1][2],4):'No merges')+box('Read both views',small('Colored outlines show the current clusters on the left. Bright branches on the right show completed merges. The dashed cut appears between distinct merge heights.'));}
 if(this.kind==='pca'){const p=Models.pca[this.value('data')==='Rotated'?'gaussian_points_rot30':'gaussian_points'],angle=this.exact??this.num('angle')*Math.PI/180,r=E.projection(p.points,angle);this.result=r;if(this.exact!==null&&this.exact!==undefined)this.el.querySelector('[data-output="angle"]').textContent=fmt(angle*180/Math.PI,2);d=[scatter(p.points,null,'Original points')];if(this.lines){const x=[],y=[];p.points.forEach((p,i)=>{x.push(p[0],r.projected[i][0],null);y.push(p[1],r.projected[i][1],null);});d.unshift({type:'scatter',mode:'lines',x,y,showlegend:false,hoverinfo:'skip',line:{color:'rgba(186,140,255,.23)',width:1}});d.push({...scatter(r.projected,null,'Projections'),marker:{color:C[1],size:5,opacity:.65}});}const len=Math.max(...r.scores.map(Math.abs))*1.05;d.push({type:'scatter',mode:'lines',name:'Projection axis',x:[r.mean[0]-len*r.u[0],r.mean[0]+len*r.u[0]],y:[r.mean[1]-len*r.u[1],r.mean[1]+len*r.u[1]],line:{color:C[2],width:3}});side=metric('Projected variance',fmt(r.variance))+metric('Largest projected variance',fmt(p.eigenvalues[0]))+box('Compare directions',small('Look for the direction with the largest projected variance. Reversing the arrow keeps the same projection line.'));}
 if (this.canToggleAspect) {
   if (this.equalAspect) l.yaxis.scaleanchor = 'x';
   else l.yaxis.scaleanchor = false;
 }
 const b=this.el.querySelector('[data-action="step"]');if(b)b.disabled=this.atEnd();this.side.innerHTML=side;this.baseLayout=clone(l);this.config={responsive:false,displayModeBar:false,scrollZoom:false,displaylogo:false,showTips:false};this.ready=this.ready.then(()=>Plotly.react(this.plot,d,l,this.config));return this.ready;
 }
 treeLayout(){const l=layout();delete l.yaxis.scaleanchor;l.showlegend=false;l.xaxis.domain=[0,.4];l.yaxis.domain=[0,1];l.xaxis.range=[-.15,1.35];l.yaxis.range=[-.2,1.35];l.xaxis.nticks=4;l.yaxis.nticks=4;l.xaxis2={...clone(l.xaxis),domain:[.59,1],anchor:'y2',range:[0,60],showticklabels:false,title:{text:'Leaves',standoff:15}};l.yaxis2={...clone(l.yaxis),anchor:'x2',range:[-.16,1.45],title:{text:'Merge distance',standoff:12},side:'right'};l.margin.r=90;return l;}
}
const instances=[];window.C2Widgets={instances,mount(){document.querySelectorAll('.rg-widget').forEach(el=>instances.push(new Widget(el)));return Promise.all(instances.map(w=>w.ready));},pause(){instances.forEach(w=>w.pause());},resize(){for(const w of instances)if(w.el.closest('section').classList.contains('present'))w.ready=w.ready.then(()=>Plotly.Plots.resize(w.plot));}};
})();
