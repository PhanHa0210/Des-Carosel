from pathlib import Path
from PIL import Image, ImageDraw,ImageFont
from lxml import etree
import math,random,subprocess,html
P='#F16891';K='#171515';N='#183858';F='#777276';S='#FBE6DF'
def group(n,a,hidden=False):return f'<g inkscape:groupmode="layer" inkscape:label="{n}" id="{n}"'+(' style="display:none"' if hidden else '')+'>'+a+'</g>'
def t(txt,x,y,s,col=K,w=700,anchor='start',style='normal'):
 return f'<text x="{x}" y="{y}" font-family="Nunito" font-size="{s}" fill="{col}" font-weight="{w}" font-style="{style}" text-anchor="{anchor}">{html.escape(txt)}</text>'
def r(x,y,w,h,f,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def line(d,c,w):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
rng=random.Random(2412)
# Measured outer geometry of original: grid about 54px, horizontal ~55–62px, imperfect strokes.
xs=[43,99,141,186,228,276,330,393,449,501,558,620,682,738,795,851,898,944,986,1036]
ys=[33,74,135,184,229,295,353,406,447,511,564,625,679,730,789,844,904,945,1002,1052]
grid=''
for i,x in enumerate(xs):
 pts=[(x+rng.uniform(-7,7),j) for j in range(5,1086,90)]
 grid+=line('M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts), '#25201D',rng.uniform(3.6,5.3))
for i,y in enumerate(ys):
 pts=[(j,y+rng.uniform(-6,6)) for j in range(4,1110,90)]
 grid+=line('M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts), '#25201D',rng.uniform(3.6,5.3))
defs='<defs><linearGradient id="base" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#FFF8F1"/><stop offset="1" stop-color="#FBD5D5"/></linearGradient><clipPath id="cardClip"><rect x="117" y="131" width="833" height="782" rx="64"/></clipPath></defs>'
bg=group('01-Nen-hong',r(0,0,1080,1080,'url(#base)'))+group('02-Luoi-huu-co',grid)
card=group('03-Card-bong-cung',r(130,144,834,782,'#121212',64)+r(117,131,833,782,'#FFFFFF',64))
acc=group('04-Mang-Peach','<g clip-path="url(#cardClip)"><path d="M465 113Q603 291 711 251Q767 232 768 126Z" fill="'+S+'"/></g>')
doodle=group('05-Loop-tuy-chon','<g clip-path="url(#cardClip)">'+line('M114 242Q172 264 206 215C248 167 176 171 187 210Q203 266 260 209C288 177 232 162 242 194Q274 237 317 168', '#A2A5A6',4.4)+'</g>',True)
close=group('06-X-goc-phai','<circle cx="853" cy="211" r="34" fill="'+P+'"/>'+line('M839 197L867 225M867 197L839 225','#FFFFFF',8))
footer=group('09-Hashtag',t('#SảnphụkhoaMàuHồng  #Kiếnthứcmangthai',169,858,29,'#969294',400))
def header(s,w=740,x=None,y=267,h=89,size=50):
 x=x or (1070-w)/2
 return group('07-Title',r(x,y,w,h,P,18)+t(s,x+w/2,y+h*.73,size,'#FFFFFF',800,'middle'))
def guide(x,y,w,h):
 a=r(x,y,w,h,'#FDF4F6',16,'stroke="#E7A6B8" stroke-width="2" stroke-dasharray="8 8"')+t('THAY HÌNH MINH HỌA',x+w/2,y+h/2+9,25,'#826A72',700,'middle')
 return group('08-Minh-hoa-thay-the',a)
def block(ls):
 return ''.join(t(s,173,425+i*48,34,K,700 if i<2 else 400) for i,s in enumerate(ls))
def check(ls,y=448):
 a=''
 for i,s in enumerate(ls):
  cy=y+52*i
  a+=f'<circle cx="202" cy="{cy-12}" r="15" fill="{P}"/>'+line(f'M195 {cy-12}l5 5 10 -12','#FFFFFF',3.4)+t(s,231,cy,35,K,400)
 return a
arts=[]
a=header('TÊN CHỦ ĐỀ CHÍNH',782,149,376,108,63)
a+=group('07B-Subtitle',r(150,520,625,71,N,15)+t('Những điều cần biết',174,570,43,'#FFFFFF',700,style='italic'))
a+=guide(562,620,330,174);arts.append(('00-cover',a))
a=header('1. KHÁI NIỆM LÀ GÌ?')
a+=group('08A-Noi-dung',block(['Đoạn chính giải thích một khái niệm.','Hai đến ba dòng, ưu tiên ý quan trọng.','Ghi chú ngắn nếu người đọc cần.']))
a+=guide(290,631,500,166);arts.append(('01-doan-va-hinh',a))
a=header('2. Ý NGHĨA CHÍNH',630)
a+=group('08A-Noi-dung',block(['Mô tả ý chính theo cách dễ hiểu.','Đoạn văn có khoảng thở và bố cục rõ.','Nêu điều kiện nếu cần đối chiếu.','Không suy diễn từ dấu hiệu đơn lẻ.'])+line('M173 659V714',P,5)+t('Đoạn ghi chú ngắn.',191,695,34,K,400));arts.append(('02-doan-chu',a))
a=header('3. DANH SÁCH ĐỐI CHIẾU',700)
a+=group('08A-Noi-dung',t('Các ý chính cần đọc gồm:',173,422,36,K,800)+check(['Điểm thứ nhất','Điểm thứ hai','Điểm thứ ba','Điểm thứ tư'],479)+line('M173 693V750',P,5)+t('Lưu ý khi đối chiếu.',192,730,34,K,400));arts.append(('03-checklist',a))
a=header('4. CÁC BƯỚC TIẾP THEO',710)
a+=group('08A-Noi-dung',t('Các bước gợi ý:',173,412,36,K,800)+check(['Điểm thứ nhất','Điểm thứ hai','Điểm thứ ba'],466))
a+=guide(365,618,350,185);arts.append(('04-checklist-hinh',a))
for n,a in arts:
 peach=acc
 if n=='01-doan-va-hinh':
  peach=group('04-Mang-Peach','<g clip-path="url(#cardClip)"><path d="M955 744Q842 752 855 831Q868 884 950 915Z" fill="'+S+'"/></g>')
 elif n in ('02-doan-chu','03-checklist'):
  peach=group('04-Mang-Peach','<g clip-path="url(#cardClip)"><path d="M117 131H308Q307 235 256 242Q174 247 117 206Z" fill="'+S+'"/></g>')
 elif n=='04-checklist-hinh':
  peach=group('04-Mang-Peach','<g clip-path="url(#cardClip)"><path d="M950 362Q846 370 854 455Q872 513 950 571Z" fill="'+S+'"/></g>')
 p=Path('svg')/(n+'.svg')
 p.write_text('<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="1080" height="1080" viewBox="0 0 1080 1080">'+defs+bg+card+peach+doodle+close+a+footer+'</svg>')
 etree.parse(str(p))
 subprocess.run(['inkscape',str(p),'--export-background=#FFFFFF','--export-background-opacity=1',f'--export-filename=preview/{n}.png'],check=True,stderr=subprocess.DEVNULL)
 assert Image.open(Path('preview')/(n+'.png')).size==(1080,1080)
sheet=Image.new('RGB',(1104,750),'#FBEFF3')
for j,(n,a) in enumerate(arts):
 sheet.paste(Image.open(Path('preview')/(n+'.png')).convert('RGB').resize((360,360),Image.Resampling.LANCZOS),(6+j%3*366,6+j//3*366))
sheet.save('Mau-Cua-So-Luoi-Xem-Truoc.png')
