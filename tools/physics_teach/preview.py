"""Render a deck and its lesson plans to contact sheets for checking: python3 preview.py 1"""
import sys,os,subprocess,tempfile,glob,shutil
from PIL import Image
n=int(sys.argv[1]); d=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),"physics","teach","%02d"%n); out="/tmp/pv%02d"%n
shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
prof=tempfile.mkdtemp()
subprocess.run(["soffice","-env:UserInstallation=file://"+prof,"--headless","--convert-to","pdf","--outdir",out,d+"/ch%02d-teaching-slides.pptx"%n],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=600)
subprocess.run(["pdftoppm","-r","40","-png",out+"/ch%02d-teaching-slides.pdf"%n,out+"/s"],stderr=subprocess.DEVNULL)
ims=sorted(glob.glob(out+"/s-*.png")); print(len(ims),"slides")
cols=4; w,h=Image.open(ims[0]).size
for k in range(0,len(ims),20):
    grp=ims[k:k+20]; rows=(len(grp)+cols-1)//cols
    sheet=Image.new("RGB",(cols*w+(cols+1)*6,rows*h+(rows+1)*6),"#888")
    for i,p in enumerate(grp): sheet.paste(Image.open(p),(6+(i%cols)*(w+6),6+(i//cols)*(h+6)))
    sheet.save(out+"/sheet%02d.png"%(k//20+1))
print(sorted(glob.glob(out+"/sheet*.png")))
