const KEY='unit-converter';function load(f){try{return JSON.parse(localStorage.getItem(KEY))??f}catch{return f}}function save(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch{}}
a.onclick=()=>{if(v.value==='')return out.textContent='Enter a value';let n=+v.value;out.textContent=[n*0.621371,n*9/5+32,n*2.20462][m.value].toFixed(2)}
