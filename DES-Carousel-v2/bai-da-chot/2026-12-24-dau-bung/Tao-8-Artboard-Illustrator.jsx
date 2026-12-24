#target illustrator
/* Run inside Adobe Illustrator after installing Nunito 400/700/900.
   Opens only the eight packaged SVG files and creates a NEW document.
   Never overwrites a previous AI file. Verify imported blur and text before publishing. */
(function(){
 var base=new File($.fileName).parent, srcFolder=new Folder(base.fsName+'/illustrator-svg');
 var all=[], i;
 for(i=0;i<8;i++){var f=new File(srcFolder.fsName+'/0'+i+'.svg');if(!f.exists){alert('Missing '+f.fsName);return;}all.push(f);}
 var target=new File(base.fsName+'/Dau-Bung-V15-8-Artboards.ai');
 if(target.exists){alert('Destination already exists. Rename it first.');return;}
 var output=app.documents.add(DocumentColorSpace.RGB,1080,1080);
 var names=['00-Bia','01-Dau-lech','02-Dau-quan','03-Tieu-buot','04-Suon-phai','05-Go-cung','06-Dau-du-doi','07-Cap-cuu'];
 var gap=80;
 for(i=0;i<8;i++){
  var x=(i%4)*(1080+gap), y=-(Math.floor(i/4))*(1080+gap);
  var rect=[x,y,x+1080,y-1080];
  var art=i===0?output.artboards[0]:output.artboards.add(rect);
  art.artboardRect=rect; art.name=names[i];
  var source=app.open(all[i]); var a=source.artboards[0].artboardRect;
  var sw=a[2]-a[0], sh=a[1]-a[3];
  var layer=output.layers.add();layer.name=names[i];
  var page=layer.groupItems.add();page.name=names[i]+'-SVG';
  // Copy top-level source objects only, retaining nested edit groups and stacking.
  for(var j=source.pageItems.length-1;j>=0;j--){
   var item=source.pageItems[j];
   if(item.parent.typename==='Layer' && !item.hidden && !item.locked) item.duplicate(page,ElementPlacement.PLACEATBEGINNING);
  }
  source.close(SaveOptions.DONOTSAVECHANGES);
  app.activeDocument=output;
  if(Math.abs(sw-1080)>0.01 || Math.abs(sh-1080)>0.01)
    page.resize(1080/sw*100,1080/sh*100,true,true,true,true,1080/sw*100,Transformation.TOPLEFT);
  // Full-canvas background pins the page position. Verify visible grid edges after import.
  page.position=[x,y];
 }
 output.artboards.setActiveArtboardIndex(0);
 var options=new IllustratorSaveOptions();options.pdfCompatible=true;options.embedLinkedFiles=true;
 output.saveAs(target,options);
 alert('Created '+target.fsName+' / 8 artboards. Review against the approved PNGs.');
})();
