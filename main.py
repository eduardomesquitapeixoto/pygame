import math
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Ellipse, Line, Triangle
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.metrics import dp
from kivy.utils import get_color_from_hex
from kivy.properties import NumericProperty, StringProperty

QUEENS = [
    ("Chad Michaels","AS1",(0.82,0.72,0.95),112,4.1,7,"CHER BLAST"),
    ("Shannel","AS1",(0.92,0.75,0.37),100,4.7,6,"MIRROR MAELSTROM"),
    ("Mimi Imfurst","AS1",(0.41,0.74,0.68),105,4.2,7,"PULLING THE THREAD"),
    ("Nina Flowers","AS1",(0.51,0.86,0.75),96,5.2,6,"ELECTRO-FLOWER"),
    ("Tammie Brown","AS1",(0.63,0.80,0.95),94,5.0,6,"PLANETARY DELIGHT"),
    ("Pandora Boxx","AS1",(0.88,0.53,0.72),102,4.6,6,"BOX OF SURPRISES"),
    ("Alexis Mateo","AS1",(0.92,0.45,0.47),108,4.5,7,"BAM! BAM!"),
    ("Yara Sofia","AS1",(0.45,0.80,0.49),98,5.1,6,"YARA-QUAKE"),
    ("Raven","AS1",(0.47,0.45,0.57),104,4.8,7,"SMOKE & MIRRORS"),
    ("Jujubee","AS1",(0.67,0.49,0.80),100,5.0,7,"JUJU-JAB"),
    ("Alaska","AS2",(0.72,0.80,0.92),98,5.0,7,"HIEEEE!"),
    ("Detox","AS2",(0.82,0.84,0.86),102,4.8,7,"GLAMOUR SHOT"),
    ("Katya","AS2",(0.88,0.61,0.49),100,5.1,6,"CYKA BYE"),
    ("Alyssa Edwards","AS2",(0.92,0.69,0.49),104,5.0,7,"BACKROLL BLAST"),
    ("Roxxxy Andrews","AS2",(0.72,0.51,0.37),116,3.9,8,"HAIR KNOCKOUT"),
    ("Phi Phi O'Hara","AS2",(0.67,0.49,0.41),105,4.5,7,"READ YOU DOWN"),
    ("Ginger Minj","AS2",(0.88,0.53,0.37),112,4.0,8,"BAKE-OFF BARRAGE"),
    ("Coco Montrese","AS2",(0.57,0.37,0.33),106,4.7,7,"COCO-COBRA"),
    ("Adore Delano","AS2",(0.75,0.41,0.49),99,5.2,7,"PUNK ROCK RIOT"),
]

def rgba(rgb, a=1):
    return (rgb[0], rgb[1], rgb[2], a)

class Fighter:
    def __init__(self, idx, x, facing):
        q = QUEENS[idx]
        self.idx, self.name, self.season, self.color = idx, q[0], q[1], q[2]
        self.hp, self.max_hp, self.speed, self.power, self.special = float(q[3]), q[3], q[4], q[5], q[6]
        self.x, self.y, self.facing = float(x), 0.0, facing
        self.block = False
        self.cooldown = 0
        self.attack = 0
        self.attack_kind = ""
        self.stun = 0
        self.vy = 0
        self.hit = False

