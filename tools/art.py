# 主页用的图：从各游戏仓库的图标和商店图裁出来。python3 tools/art.py <放着各仓库的文件夹> [准点下班的场景图]
import sys
from PIL import Image
R=sys.argv[1]+'/'; O=__file__.rsplit('/',2)[0]+'/art/'
def put(src,name,box=None,w=1500,q=80):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+name+'.webp',quality=q,method=6); print(name,im.size)
for n,p in dict(temple='ink-temple/store/icon_1024.png',stones='skipping-stones/app/store/icon/final.png',offwork='zhundianxiaban/store/icon/AppIcon_1024.png',blocks='mazu-jiaobei/ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png',pilipala='pili-pala/app_icon_1024.png').items(): put(R+p,n+'-icon',w=900,q=82)
put(R+'ink-temple/www/v/0dl.webp','temple',(180,0,1600,1000))
put(R+'skipping-stones/app/store/cover/bg_1320x2868.png','stones',(0,1230,1320,2700))
put(R+'mazu-jiaobei/store/screenshots/ipad13/zh-Hans/1_home.jpg','blocks',(0,330,2064,2130))
put(R+'pili-pala/store/screenshots/iphone69/ja/1_finale.png','pilipala',(156,590,1168,1800),q=84)
if len(sys.argv)>2: put(sys.argv[2],'offwork')
