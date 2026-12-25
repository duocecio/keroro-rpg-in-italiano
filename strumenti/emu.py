import os,sys;os.environ['SDL_VIDEODRIVER']='dummy';os.environ['SDL_AUDIODRIVER']='dummy'
from desmume.emulator import DeSmuME
from desmume.controls import keymask,Keys
from PIL import Image
class E:
    def __init__(s,rom): s.e=DeSmuME();s.e.open(rom,True);s.n=0;s.im=[]
    def r(s,n):
        for _ in range(n): s.e.cycle(False)
    def k(s,*ks,n=6,dopo=20):
        for x in ks: s.e.input.keypad_add_key(keymask(getattr(Keys,'KEY_'+x)))
        s.r(n)
        for x in ks: s.e.input.keypad_rm_key(keymask(getattr(Keys,'KEY_'+x)))
        s.r(dopo)
    def t(s,x,y,dopo=20):
        s.e.input.touch_set_pos(x,y);s.r(6);s.e.input.touch_release();s.r(dopo)
    def s(s): s.im.append(s.e.screenshot().convert('RGB'))
    def foglio(s,p,c=6):
        n=len(s.im);W=Image.new('RGB',(258*c,386*-(-n//c)))
        for i,m in enumerate(s.im): W.paste(m,(i%c*258,i//c*386))
        W.save(p);s.im=[]
