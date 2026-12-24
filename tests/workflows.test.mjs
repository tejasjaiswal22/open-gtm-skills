// Runs the Code nodes of each n8n workflow with a small fake n8n context.
// Run with: node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const load = (name) => JSON.parse(readFileSync(new URL(`../workflows/${name}/workflow.json`, import.meta.url)));

function codeOf(workflow, nodeName) {
  const node = workflow.nodes.find((n) => n.name === nodeName);
  assert.ok(node, `node "${nodeName}" not found`);
  return node.parameters.jsCode;
}

// Build a runner for one Code node. `others` maps node names to their output items.
function run(js, { input = [], others = {}, staticData = {} } = {}) {
  const wrap = (items) => ({ all: () => items, first: () => items[0] });
  const fn = new Function('$input', '$', '$getWorkflowStaticData', `return (function(){ ${js} })();`);
  return fn(wrap(input), (name) => wrap(others[name] || []), () => staticData);
}

test('funding monitor keeps fresh funding posts once', () => {
  const wf = load('funding-signal-monitor');
  const config = run(codeOf(wf, 'Config'));
  const now = new Date();
  const old = new Date(now.getTime() - 200 * 24 * 3600 * 1000);
  const posts = [
    { json: { title: 'Acme raises $12M Series A to automate payroll', link: 'https://x/1', isoDate: now.toISOString() } },
    { json: { title: 'Beta raises $3M seed', link: 'https://x/2', isoDate: old.toISOString() } },
    { json: { title: 'Gamma launches new app', link: 'https://x/3', isoDate: now.toISOString() } },
  ];
  const staticData = {};
  const out = run(codeOf(wf, 'Keep fresh funding posts'), { input: posts, others: { Config: config }, staticData });
  assert.equal(out.length, 1);
  assert.equal(out[0].json.round, 'Series A');
  assert.equal(out[0].json.amount, '$12M');
  assert.match(out[0].json.message, /Acme raises/);
  const again = run(codeOf(wf, 'Keep fresh funding posts'), { input: posts, others: { Config: config }, staticData });
  assert.equal(again.length, 0, 'second run must not resend');
});

test('lead router scores and routes', () => {
  const wf = load('speed-to-lead-router');
  const js = codeOf(wf, 'Score lead');
  const hot = run(js, { input: [{ json: { body: { name: 'Priya', email: 'Priya@Acme.io', title: 'Head of Sales', employees: '120', message: 'We need help with outbound for our new market' } } }] });
  assert.equal(hot[0].json.route, 'hot');
  assert.equal(hot[0].json.score, 100);
  assert.equal(hot[0].json.email, 'priya@acme.io');
  const cold = run(js, { input: [{ json: { body: { email: 'sam@gmail.com' } } }] });
  assert.equal(cold[0].json.route, 'nurture');
  assert.equal(cold[0].json.score, 0);
});

test('domain check builds lookups and explains results', () => {
  const wf = load('domain-health-check');
  const lookups = run(codeOf(wf, 'Build lookups'), { input: [{ json: { query: { domain: 'https://www.Acme.io/' } } }] });
  assert.equal(lookups.length, 5);
  assert.equal(lookups[2].json.name, '_dmarc.acme.io');
  assert.throws(() => run(codeOf(wf, 'Build lookups'), { input: [{ json: { query: { domain: 'nope' } } }] }));

  const answers = [
    { json: { Answer: [{ type: 15, data: '1 aspmx.l.google.com.' }] } },
    { json: { Answer: [{ type: 16, data: '"v=spf1 include:_spf.google.com ~all"' }] } },
    { json: { Answer: [{ type: 16, data: '"v=DMARC1; p=none"' }] } },
    { json: { Answer: [{ type: 16, data: '"v=DKIM1; k=rsa; p=MIIB"' }] } },
    { json: {} },
  ];
  const out = run(codeOf(wf, 'Explain results'), { input: answers, others: { 'Build lookups': lookups } });
  const r = out[0].json;
  assert.equal(r.domain, 'acme.io');
  assert.equal(r.failed, 0);
  const byCheck = Object.fromEntries(r.findings.map((f) => [f.check, f.status]));
  assert.equal(byCheck.MX, 'pass');
  assert.equal(byCheck.SPF, 'pass');
  assert.equal(byCheck.DMARC, 'warn');
  assert.equal(byCheck['DMARC reports'], 'warn');
  assert.equal(byCheck.DKIM, 'pass');

  const empty = run(codeOf(wf, 'Explain results'), { input: answers.map(() => ({ json: {} })), others: { 'Build lookups': lookups } });
  assert.equal(empty[0].json.failed, 3);
});

test('hacker news monitor dedupes and builds one message', () => {
  const wf = load('hn-keyword-monitor');
  const keywords = run(codeOf(wf, 'Keywords'));
  assert.ok(keywords.length > 0);
  const responses = keywords.map((k, i) => ({ json: { hits: i === 0 ? [
    { objectID: '1', title: 'Show HN: my outbound tool', author: 'a' },
    { objectID: '2', story_title: 'Ask HN: cold email', comment_text: 'try clay', author: 'b' },
  ] : [{ objectID: '1', title: 'Show HN: my outbound tool', author: 'a' }] } }));
  const staticData = {};
  const out = run(codeOf(wf, 'New mentions only'), { input: responses, others: { Keywords: keywords }, staticData });
  assert.equal(out.length, 1);
  assert.equal(out[0].json.count, 2);
  assert.match(out[0].json.message, /comment on "Ask HN: cold email"/);
  const again = run(codeOf(wf, 'New mentions only'), { input: responses, others: { Keywords: keywords }, staticData });
  assert.equal(again.length, 0);
});
