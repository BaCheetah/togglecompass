"""Offline test of togglecompass.lua: a small HUD that behaves like the game's (own visibility switch, rebuild on load).
python -I tests/test_mod.py (needs lupa)"""
import os, lupa.luajit21 as L
src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'mod', 'togglecompass.lua'), encoding='utf-8').read()
def new(broken=False):
    g = L.LuaRuntime()
    g.execute('''LOG={} BINDS={} CMDS={} clip={x=12,y=34,z=0,visible=true}
    System={LogAlways=function(s) LOG[#LOG+1]=s end, AddCCommand=function(n,c) CMDS[n]=c end,
      ExecuteCommand=function(s) local k,c=s:match("^Bind (%S+) (%S+)$"); BINDS[k]=c end}
    local V={}
    UIAction={GetPos=function(e,i,m) assert(e=="hud" and i==-1 and m=="Compass"); V.x,V.y,V.z=clip.x,clip.y,clip.z; return V end,
      SetPos=function(e,i,m,v) assert(e=="hud" and m=="Compass"); clip.x,clip.y,clip.z=v.x,v.y,v.z end,
      RegisterEventSystemListener=function(t,s,e,f) L=function() t[f](t) end end}
    function press(k) assert(loadstring(CMDS[BINDS[k]]))() end
    function run(c) assert(loadstring(CMDS[c]))() end''')
    if broken: g.execute('UIAction.GetPos=function() return nil end')
    g.execute(src); return g, g.globals()
def ck(what, a, b): assert a == b, (what, a, b); print('ok  ', what)
g, G = new(); y = lambda: G.clip.y
ck('one key', dict(G.BINDS.items()), {'h': 'tc_toggle'}); ck('start: compass on', y(), 34)
G.press('h'); ck('H hides', y(), -5000); G.press('h'); ck('H shows', y(), 34); G.press('h'); ck('H hides again', y(), -5000)
G.clip.visible = False; G.clip.visible = True; ck('game switches visibility: stays away', y(), -5000)
G.L(); ck('load, HUD kept: stays away', y(), -5000)
g.execute('clip={x=12,y=34,z=0,visible=true}'); G.L(); ck('load, HUD rebuilt: hidden again', y(), -5000)
G.press('h'); ck('H brings the old place back', (G.clip.x, y()), (12, 34)); ck('visibility not touched', G.clip.visible, True)
G.L(); ck('load while on: on', y(), 34); G.run('tc_status')
ck('log lines fit the console', max(len(s) for s in G.LOG.values()) <= 80, True)
g, G = new(True); G.press('h'); G.L(); G.run('tc_status'); ck('clip not reachable: said in the log, no error', 'FAILED' in list(G.LOG.values())[1], True)
print(*G.LOG.values(), sep='\n')
