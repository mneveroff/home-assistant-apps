// Run with npm run build from artwork/. Outline the wordmarks for portable SVGs.
import { readFileSync, writeFileSync } from 'node:fs';
import { Resvg } from '@resvg/resvg-js';
import opentype from 'opentype.js';

const check = process.argv.includes('--check');
function output(path, data) {
  if (!check) return writeFileSync(path, data);
  if (!readFileSync(path).equals(Buffer.from(data))) throw Error('Stale asset: ' + path);
}

const font = weight => opentype.loadSync(
  'node_modules/@fontsource/inter/files/inter-latin-' + weight + '-normal.woff'
);
const bold = font(700), medium = font(500);
function line(type, label, size, baseline) {
  if (type.getAdvanceWidth(label, size) > 148) throw Error('Label too long: ' + label);
  return type.getPath(label, 88, baseline, size).toPathData(2);
}
function raster(svg, width) {
  return new Resvg(svg, { fitTo: { mode: 'width', value: width } }).render().asPng();
}
for (const [app, title, subtitle] of [
  ['seplos', 'Seplos V3', 'USB (RS485)'],
  ['seplos_ble', 'Seplos V3', 'Bluetooth'],
  ['elinter', 'E-Linter Local', 'for Sunsynk'],
]) {
  const icon = readFileSync(app + '.svg', 'utf8');
  const symbol = icon.slice(icon.indexOf('<path'), icon.indexOf('</svg>')).trim();
  const logo = `<svg xmlns="http://www.w3.org/2000/svg" width="250" height="100" viewBox="0 0 250 100">
  <title>${title} ${subtitle}</title>
  <rect x="40" y="14" width="207" height="72" rx="16" fill="#fff" stroke="#d7e0e8"/>
  <g transform="translate(-5 2) scale(.125)">${symbol}</g>
  <path fill="#031625" d="${line(bold, title, 21, 47)}"/>
  <path fill="#455c70" d="${line(medium, subtitle, 16, 69)}"/>
</svg>\n`;
  output(app + '-logo.svg', logo);
  output('../' + app + '/icon.png', raster(icon, 128));
  output('../' + app + '/logo.png', raster(logo, 250));
}
