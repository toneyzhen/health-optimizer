// Tests the breathing timer in index.html with a fake clock and screen. Run: node timer.test.js
const fs = require("fs"), assert = require("assert");
const html = fs.readFileSync(__dirname + "/index.html", "utf8");
const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].pop()[1];

const els = {};
const el = id => els[id] ??= { style: {}, textContent: "", listeners: {}, addEventListener(t, f) { this.listeners[t] = f; } };
let frames = [], now = 0;
global.document = { getElementById: el };
global.performance = { now: () => now };
global.requestAnimationFrame = f => frames.push(f);
eval(script);

const run = ms => { for (const end = now + ms; now < end;) { now += 16; const f = frames; frames = []; f.forEach(g => g(now)); } };
const scale = () => +els.circle.style.transform.match(/[\d.]+/)[0];
const click = () => els.toggle.listeners.click();

click(); run(2000);
assert.equal(els.cue.textContent, "Breathe in");
assert.equal(els.toggle.textContent, "Pause");
assert.equal(els.time.textContent, "0:02 of 5:00");
assert(scale() > 0.6 && scale() < 0.8, scale());
run(2000); assert(scale() > 0.99, scale());                     // full at 4 s
run(3000); assert.equal(els.cue.textContent, "Breathe out"); assert.equal(els.count.textContent, 3);

click(); const frozen = scale();                                // pause
assert.equal(els.cue.textContent, "Paused");
assert.equal(els.time.textContent, "0:07 of 5:00");
run(5000); assert.equal(scale(), frozen); assert.equal(els.time.textContent, "0:07 of 5:00");

click(); run(3000); assert(scale() < 0.41, scale());            // resumes; out-breath ends at 10 s
run(100); assert.equal(els.cue.textContent, "Breathe in");
now += 60000; run(32); assert.equal(els.cue.textContent, "Breathe in");  // a hidden tab doesn't jump ahead
run(60000); assert.equal(els.time.textContent, "1:10 of 5:00");
run(230000); assert.equal(els.time.textContent, "5:00 · done ✓");
console.log("timer ok");
