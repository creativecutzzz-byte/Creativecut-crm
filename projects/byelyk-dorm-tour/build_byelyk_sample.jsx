/*  build_byelyk_sample.jsx  —  Creative Cut / BYELYK dorm-tour opening (36 s, 16:9)
 *
 *  Builds the sample from scratch, driven entirely by edit_plan.csv (same folder as this script).
 *  File > Scripts > Run Script File...  (AE 2022+ recommended; ES3 ExtendScript, no external deps)
 *
 *  What it does
 *    1. Validates MEDIA_ROOT, the plan, LUTs and (optional) music; lists every missing asset.
 *    2. Imports each clip once, into bins: 01_FOOTAGE / 02_AUDIO / 03_GRADE.
 *    3. PICTURE_graded precomp: V1 shots at frame-exact in/out + grade adjustment layers.
 *       Main comp: ROTO dup, TITLE (native text), PICTURE_graded, DLG / ROOM / MUSIC tracks.
 *    4. Markers: HOOK, REVEAL, DESK BEAT, PAYOFF (+ downbeat markers if a .beats.csv exists).
 *    5. Rows that are PENDING (no verified source in/out yet) become red labelled slates, so the
 *       timeline is complete and nothing is guessed.
 *    6. Saves BYELYK_DormTour_Sample.aep, reopens it, checks links, queues/renders the review MP4.
 *
 *  Frame rules: whole comp frames, out-points exclusive, comp fps = 24000/1001 (source rate).
 */