class Arena(Widget):
    status = StringProperty("Choose your queen")
    timer_text = StringProperty("99")
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.p1 = Fighter(0, 0, 1)
        self.p2 = Fighter(10, 0, -1)
        self.started = False
        self.over = False
        self.seconds = 99
        self.mode = "CPU"
        self.move1 = 0
        self.move2 = 0
        self.block1 = False
        self.block2 = False
        self.bind(pos=self.redraw, size=self.redraw)
        Clock.schedule_interval(self.tick, 1/60)

    def setup(self, a, b, mode):
        self.p1, self.p2 = Fighter(a, 0, 1), Fighter(b, 0, -1)
        self.mode = mode
        self.p1.x, self.p2.x = self.width*.27, self.width*.73
        self.seconds, self.over, self.started = 99, False, True
        self.status = "FIGHT!"
        self.redraw()

    def command(self, player, cmd, down=True):
        if player == 1:
            if cmd == "left": self.move1 = -1 if down else (0 if self.move1 == -1 else self.move1)
            elif cmd == "right": self.move1 = 1 if down else (0 if self.move1 == 1 else self.move1)
            elif cmd == "block": self.block1 = down
            elif down: self.attack(self.p1, cmd)
        else:
            if cmd == "left": self.move2 = -1 if down else (0 if self.move2 == -1 else self.move2)
            elif cmd == "right": self.move2 = 1 if down else (0 if self.move2 == 1 else self.move2)
            elif cmd == "block": self.block2 = down
            elif down: self.attack(self.p2, cmd)

    def attack(self, f, kind):
        if self.over or f.attack > 0 or f.stun > 0: return
        if kind == "special" and f.cooldown > 0: return
        f.attack = {"quick":18,"heavy":28,"special":40}.get(kind,18)
        f.attack_kind, f.hit = kind, False
        if kind == "special": f.cooldown = 300

    def tick(self, dt):
        if not self.started or self.over: return
        if self.seconds > 0:
            self.seconds -= dt
            self.timer_text = str(max(0, int(self.seconds)))
        for f in (self.p1,self.p2):
            f.cooldown = max(0, f.cooldown-1)
            f.attack = max(0, f.attack-1)
            f.stun = max(0, f.stun-1)
            if f.attack == 0: f.attack_kind = ""
        self.p1.block, self.p2.block = self.block1, self.block2
        if self.p1.stun == 0 and self.p1.attack == 0:
            self.p1.x += self.move1*self.p1.speed*1.25
        if self.mode == "CPU":
            d = self.p1.x-self.p2.x
            if abs(d) > 115: self.p2.x += (1 if d>0 else -1)*self.p2.speed*.8
            elif self.p2.attack == 0:
                if self.p2.cooldown == 0 and abs(d)<170: self.attack(self.p2,"special")
                elif abs(d)<95: self.attack(self.p2,"heavy")
        else:
            if self.p2.stun == 0 and self.p2.attack == 0:
                self.p2.x += self.move2*self.p2.speed*1.25
        self.p1.x = max(30,min(self.width-30,self.p1.x))
        self.p2.x = max(30,min(self.width-30,self.p2.x))
        self.p1.facing = 1 if self.p2.x>self.p1.x else -1
        self.p2.facing = -self.p1.facing
        self.resolve(self.p1,self.p2)
        self.resolve(self.p2,self.p1)
        if self.p1.hp<=0 or self.p2.hp<=0 or self.seconds<=0:
            self.over=True
            if self.p1.hp==self.p2.hp: self.status="DOUBLE SHANTAY!"
            else: self.status=(self.p1.name if self.p1.hp>self.p2.hp else self.p2.name)+" WINS!"
        self.redraw()

    def resolve(self, a, b):
        if not a.attack_kind or a.hit: return
        elapsed = {"quick":18,"heavy":28,"special":40}[a.attack_kind]-a.attack
        active = (4<=elapsed<=10) if a.attack_kind=="quick" else ((9<=elapsed<=17) if a.attack_kind=="heavy" else (14<=elapsed<=25))
        reach = 68 if a.attack_kind=="quick" else (86 if a.attack_kind=="heavy" else 115)
        if active and abs(a.x-b.x)<reach:
            dmg = a.power*({"quick":1,"heavy":1.65,"special":2.25}[a.attack_kind])
            b.hp=max(0,b.hp-dmg*(.22 if b.block else 1))
            b.stun=10
            a.hit=True

    def draw_fighter(self, f):
        x = self.x+f.x
        floor = self.y+self.height*.22
        y = floor
        with self.canvas:
            Color(.10,.06,.16,1); Ellipse(pos=(x-34,y-7),size=(68,14))
            Color(.12,.08,.19,1); Triangle(points=[x-28,y+12,x+28,y+12,x,y+112])
            Color(*rgba(f.color))
            # outfit / body
            Triangle(points=[x-24,y+42,x+24,y+42,x,y+112])
            Line(points=[x-15,y+50,x-31,y+18],width=dp(8))
            Line(points=[x+15,y+50,x+31,y+18],width=dp(8))
            Line(points=[x-10,y+20,x-16,y-1],width=dp(9))
            Line(points=[x+10,y+20,x+16,y-1],width=dp(9))
            Ellipse(pos=(x-18,y+84),size=(36,36))
            Color(.12,.07,.19,1); Ellipse(pos=(x-21,y+101),size=(42,25))
            Color(1,.82,.36,1); Triangle(points=[x-11,y+124,x,y+143,x+11,y+124])
            if f.attack_kind:
                Color(1,.85,.35,.8)
                Line(points=[x+f.facing*18,y+58,x+f.facing*75,y+67],width=dp(8))
            if f.block:
                Color(.4,.85,1,.8); Line(circle=(x,y+58,43,0,300),width=dp(2))

    def redraw(self,*args):
        self.canvas.clear()
        if self.width < 10: return
        w,h=self.size; x0,y0=self.pos
        with self.canvas:
            Color(.055,.035,.11,1); Rectangle(pos=self.pos,size=self.size)
            # stage beams
            for i in range(7):
                xx=x0+i*w/6
                Color(.14,.07,.22,1)
                Triangle(points=[xx,y0+h,xx+35,y0+h,xx+150,y0+h*.22,xx+110,y0+h*.22,xx+150,y0+h*.22])
            Color(.25,.09,.30,1); Rectangle(pos=(x0,y0),size=(w,h*.22))
            Color(1,.28,.68,1); Line(points=[x0,y0+h*.22,x0+w,y0+h*.22],width=dp(2))
        if self.started:
            self.draw_fighter(self.p1); self.draw_fighter(self.p2)

class FightScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root=BoxLayout(orientation="vertical",padding=dp(5),spacing=dp(4))
        hud=BoxLayout(size_hint_y=.15,spacing=dp(6))
        self.hp1=Label(text="P1",bold=True); self.clock=Label(text="99",font_size="24sp",bold=True); self.hp2=Label(text="P2",bold=True)
        hud.add_widget(self.hp1); hud.add_widget(self.clock); hud.add_widget(self.hp2)
        root.add_widget(hud)
        self.arena=Arena()
        root.add_widget(self.arena)
        self.status=Label(text="FIGHT!",size_hint_y=.09,bold=True,color=(1,.75,.3,1))
        root.add_widget(self.status)
        controls=BoxLayout(size_hint_y=.25,spacing=dp(4))
        left=GridLayout(cols=3,spacing=dp(3))
        left.add_widget(self.btn("◀",1,"left",True)); left.add_widget(self.btn("BLOCK",1,"block")); left.add_widget(self.btn("▶",1,"right",True))
        left.add_widget(self.btn("QUICK",1,"quick")); left.add_widget(self.btn("HEAVY",1,"heavy")); left.add_widget(self.btn("SPECIAL",1,"special"))
        controls.add_widget(left)
        right=GridLayout(cols=3,spacing=dp(3))
        right.add_widget(self.btn("◀",2,"left",True)); right.add_widget(self.btn("BLOCK",2,"block")); right.add_widget(self.btn("▶",2,"right",True))
        right.add_widget(self.btn("QUICK",2,"quick")); right.add_widget(self.btn("HEAVY",2,"heavy")); right.add_widget(self.btn("SPECIAL",2,"special"))
        controls.add_widget(right)
        root.add_widget(controls)
        self.add_widget(root)
        Clock.schedule_interval(self.update_hud,1/10)

    def btn(self,label,player,cmd,hold=False):
        b=Button(text=label,font_size="12sp",bold=True,background_normal="",background_color=(.34,.10,.35,1))
        if hold:
            b.bind(on_press=lambda *_:self.arena.command(player,cmd,True))
            b.bind(on_release=lambda *_:self.arena.command(player,cmd,False))
        else:
            b.bind(on_press=lambda *_:self.arena.command(player,cmd,True))
        return b

    def update_hud(self,dt):
        a,b=self.arena.p1,self.arena.p2
        self.hp1.text=f"{a.name}  ♥ {int(a.hp)}"
        self.hp2.text=f"{b.name}  ♥ {int(b.hp)}"
        self.clock.text=self.arena.timer_text
        self.status.text=self.arena.status

class SelectScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.a=0; self.b=10; self.mode="CPU"
        root=BoxLayout(orientation="vertical",padding=dp(8),spacing=dp(6))
        root.add_widget(Label(text="[b]DRAG FIGHTER[/b]  •  ALL STARS 1 × 2",markup=True,font_size="24sp",size_hint_y=.12,color=(1,.35,.7,1)))
        self.mode_btn=Button(text="MODO: CPU  (toque para alternar)",size_hint_y=.08)
        self.mode_btn.bind(on_press=self.toggle_mode); root.add_widget(self.mode_btn)
        self.info=Label(text="",size_hint_y=.08); root.add_widget(self.info)
        grid=GridLayout(cols=3,spacing=dp(4))
        for i,q in enumerate(QUEENS):
            btn=Button(text=f"{q[0]}\\n{q[1]}",font_size="12sp",background_normal="",background_color=(*q[2],1))
            btn.bind(on_press=lambda inst,idx=i:self.choose(idx))
            grid.add_widget(btn)
        root.add_widget(grid)
        self.start_btn=Button(text="START FIGHT",size_hint_y=.12,background_color=(.8,.15,.45,1),bold=True)
        self.start_btn.bind(on_press=self.start); root.add_widget(self.start_btn)
        self.add_widget(root); self.refresh()

    def toggle_mode(self,*_):
        self.mode="VERSUS" if self.mode=="CPU" else "CPU"
        self.mode_btn.text=f"MODO: {self.mode}  (toque para alternar)"

    def choose(self,idx):
        self.a=idx
        if self.mode=="VERSUS": self.b=(idx+1)%len(QUEENS)
        else: self.b=(idx+10)%len(QUEENS)
        self.refresh()

    def refresh(self):
        self.info.text=f"P1: {QUEENS[self.a][0]}     P2: {QUEENS[self.b][0]}"

    def start(self,*_):
        app=App.get_running_app()
        fight=app.sm.get_screen("fight")
        fight.arena.setup(self.a,self.b,self.mode)
        app.sm.current="fight"

class DragFighterApp(App):
    def build(self):
        Window.clearcolor=(.055,.035,.11,1)
        self.sm=ScreenManager()
        self.sm.add_widget(SelectScreen(name="select"))
        self.sm.add_widget(FightScreen(name="fight"))
        return self.sm

if __name__=="__main__":
    DragFighterApp().run()
