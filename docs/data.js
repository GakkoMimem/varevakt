// Public facts transcribed 2026-11-27; local IDs are invented, not BAMA identifiers.
const REF = [
 ['A200','Ananas 200 g','Ananas',200,'ananas-200g'],
 ['A400','Ananas 400 g','Ananas',400,'ananas-400g'],
 ['M200','Melonmiks 200 g','Melonmiks',200,'melonmiks-200g'],
 ['M400','Melonmiks 400 g','Melonmiks',400,'melonmiks'],
 ['V200','Vannmelon 200 g','Vannmelon',200,'vannmelon-200g'],
 ['V370','Vannmelon 370 g','Vannmelon',370,'vannmelon-370g']
].map(([id,name,family,g,path])=>({id,name,family,g,min:0,max:4,url:(id==='V370'?'https://old.bama.no/cevita/produkter/kuttet-frukt/':'https://www.bama.no/cevita/produkter/kuttet-frukt/')+path+(id==='V370'?'/':''),retrieved:'2026-11-27'}));
if(typeof module!=='undefined') module.exports=REF;