(function () {
    // ------------------------------------------------------------------ CONFIG
    var CONFIG = {
        MEDIA_ROOT:   "[SET PATH]",              // folder holding C7748.MP4 ... C8259.MP4
        MUSIC_FILE:   "",                         // cleared instrumental chosen by client (wav/mp3); "" = none yet
        PROJECT_DIR:  "",                         // "" = folder of this script
        PLAN_FILE:    "edit_plan.csv",            // relative to PROJECT_DIR (use edit_plan.snapped.csv after beat_sync.py)
        BEATS_FILE:   "edit_plan.snapped.beats.csv",
        COMP_NAME:    "BYELYK_DormTour_Sample",
        WIDTH: 1920, HEIGHT: 1080,                // 4K sources at 50% -> 2x reframe headroom
        FPS: 24000 / 1001,
        DURATION_FRAMES: 864,                     // 36.036 s
        // Title look: match BYELYK's existing title font when confirmed; this is the fallback.
        TITLE_TEXT: "DORM TOUR",
        SUB_TEXT:   "UNIVERSITY OF HOUSTON",      // "" to drop the sub line
        FONT:       "CormorantGaramond-Medium",   // PostScript name (font file in ./fonts)
        SUB_FONT:   "CormorantGaramond-Medium",
        TITLE_SIZE: 118, TITLE_TRACKING: 420,
        SUB_SIZE: 30, SUB_TRACKING: 600,
        TITLE_COLOR: [0.96, 0.95, 0.92],
        TITLE_Y: 540,                             // centre; move up/down if it covers Kyle
        RENDER_NOW: true,                         // false = only add to render queue
        NEW_PROJECT: true
    };

    var LOG = [], MISSING = [], WARN = [];
    function log(s) { LOG.push(s); }
    function warn(s) { WARN.push(s); LOG.push("WARNING: " + s); }

    // ------------------------------------------------------------------ PATHS
    var scriptFolder = (new File($.fileName)).parent;
    var projDir = CONFIG.PROJECT_DIR ? new Folder(CONFIG.PROJECT_DIR) : scriptFolder;
    function rel(p) { return (p.charAt(0) === "/" || p.indexOf(":") === 1) ? new File(p) : new File(projDir.fsName + "/" + p); }

    if (CONFIG.MEDIA_ROOT.indexOf("[SET") === 0) {
        alert("Set CONFIG.MEDIA_ROOT at the top of build_byelyk_sample.jsx to the folder with the C77xx / C8259 MP4s.");
        return;
    }
    var mediaRoot = new Folder(CONFIG.MEDIA_ROOT);
    if (!mediaRoot.exists) { alert("MEDIA_ROOT not found:\n" + mediaRoot.fsName); return; }
    var planFile = rel(CONFIG.PLAN_FILE);
    if (!planFile.exists) { alert("Edit plan not found:\n" + planFile.fsName); return; }

    // ------------------------------------------------------------------ CSV
    function parseCSV(text) {
        var rows = [], row = [], f = "", q = false, i, c;
        text = text.replace(/\r\n?/g, "\n");
        for (i = 0; i < text.length; i++) {
            c = text.charAt(i);
            if (q) {
                if (c === '"') { if (text.charAt(i + 1) === '"') { f += '"'; i++; } else q = false; }
                else f += c;
            } else if (c === '"') q = true;
            else if (c === ",") { row.push(f); f = ""; }
            else if (c === "\n") { row.push(f); rows.push(row); row = []; f = ""; }
            else f += c;
        }
        if (f !== "" || row.length) { row.push(f); rows.push(row); }
        var head = rows[0], out = [], r, o, k;
        for (r = 1; r < rows.length; r++) {
            if (rows[r].length < 2) continue;
            o = {};
            for (k = 0; k < head.length; k++) o[head[k]] = rows[r][k] === undefined ? "" : rows[r][k];
            out.push(o);
        }
        return out;
    }
    function readText(file) { file.encoding = "UTF-8"; file.open("r"); var t = file.read(); file.close(); return t; }
    function nums(s) { var a = s.split(","), o = [], i; for (i = 0; i < a.length; i++) if (a[i] !== "") o.push(parseFloat(a[i])); return o; }

    var plan = parseCSV(readText(planFile));
    log("Plan: " + planFile.fsName + " (" + plan.length + " rows)");

    // ------------------------------------------------------------------ VALIDATE
    var footageNeeded = {}, i, r;
    for (i = 0; i < plan.length; i++) {
        r = plan[i];
        if (r.source_file && /\.mp4$/i.test(r.source_file)) footageNeeded[r.source_file] = true;
    }
    var mediaFiles = {};
    for (var fn in footageNeeded) {
        var mf = new File(mediaRoot.fsName + "/" + fn);
        if (!mf.exists) mf = new File(mediaRoot.fsName + "/" + fn.toLowerCase());
        if (mf.exists) mediaFiles[fn] = mf; else MISSING.push(fn + "  (expected in " + mediaRoot.fsName + ")");
    }
    var lut709 = rel("luts/SLog3SGamut3Cine_to_Rec709_33.cube"), lutLook = rel("luts/BYELYK_Look_33.cube");
    if (!lut709.exists) MISSING.push(lut709.fsName);
    if (!lutLook.exists) MISSING.push(lutLook.fsName);
    var musicFile = CONFIG.MUSIC_FILE ? new File(CONFIG.MUSIC_FILE) : null;
    if (musicFile && !musicFile.exists) { MISSING.push("music: " + musicFile.fsName); musicFile = null; }
    if (!musicFile) warn("No music file set; MUSIC_bed is a labelled placeholder (client is supplying options).");

    // ------------------------------------------------------------------ PROJECT
    app.beginUndoGroup("Build BYELYK sample");
    if (CONFIG.NEW_PROJECT) { app.newProject(); }
    var proj = app.project;
    try { proj.bitsPerChannel = 16; } catch (e) {}
    function bin(name) { return proj.items.addFolder(name); }
    var binFoot = bin("01_FOOTAGE"), binAud = bin("02_AUDIO"), binComp = bin("00_COMPS"), binSolid = bin("04_SOLIDS_PLACEHOLDERS");

    var items = {};
    for (fn in mediaFiles) {
        var io = new ImportOptions(mediaFiles[fn]);
        var it = proj.importFile(io);
        it.parentFolder = binFoot;
        if (Math.abs(it.frameRate - CONFIG.FPS) > 0.001) warn(fn + " frame rate " + it.frameRate + " differs from comp; conforming.");
        try { it.mainSource.conformFrameRate = CONFIG.FPS; } catch (e2) {}
        items[fn] = it;
        log("Imported " + fn + "  " + it.width + "x" + it.height + "  " + it.frameRate.toFixed(3) + " fps  " + it.duration.toFixed(3) + " s");
    }
    var musicItem = null;
    if (musicFile) { musicItem = proj.importFile(new ImportOptions(musicFile)); musicItem.parentFolder = binAud; }

    var FD = 1 / CONFIG.FPS, DUR = CONFIG.DURATION_FRAMES * FD;
    function T(f) { return f * FD; }
    var main = proj.items.addComp(CONFIG.COMP_NAME, CONFIG.WIDTH, CONFIG.HEIGHT, 1, DUR, CONFIG.FPS);
    var pic  = proj.items.addComp("PICTURE_graded", CONFIG.WIDTH, CONFIG.HEIGHT, 1, DUR, CONFIG.FPS);
    main.parentFolder = binComp; pic.parentFolder = binComp;
    main.bgColor = [0, 0, 0]; pic.bgColor = [0, 0, 0];

    // ------------------------------------------------------------------ HELPERS
    function trim(L, cin, cout, srcIn) {
        L.startTime = T(cin - (srcIn || 0));
        L.inPoint = T(cin); L.outPoint = T(cout);
    }
    function fitScale(L, item) { var s = 100 * CONFIG.WIDTH / item.width; L.property("ADBE Transform Group").property("ADBE Scale").setValue([s, s]); }
    function dims(p) {
        var t = p.propertyValueType;
        if (t === PropertyValueType.TwoD) return 2;
        if (t === PropertyValueType.ThreeD) return 3;
        return 1;     // OneD and spatial types take a single ease
    }
    function applyEase(p, mode) {
        var n = p.numKeys, k, d = dims(p), ein, eout, j;
        for (k = 1; k <= n; k++) {
            if (mode === "linear") { p.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR); continue; }
            var infIn = 33, infOut = 33;
            if (mode === "easeOut")   { infIn = (k > 1) ? 85 : 33; infOut = (k === 1) ? 10 : 33; }
            if (mode === "easeIn")    { infOut = (k < n) ? 85 : 33; infIn = 33; }
            if (mode === "easeInOut") { infIn = 75; infOut = 75; }
            ein = []; eout = [];
            for (j = 0; j < d; j++) { ein.push(new KeyframeEase(0, infIn)); eout.push(new KeyframeEase(0, infOut)); }
            p.setTemporalEaseAtKey(k, ein, eout);
        }
    }
    function keyframe(p, frames, values, ease, base) {
        for (var k = 0; k < frames.length; k++) {
            var v = values[k];
            if (base !== undefined) v = base(v);
            p.setValueAtTime(T(frames[k]), v);
        }
        applyEase(p, ease || "linear");
    }
    function placeholder(comp, r, why, hidden) {
        var cin = parseInt(r.comp_in, 10), cout = parseInt(r.comp_out, 10);
        var s = comp.layers.addSolid([0.32, 0.06, 0.06], "PENDING " + r.id + " " + r.layer_name, CONFIG.WIDTH, CONFIG.HEIGHT, 1, DUR);
        s.source.parentFolder = binSolid; s.label = 1; trim(s, cin, cout, 0);
        var t = comp.layers.addText(r.layer_name + "\n" + (r.source_file || "") + "\n" + r.cue);
        var tp = t.property("ADBE Text Properties").property("ADBE Text Document"), td = tp.value;
        td.fontSize = 34; td.fillColor = [1, 1, 1]; td.applyFill = true;
        td.justification = ParagraphJustification.CENTER_JUSTIFY; tp.setValue(td);
        t.name = "PENDING_NOTE " + r.id; t.label = 1; trim(t, cin, cout, 0);
        t.property("ADBE Transform Group").property("ADBE Position").setValue([CONFIG.WIDTH / 2, CONFIG.HEIGHT / 2]);
        t.comment = s.comment = why;
        if (hidden) { s.enabled = false; t.enabled = false; s.shy = true; t.shy = true; }
        log("Placeholder " + r.id + " [" + cin + "," + cout + ")  - " + why);
        return s;
    }
    function hasSource(r) { return r.status === "VERIFIED" && r.source_in_frame !== "" && items[r.source_file]; }

    // ------------------------------------------------------------------ BUILD ORDER
    // AE adds new layers on top, so build bottom-up.
    var byType = function (t, track) { var o = [], k; for (k = 0; k < plan.length; k++) if (plan[k].type === t && (!track || plan[k].track === track)) o.push(plan[k]); return o; };
    var anims = byType("anim");
    function animsFor(name) { var o = [], k; for (k = 0; k < anims.length; k++) if (anims[k].layer_name === name) o.push(anims[k]); return o; }

    // --- PICTURE_graded: V1 shots (reverse so first shot ends up lowest; order is cosmetic) ---
    var v1 = byType("video", "V1");
    for (i = v1.length - 1; i >= 0; i--) {
        r = v1[i];
        var cin = parseInt(r.comp_in, 10), cout = parseInt(r.comp_out, 10), L;
        if (hasSource(r)) {
            L = pic.layers.add(items[r.source_file]);
            trim(L, cin, cout, parseInt(r.source_in_frame, 10));
            fitScale(L, items[r.source_file]);
            L.audioEnabled = false; L.name = r.layer_name;
            L.comment = r.cue + " | src " + r.source_in_tc + "-" + r.source_out_tc + " (out exclusive)";
            log("V1 " + r.id + " " + r.layer_name + " [" + cin + "," + cout + ") <- " + r.source_file + " f" + r.source_in_frame);
        } else {
            placeholder(pic, r, items[r.source_file] ? "Footage present; source in/out not yet verified from transcript" : "Footage missing on disk");
        }
    }
    // grade on top of the picture comp
    var grades = byType("grade");
    for (i = 0; i < grades.length; i++) {
        r = grades[i];
        var adj = pic.layers.addSolid([1, 1, 1], r.layer_name, CONFIG.WIDTH, CONFIG.HEIGHT, 1, DUR);
        adj.adjustmentLayer = true; adj.source.parentFolder = binSolid; adj.label = 5;
        adj.comment = r.cue + "  LUT: " + rel(r.source_file).fsName;
        var fx = null;
        try { fx = adj.property("ADBE Effect Parade").addProperty("ADBE Lumetri"); } catch (e3) {}
        if (!fx) { try { fx = adj.property("ADBE Effect Parade").addProperty("ADBE Apply Color LUT2"); } catch (e4) {} }
        warn("Grade layer '" + r.layer_name + "': load " + rel(r.source_file).fsName + (r.id === "C01" ? " as Lumetri > Basic Correction > Input LUT" : " as Lumetri > Creative > Look") + " (AE does not expose LUT paths to scripts).");
    }

    // --- MAIN: audio tracks (bottom) ---
    function audioLayer(r) {
        var cin = parseInt(r.comp_in, 10), cout = parseInt(r.comp_out, 10), L;
        var isMusic = r.track.indexOf("music") >= 0;
        var src = isMusic ? musicItem : (hasSource(r) ? items[r.source_file] : null);
        if (!src) { placeholder(main, r, isMusic ? "Music not chosen yet" : "Dialogue edit pending transcript of " + r.source_file, true); return null; }
        L = main.layers.add(src);
        trim(L, cin, cout, isMusic ? 0 : parseInt(r.source_in_frame, 10));
        try { L.enabled = false; } catch (e5) {}   // audio-only use of an A/V clip
        L.audioEnabled = true; L.name = r.layer_name; L.label = isMusic ? 11 : 13;
        var lv = L.property("ADBE Audio Group").property("ADBE Audio Levels");
        if (r.anim_property === "Audio Levels" && r.kf_frames) {
            var vals = nums(r.kf_values);
            keyframe(lv, nums(r.kf_frames), vals, r.easing, function (v) { return [v, v]; });
        } else if (r.level_db !== "") lv.setValue([parseFloat(r.level_db), parseFloat(r.level_db)]);
        L.comment = r.cue + " | overlap: " + r.audio_overlap;
        log("AUDIO " + r.id + " " + r.layer_name + " [" + cin + "," + cout + ")");
        return L;
    }
    var aud = byType("audio"), musicLayer = null;
    for (i = aud.length - 1; i >= 0; i--) { var al = audioLayer(aud[i]); if (aud[i].track.indexOf("music") >= 0) musicLayer = al; }

    // --- MAIN: picture precomp ---
    var picLayer = main.layers.add(pic); picLayer.name = "PICTURE_graded";

    // --- MAIN: title (native, editable) ---
    var texts = byType("text"), titleLayer = null;
    for (i = 0; i < texts.length; i++) {
        r = texts[i];
        var tin = parseInt(r.comp_in, 10), tout = parseInt(r.comp_out, 10);
        var tl = main.layers.addText(CONFIG.TITLE_TEXT);
        var tp = tl.property("ADBE Text Properties").property("ADBE Text Document"), td = tp.value;
        td.resetCharStyle();
        td.font = CONFIG.FONT; td.fontSize = CONFIG.TITLE_SIZE; td.tracking = CONFIG.TITLE_TRACKING;
        td.fillColor = CONFIG.TITLE_COLOR; td.applyFill = true; td.applyStroke = false;
        td.justification = ParagraphJustification.CENTER_JUSTIFY;
        tp.setValue(td);
        if (tp.value.font !== CONFIG.FONT) warn("Font '" + CONFIG.FONT + "' not installed; AE substituted '" + tp.value.font + "'. Install fonts/CormorantGaramond-Medium.ttf or set CONFIG.FONT to BYELYK's title font.");
        tl.name = r.layer_name; trim(tl, tin, tout, 0); tl.label = 9;
        var basePos = [CONFIG.WIDTH / 2, CONFIG.TITLE_Y];
        var pos = tl.property("ADBE Transform Group").property("ADBE Position");
        pos.setValue(basePos);
        // shadow for readability over a busy room, kept soft
        try {
            var ds = tl.property("ADBE Effect Parade").addProperty("ADBE Drop Shadow");
            ds.property("ADBE Drop Shadow-0002").setValue(90);   /* 0-255 scale = ~35% */ ds.property("ADBE Drop Shadow-0004").setValue(0);
            ds.property("ADBE Drop Shadow-0005").setValue(24);
        } catch (e6) {}
        if (r.anim_property === "Opacity") keyframe(tl.property("ADBE Transform Group").property("ADBE Opacity"), nums(r.kf_frames), nums(r.kf_values), r.easing);
        var ex = animsFor(r.layer_name);
        for (var a = 0; a < ex.length; a++) if (ex[a].anim_property === "Position Y offset")
            keyframe(pos, nums(ex[a].kf_frames), nums(ex[a].kf_values), ex[a].easing, function (v) { return [basePos[0], basePos[1] + v]; });
        if (CONFIG.SUB_TEXT) {
            var sl = main.layers.addText(CONFIG.SUB_TEXT);
            var sp = sl.property("ADBE Text Properties").property("ADBE Text Document"), sd = sp.value;
            sd.resetCharStyle(); sd.font = CONFIG.SUB_FONT; sd.fontSize = CONFIG.SUB_SIZE; sd.tracking = CONFIG.SUB_TRACKING;
            sd.fillColor = CONFIG.TITLE_COLOR; sd.applyFill = true; sd.justification = ParagraphJustification.CENTER_JUSTIFY;
            sp.setValue(sd); sl.name = r.layer_name + "_SUB"; sl.label = 9; trim(sl, tin, tout, 0);
            sl.parent = tl;   // rides the title's settle; keep offset below title
            sl.property("ADBE Transform Group").property("ADBE Position").setValue([0, 74]);
            sl.property("ADBE Transform Group").property("ADBE Opacity").expression = 'thisComp.layer("' + r.layer_name + '").transform.opacity';
        }
        tl.comment = r.reason + " | " + r.cue;
        titleLayer = tl;
        log("TITLE " + r.id + " [" + tin + "," + tout + ") font=" + tp.value.font);
    }

    // --- MAIN: roto (text-behind-Kyle) ---
    var rotos = byType("roto");
    for (i = 0; i < rotos.length; i++) {
        r = rotos[i];
        var rl = picLayer.duplicate(); rl.name = r.layer_name; rl.label = 2;
        trim(rl, parseInt(r.comp_in, 10), parseInt(r.comp_out, 10), 0);   // same timing as PICTURE (startTime 0)
        rl.moveToBeginning();                                              // above TITLE + SUB
        rl.enabled = false;
        rl.comment = "Precompose + Roto Brush 2 on Kyle over [" + r.comp_in + "," + r.comp_out + "), then enable. Sits above TITLE so text reads behind him.";
        warn("ROTO '" + r.layer_name + "' created disabled: needs a Roto Brush pass on Kyle (cannot be scripted).");
    }

    // --- markers ---
    var marks = byType("marker");
    for (i = 0; i < marks.length; i++) {
        r = marks[i];
        var mv = new MarkerValue(r.layer_name); mv.duration = T(parseInt(r.comp_out, 10) - parseInt(r.comp_in, 10)); mv.comment = r.cue;
        try { main.markerProperty.setValueAtTime(T(parseInt(r.comp_in, 10)), mv); }
        catch (e7) { picLayer.property("ADBE Marker").setValueAtTime(T(parseInt(r.comp_in, 10)), mv); }
    }
    var beatsFile = rel(CONFIG.BEATS_FILE);
    if (beatsFile.exists && musicLayer) {
        var br = parseCSV(readText(beatsFile)), nb = 0;
        for (i = 0; i < br.length; i++) if (br[i].downbeat === "1") { musicLayer.property("ADBE Marker").setValueAtTime(T(parseInt(br[i].beat_frame, 10)), new MarkerValue("1")); nb++; }
        log("Downbeat markers on MUSIC: " + nb);
    }

    // ------------------------------------------------------------------ GAP CHECK
    var cover = [], g;
    for (g = 0; g < CONFIG.DURATION_FRAMES; g++) cover.push(0);
    for (i = 0; i < v1.length; i++) for (g = parseInt(v1[i].comp_in, 10); g < parseInt(v1[i].comp_out, 10); g++) cover[g]++;
    var gaps = [], overl = [];
    for (g = 0; g < cover.length; g++) { if (cover[g] === 0) gaps.push(g); if (cover[g] > 1) overl.push(g); }
    if (gaps.length) warn("V1 gaps at frames: " + gaps.slice(0, 20).join(",") + (gaps.length > 20 ? "..." : ""));
    if (overl.length) warn("V1 overlaps at frames: " + overl.slice(0, 20).join(","));
    if (!gaps.length && !overl.length) log("V1 continuity: no gaps or overlaps across " + CONFIG.DURATION_FRAMES + " frames.");

    app.endUndoGroup();
    main.openInViewer();

    // ------------------------------------------------------------------ SAVE / REOPEN / RENDER
    var aep = new File(projDir.fsName + "/BYELYK_DormTour_Sample.aep");
    proj.save(aep); log("Saved " + aep.fsName);
    app.open(aep);
    var missingLinks = [];
    for (i = 1; i <= app.project.numItems; i++) {
        var itm = app.project.item(i);
        if (itm instanceof FootageItem && itm.footageMissing) missingLinks.push(itm.name);
    }
    log(missingLinks.length ? "Reopen check: MISSING links -> " + missingLinks.join(", ") : "Reopen check: all footage links OK.");

    var mainC = null;
    for (i = 1; i <= app.project.numItems; i++) if (app.project.item(i).name === CONFIG.COMP_NAME) mainC = app.project.item(i);
    if (mainC) {
        var rq = app.project.renderQueue.items.add(mainC);
        var om = rq.outputModule(1), tpls = om.templates, want = ["H.264 - Match Render Settings - 15 Mbps", "H.264 - Match Render Settings - 40 Mbps", "H.264"], ok = false, w, t2;
        for (w = 0; w < want.length && !ok; w++) for (t2 = 0; t2 < tpls.length; t2++) if (tpls[t2].indexOf(want[w]) === 0) { om.applyTemplate(tpls[t2]); ok = true; break; }
        om.file = new File(projDir.fsName + "/BYELYK_DormTour_Sample.mp4");
        if (!ok) {
            warn("No native H.264 output template (AE < 2023). Queued in Media Encoder instead.");
            try { app.project.renderQueue.queueInAME(false); } catch (e8) { warn("Queue in AME failed: " + e8); }
        } else if (CONFIG.RENDER_NOW) {
            app.project.save();
            app.project.renderQueue.render();
            log("Rendered " + om.file.fsName);
        }
        app.project.save();
    }

    // ------------------------------------------------------------------ REPORT
    var rep = "BYELYK sample build report  " + (new Date()).toString() + "\n\n";
    rep += "MISSING ASSETS (" + MISSING.length + ")\n" + (MISSING.length ? "  " + MISSING.join("\n  ") : "  none") + "\n\n";
    rep += "WARNINGS (" + WARN.length + ")\n" + (WARN.length ? "  " + WARN.join("\n  ") : "  none") + "\n\nLOG\n  " + LOG.join("\n  ") + "\n";
    var rf = new File(projDir.fsName + "/build_report.txt"); rf.encoding = "UTF-8"; rf.open("w"); rf.write(rep); rf.close();
    alert("BYELYK build finished.\nMissing assets: " + MISSING.length + "\nWarnings: " + WARN.length + "\n\nFull report: " + rf.fsName);
})();
