// Dry-run build_byelyk_sample.jsx in Node against a minimal mock of the After Effects DOM.
// Catches runtime errors (typos, wrong call order, bad CSV parsing) and prints the built timeline.
// usage: node tools/test_jsx_mock.js MEDIA_ROOT [PLAN_FILE]
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.resolve(__dirname, '..');
const MEDIA = process.argv[2], PLAN = process.argv[3] || 'edit_plan.csv';
const OUT = fs.mkdtempSync('/tmp/jsxmock-');

class File {
  constructor(p) { this.fsName = path.resolve(String(p)); this.encoding = 'UTF-8'; this._buf = ''; }
  get exists() { return fs.existsSync(this.fsName); }
  get parent() { return new Folder(path.dirname(this.fsName)); }
  get name() { return path.basename(this.fsName); }
  open(m) { this._m = m; this._buf = m === 'r' ? fs.readFileSync(this.fsName, 'utf8') : ''; return true; }
  read() { return this._buf; } write(s) { this._buf += s; }
  close() { if (this._m === 'w') fs.writeFileSync(this.fsName, this._buf); }
}
class Folder { constructor(p) { this.fsName = path.resolve(String(p)); } get exists() { return fs.existsSync(this.fsName); } }

const PVT = { OneD: 1, TwoD: 2, ThreeD: 3, TwoD_SPATIAL: 4, ThreeD_SPATIAL: 5, TEXT_DOCUMENT: 6 };
class Prop {
  constructor(name, type, val) { this.name = name; this.propertyValueType = type; this.value = val; this.keys = []; this.expression = ''; this.children = {}; }
  property(n) { if (!this.children[n]) this.children[n] = makeProp(n); return this.children[n]; }
  addProperty(n) { const p = new Prop(n, 0, null); this.children[n + Object.keys(this.children).length] = p; return p; }
  setValue(v) { this.value = v; }
  setValueAtTime(t, v) { this.keys.push([t, v]); this.keys.sort((a, b) => a[0] - b[0]); }
  get numKeys() { return this.keys.length; }
  setTemporalEaseAtKey(k, ei, eo) {
    const want = this.propertyValueType === PVT.TwoD ? 2 : this.propertyValueType === PVT.ThreeD ? 3 : 1;
    if (ei.length !== want || eo.length !== want) throw new Error(`ease dims ${ei.length} != ${want} on ${this.name}`);
    if (k < 1 || k > this.keys.length) throw new Error('bad key index');
  }
  setInterpolationTypeAtKey() {}
}
function makeProp(n) {
  const map = { 'ADBE Position': [PVT.TwoD_SPATIAL, [0, 0]], 'ADBE Scale': [PVT.ThreeD, [100, 100]], 'ADBE Opacity': [PVT.OneD, 100],
    'ADBE Audio Levels': [PVT.TwoD, [0, 0]], 'ADBE Text Document': [PVT.TEXT_DOCUMENT, null] };
  const [t, v] = map[n] || [0, null]; const p = new Prop(n, t, v);
  if (n === 'ADBE Text Document') {
    const store = { font: 'ArialMT' }; let fontInstalled = false;
    Object.defineProperty(p, 'value', { get: () => Object.assign({ resetCharStyle() {} }, store), set: () => {} });
    p.setValue = (td) => { Object.assign(store, td); if (td.font && td.font !== 'CormorantGaramond-Medium' && td.font !== 'ArialMT') store.font = 'ArialMT'; };
  }
  return p;
}
let uid = 0;
class Layer {
  constructor(comp, src, name) { this.comp = comp; this.source = src; this.name = name || (src && src.name) || 'Layer'; this.id = ++uid;
    this.startTime = 0; this.inPoint = 0; this.outPoint = comp.duration; this.enabled = true; this.audioEnabled = true; this.props = new Prop('root'); this.comment = ''; }
  property(n) { return this.props.property(n); }
  duplicate() { const l = new Layer(this.comp, this.source, this.name); Object.assign(l, { startTime: this.startTime, inPoint: this.inPoint, outPoint: this.outPoint, id: ++uid, props: new Prop('root') }); this.comp._layers.unshift(l); return l; }
  moveToBeginning() { const a = this.comp._layers; a.splice(a.indexOf(this), 1); a.unshift(this); }
  moveBefore(o) { const a = this.comp._layers; a.splice(a.indexOf(this), 1); a.splice(a.indexOf(o), 0, this); }
}
class Item { constructor(name) { this.name = name; this.parentFolder = null; } }
class FootageItem extends Item {}
class CompItem extends Item {
  constructor(n, w, h, pa, d, f) { super(n); Object.assign(this, { width: w, height: h, duration: d, frameRate: f, frameDuration: 1 / f, _layers: [] });
    this.markerProperty = new Prop('markers'); const self = this;
    this.layers = {
      add(src) { const l = new Layer(self, src); self._layers.unshift(l); return l; },
      addSolid(c, n, w, h) { const s = new FootageItem(n); s.width = w; s.height = h; const l = new Layer(self, s, n); self._layers.unshift(l); return l; },
      addText(t) { const l = new Layer(self, null, 'TEXT:' + t); self._layers.unshift(l); return l; } };
  }
  openInViewer() {}
}
const items = [];
const project = {
  items: { addFolder(n) { const f = new Item(n); items.push(f); return f; },
           addComp(...a) { const c = new CompItem(...a); items.push(c); return c; } },
  importFile(io) {
    const fn = io.file.name; const f = new FootageItem(fn); f.width = 3840; f.height = 2160; f.frameRate = 24000 / 1001; f.duration = 10;
    f.mainSource = {}; f.footageMissing = !io.file.exists; items.push(f); return f; },
  get numItems() { return items.length; }, item(i) { return items[i - 1]; },
  save(f) { if (f) fs.writeFileSync(f.fsName, 'mock aep'); },
  renderQueue: { items: { add(c) { return { outputModule() { return { templates: ['H.264 - Match Render Settings - 15 Mbps'], applyTemplate() {}, file: null }; } }; } },
                 render() {}, queueInAME() {} },
};
const app = { project, newProject() {}, beginUndoGroup() {}, endUndoGroup() {}, open() {} };

