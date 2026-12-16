import fs from 'node:fs';import assert from 'node:assert/strict';
const html=fs.readFileSync('index.html','utf8'),data=JSON.parse(fs.readFileSync('data/content.json','utf8'));
for(const id of ['home','about','research','publications','patents','projects','awards','activities','gallery','contact'])assert(html.includes(`id="${id}"`),`Missing menu: ${id}`);
const ids=new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));for(const match of html.matchAll(/href="#([^"]+)"/g))assert(ids.has(match[1]),`Broken anchor: ${match[1]}`);
for(const file of ['index.html','styles.css','app.js','editor.html','editor.js','404.html','sitemap.xml','robots.txt','assets/favicon.svg'])assert(fs.existsSync(file),`Missing ${file}`);
for(const entry of data.publications){if(!entry.verified)continue;assert(entry.title&&entry.authors&&entry.journal&&Number.isInteger(entry.year),'Publication metadata required');if(entry.doi)assert(/^10\.\d{4,9}\/\S+$/.test(entry.doi),'Use bare DOI, not URL');assert((entry.roles||[]).every(x=>['first','corresponding','coauthor'].includes(x)),'Invalid author role');assert(['','SCIE','Other','기타'].includes(entry.category),'Invalid journal category')}
for(const match of html.matchAll(/(?:src|href)="(assets\/[^"#]+)"/g))assert(fs.existsSync(match[1]),`Missing asset ${match[1]}`);
for(const match of html.matchAll(/target="_blank"[^>]*>/g))assert(match[0].includes('noopener'),'Unsafe external link');
assert(html.includes('application/ld+json'));assert(html.includes('rel="canonical"'));assert(!html.includes('undefined'));assert(!html.includes('NaN'));console.log('PASS: menus, anchors, static assets, metadata, publication schema and external-link security.');
