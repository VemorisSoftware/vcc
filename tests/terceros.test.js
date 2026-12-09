'use strict';

// Las skills adaptadas de terceros existen y su aviso de licencia está completo.

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const RAIZ = path.join(__dirname, '..');

test('AVISO-TERCEROS.md trae la licencia de ECC y nombra skills y agentes que existen', () => {
  const aviso = fs.readFileSync(path.join(RAIZ, 'AVISO-TERCEROS.md'), 'utf8');
  assert.match(aviso, /Copyright \(c\) 2026 Affaan Mustafa/);
  assert.match(aviso, /Permission is hereby granted/);
  const seccion = aviso.slice(aviso.indexOf('## Everything Claude Code'), aviso.indexOf('```'));
  const nombradas = [...seccion.matchAll(/`([a-z0-9-]+)(?:\/[^`]*)?`/g)].map((m) => m[1]);
  assert.ok(nombradas.length >= 10, 'lista las skills adaptadas');
  for (const s of nombradas) {
    const esSkill = fs.existsSync(path.join(RAIZ, 'skills', s, 'SKILL.md'));
    const esAgente = fs.existsSync(path.join(RAIZ, 'agents', `${s}.md`));
    assert.ok(esSkill || esAgente, `no existe la skill ni el agente ${s}`);
  }
});

test('las skills adaptadas no mencionan a ECC como si fuera parte de VCC', () => {
  const dir = path.join(RAIZ, 'skills');
  for (const d of fs.readdirSync(dir)) {
    const txt = fs.readFileSync(path.join(dir, d, 'SKILL.md'), 'utf8');
    assert.doesNotMatch(txt, /origin:\s*ECC|\/configure-ecc|ecc-guide/, d);
  }
});

test('el README enlaza el aviso de terceros', () => {
  for (const f of ['README.md', 'README.en.md']) {
    assert.match(fs.readFileSync(path.join(RAIZ, f), 'utf8'), /AVISO-TERCEROS\.md/, f);
  }
});