let src = fs.readFileSync(path.join(ROOT, 'build_byelyk_sample.jsx'), 'utf8');
src = src.replace('MEDIA_ROOT:   "[SET PATH]"', `MEDIA_ROOT: ${JSON.stringify(MEDIA)}`)
         .replace('PROJECT_DIR:  ""', `PROJECT_DIR: ${JSON.stringify(OUT)}`)
         .replace('PLAN_FILE:    "edit_plan.csv"', `PLAN_FILE: ${JSON.stringify(path.resolve(ROOT, PLAN))}`);
// LUTs are resolved relative to PROJECT_DIR; mirror them into the temp project dir
fs.mkdirSync(path.join(OUT, 'luts'));
for (const f of fs.readdirSync(path.join(ROOT, 'luts'))) fs.copyFileSync(path.join(ROOT, 'luts', f), path.join(OUT, 'luts', f));

const ctx = { $: { fileName: path.join(ROOT, 'build_byelyk_sample.jsx') }, File, Folder, app, alert: (m) => console.log('[alert]', m),
  ImportOptions: function (f) { this.file = f; }, KeyframeEase: function (s, i) { this.speed = s; this.influence = i; },
  MarkerValue: function (c) { this.comment = c; }, PropertyValueType: PVT, KeyframeInterpolationType: { LINEAR: 1 },
  ParagraphJustification: { CENTER_JUSTIFY: 1 }, FootageItem, Date };
vm.createContext(ctx); vm.runInContext(src, ctx, { filename: 'build_byelyk_sample.jsx' });

const FPS = 24000 / 1001, F = (t) => Math.round(t * FPS);
for (const c of items.filter((i) => i instanceof CompItem)) {
  console.log(`\n== ${c.name}  (${c.width}x${c.height} @ ${c.frameRate.toFixed(3)}, ${F(c.duration)} f)`);
  c._layers.forEach((l, i) => console.log(`  ${String(i + 1).padStart(2)} ${l.enabled ? ' ' : 'x'}${l.audioEnabled ? 'A' : ' '} ${l.name.padEnd(34)} [${F(l.inPoint)},${F(l.outPoint)}) src0=${F(l.inPoint - l.startTime)}`));
}
console.log('\n' + fs.readFileSync(path.join(OUT, 'build_report.txt'), 'utf8'));
