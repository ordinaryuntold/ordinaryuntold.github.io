# 改了 index.html 的标题以后跑一次：python3 tools/fonts.py <LXGWWenKaiTC-Bold.ttf> [简体版 LXGWWenKai.ttf]（前者在 pili-pala 仓库 tools/fonts_src 里；后者只取标点，让简体的逗号句号靠左下）
import re,subprocess,sys
r=__file__.rsplit('/',2)[0]; h=re.sub(r'<style.*?</style>|<script.*?</script>|<[^>]+>','',open(r+'/index.html',encoding='utf8').read(),flags=re.S)
t=''.join(sorted(set(h)|set(map(chr,range(32,127)))))
subprocess.run(['pyftsubset',sys.argv[1],'--text='+t,'--flavor=woff2','--layout-features=*','--output-file='+r+'/fonts/wenkai.woff2'],check=True)
if len(sys.argv)>2: subprocess.run(['pyftsubset',sys.argv[2],'--text=，。！？：；、','--flavor=woff2','--layout-features=','--output-file='+r+'/fonts/wenkai-sc-punct.woff2'],check=True)
