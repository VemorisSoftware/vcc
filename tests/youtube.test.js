'use strict';

// Prueba la skill youtube: sus herramientas corren en español e inglés y /exportar copia la
// carpeta completa.

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const RAIZ = path.join(__dirname, '..');
const SKILL = path.join(RAIZ, 'skills', 'youtube');
const HERR = path.join(SKILL, 'herramientas');
const HAY_PYTHON = spawnSync('python3', ['--version']).status === 0;

function py(script, args) {
  const r = spawnSync('python3', [path.join(HERR, script), ...args], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr || r.stdout);
  return r.stdout;
}

test('youtube: guías, herramientas y aviso de licencia existen', () => {
  for (const g of ['guion', 'empaque', 'retencion', 'edicion', 'shorts', 'capitulos', 'seo',
    'comentarios', 'plan', 'auditoria', 'tendencias']) {
    assert.ok(fs.existsSync(path.join(SKILL, 'guias', `${g}.md`)), g);
  }
  const ganchos = JSON.parse(fs.readFileSync(path.join(HERR, 'ganchos.json'), 'utf8')).ganchos;
  assert.equal(ganchos.length, 21);
  for (const g of ganchos) assert.ok(g.nombre && g.name && g.match.length >= 2, g.id);
  assert.match(fs.readFileSync(path.join(SKILL, 'AVISO-TERCEROS.md'), 'utf8'), /Jake Schincariol/);
});

test('youtube: gancho.py puntúa ganchos en español y en inglés', { skip: !HAY_PYTHON }, () => {
  const es = JSON.parse(py('gancho.py', ['--json', '--gancho',
    '¿Por qué tus videos mueren a los 30 segundos si el tema está bien?']))[0];
  assert.equal(es.formula, 'La pregunta');
  const malo = JSON.parse(py('gancho.py', ['--json', '--gancho',
    'Hola chicos, bienvenidos a mi canal, hoy vamos a hablar de algo increíble']))[0];
  assert.ok(es.veredicto > malo.veredicto, 'un gancho concreto le gana al saludo');
  const en = JSON.parse(py('gancho.py', ['--json', '--hook', 'Why do your videos die at 30 seconds?']))[0];
  assert.equal(en.formula, 'La pregunta');
});

test('youtube: titulo.py detecta título repetido en la miniatura', { skip: !HAY_PYTHON }, () => {
  const r = JSON.parse(py('titulo.py', ['--json', '--titulo', 'C-Forge usa librerías de 11 lenguajes',
    '--miniatura', '11 LENGUAJES']))[0];
  assert.ok(r.problemas.some(([k]) => k === 'repite'));
});

test('youtube: aire_muerto.py y capitulos.py leen un srt en español', { skip: !HAY_PYTHON }, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'vcc-yt-'));
  const frases = ['Hola a todos', 'eh', 'Hoy vamos a ver C-Forge', 'Hoy vamos a ver C-Forge en serio',
    'Primero instalamos el compilador', 'con un solo comando', 'Ahora hablemos de rendimiento',
    'comparado con Rust y C++', 'los números son reales', 'Por último el canal', 'Nos vemos'];
  const ts = (x) => {
    const m = Math.floor(x / 60);
    const s = (x % 60).toFixed(3).padStart(6, '0').replace('.', ',');
    return `00:${String(m).padStart(2, '0')}:${s}`;
  };
  let t = 0;
  const srt = frases.map((f, i) => {
    const a = t + (i % 4 ? 0.2 : 1.5);
    const b = a + 2;
    t = b;
    return `${i + 1}\n${ts(a)} --> ${ts(b)}\n${f}\n`;
  }).join('\n');
  const archivo = path.join(dir, 't.srt');
  fs.writeFileSync(archivo, srt);
  const edl = JSON.parse(py('aire_muerto.py', ['--json', archivo]));
  const tipos = new Set(edl.cortes.map((c) => c.tipo));
  for (const k of ['RELLENO', 'REPETIDO', 'SILENCIO']) assert.ok(tipos.has(k), k);
  const caps = JSON.parse(py('capitulos.py', ['--json', archivo, '--cantidad', '3']));
  assert.equal(caps.capitulos[0].inicio, 0);
  fs.rmSync(dir, { recursive: true, force: true });
});

test('exportar copia la carpeta completa de la skill youtube', () => {
  const { exportar } = require('../scripts/exportar');
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'vcc-exp-'));
  exportar('codex', d, ['youtube']);
  const base = path.join(d, '.vcc', 'skills', 'youtube');
  assert.ok(fs.existsSync(path.join(base, 'SKILL.md')));
  assert.ok(fs.existsSync(path.join(base, 'guias', 'guion.md')));
  assert.ok(fs.existsSync(path.join(base, 'herramientas', 'gancho.py')));
  fs.rmSync(d, { recursive: true, force: true });
});
