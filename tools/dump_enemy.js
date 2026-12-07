const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
const i=s.indexOf('const ENEMY={');let d=0,j=i+12;for(;j<s.length;j++){const c=s[j];if(c==='{')d++;else if(c==='}'){d--;if(!d)break}}
const E=new Function('return '+s.slice(i+12,j+1))();const o={};
for(const k in E){const T=E[k];o[k]={sheet:T.sheet,grid:T.grid,anim:T.anim,h:T.h}}
fs.writeFileSync(process.argv[3],JSON.stringify(o,null,0));
