"""Writes one page per piece of the machine to docs/parts/, with a dimensioned drawing for each made part. Sizes come from rig.py, never typed here."""
import sys; from pathlib import Path; HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import rig
OUT=HERE.parent/'docs/parts'
# made parts: id: (section, quantity rule, suggested material, job, fits with, still to design). Quantity None = counted from the drawing.
MADE={
'rack wall':('Rack',None,'plywood or printed in halves','Stands upright and carries the ledges on both sides.','rack floor, tile ledge','slots or screws into the floor'),
'rack floor':('Rack',None,'plywood','Holds the rack walls at an even spacing and square.','rack wall','slots for the walls, screws to the counter'),
'tile ledge':('Rack',None,'printed','Holds one side of a tile and leaves the middle open for the fork.','rack wall, tile','lead-in edge that centres the tile, a low stop so a person cannot push a tile through to the machine, screw holes'),
'tile':('Rack',None,'plywood, acrylic or printed','The square every miniature stands on. The machine only ever touches the tile.','tile ledge, fork prong, turntable hub','grip surface, a printed code to tell tiles apart, a feature that locates it on the hub'),
'track board':('Track and frame',None,'plywood strip','Flat, straight base for the floor track and the belt.','floor track, end post','screws, shims for an uneven counter'),
'end post':('Track and frame',None,'aluminium profile, 1 inch','Holds up the top beam at each end.','post foot, top beam','brackets'),
'post foot':('Track and frame',None,'aluminium or printed','Keeps an end post upright and screws it down.','end post','screw holes, brace'),
'top beam':('Track and frame',None,'aluminium profile, 1 inch','Steers the top of the mast. It carries no weight.','end post, top guide','joint, if bought in two lengths'),
'belt clamp':('Track and frame',2,'printed','Holds each end of the travel belt and tightens it.','drive belt, track board','everything: not drawn yet'),
'base carriage plate':('Lift',None,'aluminium plate','Rides on the floor track and carries the mast and the travel motor.','rails and blocks, mast, motors','holes for blocks, motor and mast; belt rollers'),
'mast':('Lift',None,'aluminium profile, 2 x 2 inch','The upright the lift climbs.','base carriage plate, rails and blocks, top guide','foot bracket'),
'top guide':('Lift',None,'printed, with small rollers','Runs along both sides of the top beam and keeps the mast from leaning.','top beam, mast','rollers and adjustment'),
'lift motor bracket':('Lift',None,'aluminium or printed','Holds the lift motor at the top of the mast.','motors, lift screw and nut, mast','holes, bearing'),
'lift plate':('Lift',None,'aluminium plate','Moves up and down on the mast and carries the fork.','rails and blocks, fork arm, lift nut bracket','holes'),
'lift nut bracket':('Lift',None,'printed','Joins the lift plate to the nut on the screw.','lift plate, lift screw and nut','shape around the nut'),
'fork arm':('Fork',None,'aluminium plate','Shelf under the tile that carries the fork slide.','lift plate, rails and blocks, fork motor bracket','joint to the lift plate, holes'),
'fork plate':('Fork',None,'aluminium plate','Slides in and out and holds the two prongs.','fork prong, rails and blocks','holes, belt clamp'),
'fork prong':('Fork',None,'aluminium flat bar, 1/2 x 1/4 inch','Slides under a tile and lifts it.','fork plate, tile','screw holes, rounded tips, grip pads, sensor for "tile is on the fork"'),
'fork motor bracket':('Fork',None,'printed','Holds the fork motor beside the fork.','fork arm, motors','shape, slots to tighten the belt'),
'fork idler holder':('Fork',1,'printed','Holds the free pulley at the back end of the fork belt.','fork arm, belts and pulleys','everything: not drawn yet'),
'turntable base':('Photo station',None,'plywood or printed','Fixes the turntable to the counter.','weight sensor','screw holes'),
'turntable motor plate':('Photo station',None,'aluminium or printed','Carries the turntable motor and rests only on the weight sensor.','weight sensor, motors','holes'),
'turntable hub':('Photo station',None,'printed','Turns the tile. Narrow enough for the prongs to pass on both sides.','motors, tile','shaft clamp, feature that locates the tile'),
'backdrop':('Photo station',None,'white board, swappable','Plain background; a decorated one can take its place.','light holder','slide-in holder, floor piece'),
'light holder':('Photo station',3,'printed','Holds a light and its diffuser.','lights, backdrop','everything: not drawn yet'),
'camera post':('Photo station',None,'aluminium profile, 1 inch','Stands the camera in front of the turntable.','camera bracket','foot, height marks for the three shooting modes'),
'camera bracket':('Photo station',None,'printed','Holds the camera at an adjustable height and distance.','camera, camera post','camera screw, tilt'),
'switch mount':('Electronics',4,'printed','Holds a switch at the start of each movement.','switches and sensors','everything: not drawn yet'),
'control box':('Electronics',1,'printed or bought box','Houses the control board and power supply.','control board, power supply','everything: not drawn yet')}
# bought parts: id: (section, quantity, what it must do, drawing groups it covers)
BUY={
'motors':('Drives',4,'Size 17 stepper motors: travel, lift, fork, turntable. The hardest job needs about 0.07 Nm; a common one holds about 0.4 Nm. Drawn 1.34 in (34 mm) long.',['motor']),
'rails and blocks':('Drives',4,'12 mm miniature linear rails: two of 75.6 in (1920 mm, may be joined) for travel, 19.7 in (500 mm) for the lift, 7.9 in (200 mm) for the fork, with 7 long blocks.',['floor track','mast rail','fork rail','linear block']),
'belts and pulleys':('Drives',2,'2 mm pitch toothed belt: a fixed one along the floor track, a small loop for the fork.',['drive belt']),
'lift screw and nut':('Drives',1,'8 mm screw with 2 mm pitch, 500 mm long, so the fork stays up when the power goes off.',['lift screw']),
'weight sensor':('Photo station',1,'Bar load cell with amplifier. It weighs the piece while it stands on the turntable; range 2 kg or more, because it also carries the motor and tile.',['weight sensor']),
'camera':('Photo station',1,'USB, 10 MP or more, autofocus, sharp at about 10 to 12 inches, controllable from Linux.',['camera']),
'lights':('Photo station',3,'Same colour temperature, dimmable, no flicker, with diffusers.',['light']),
'control board':('Electronics',1,'Drives four stepper motors and reads the switches, like the board of a 3D printer.',[]),
'power supply':('Electronics',1,'24 V, closed case, sized once the motors are chosen.',[]),
'switches and sensors':('Electronics',5,'One switch at the start of each of the four movements, and one sensor for a tile on the fork.',[]),
'cable chain':('Electronics',1,'Guides the cables along the travel and up the mast.',[]),
'stop button':('Electronics',1,'Cuts motor power at once, within reach of the operator.',[])}
ASM={'whole machine':'How the sections stand together, and the order to build them.','rack':'Walls, ledges, floor and tiles.','track and frame':'Track board, floor track, posts and top beam.','lift':'Base carriage, mast, screw and lift plate.','fork':'Arm, slide, prongs and fork motor.','photo station':'Turntable, weight sensor, backdrop, lights and camera.','wiring':'Control box, motors, switches, sensor and stop button.'}
slug=lambda s:s.replace(' ','-')
def drawn(g): return [p for p in rig.P if p['g']==g]
def size(g):
    s={(round(p['w'],3),round(p['d'],3),round(p['h'],3)) for p in drawn(g)}
    if len(s)>1: raise SystemExit(f'{g}: drawn in {len(s)} different sizes, needs one page each')
    return s.pop() if s else None
def problems():
    known=set(MADE)|{g for b in BUY.values() for g in b[3]}|{'example'}; g={p['g'] for p in rig.P}
    return [f'no page for {x}' for x in sorted(g-known)]+[f'{k}: not in the drawing and not marked so' for k,m in MADE.items() if k not in g and 'not drawn yet' not in m[5]]
def picture(g,path):
    from PIL import Image,ImageDraw,ImageFont
    w,d,h=size(g); cyl=drawn(g)[0]['k']=='cyl'; im=Image.new('RGB',(1200,620),'white'); D=ImageDraw.Draw(im); F=ImageFont.load_default
    for i,(t,a,b,rnd) in enumerate((('Front',w,h,False),('Side',d,h,False),('From above',w,d,cyl))):
        x0=60+i*385; s=min(260/a,330/b); A,B=max(a*s,3),max(b*s,3); x,y=x0+(290-A)/2,120+(330-B)/2; D.text((x0+145,50),t,font=F(26),fill='black',anchor='mm')
        (D.ellipse if rnd else D.rectangle)([x,y,x+A,y+B],outline='black',width=3,fill='#e6edf3')
        D.line([x,y+B+22,x+A,y+B+22],fill='#b00020',width=2); D.text((x+A/2,y+B+44),f'{a:g} in ({a*25.4:.1f} mm)',font=F(20),fill='#b00020',anchor='mm')
        D.line([x-14,y,x-14,y+B],fill='#b00020',width=2); D.text((x0+145,94),f'height in view {b:g} in ({b*25.4:.1f} mm)',font=F(18),fill='#b00020',anchor='mm')
    D.text((30,580),'Each view has its own scale. Outside size only: holes are not designed yet.',font=F(18),fill='#555555'); im.save(path)
def main(pics=True):
    bad=problems()
    if bad: raise SystemExit('\n'.join(bad))
    OUT.mkdir(parents=True,exist_ok=True); idx='# Pages\n\nOne page per piece. Written by `cad/pages.py`; change sizes in `cad/rig.py`, texts in `cad/pages.py`.\n'
    idx+=f'\n{len(MADE)} made parts, {len(BUY)} bought parts, {len(ASM)} assembly pages: {len(MADE)+len(BUY)+len(ASM)} in all.\n\n## Made parts\n\n| Page | Section | Number | Size (in) | State |\n|---|---|---|---|---|\n'
    for k,(sec,q,mat,job,fits,todo) in MADE.items():
        s=size(k); n=q or len(drawn(k)); sz=' x '.join(f'{v:g}' for v in s) if s else 'to be drawn'; f='made-'+slug(k)
        t=f'# {k.capitalize()}\n\n{job}\n\n| | |\n|---|---|\n| Section | {sec} |\n| Number needed | {n} |\n| Outside size, width x depth x height | {sz}{" in" if s else ""} |\n| Suggested material | {mat} (not chosen) |\n| Fits with | {fits} |\n| Still to design | {todo} |\n'
        if s:
            t+=f'\n![Drawing](img/{slug(k)}.png)\n'
            if pics: (OUT/'img').mkdir(exist_ok=True); picture(k,OUT/'img'/(slug(k)+'.png'))
        (OUT/(f+'.md')).write_text(t); idx+=f'| [{k}]({f}.md) | {sec} | {n} | {sz} | {"outside size drawn" if s else "not drawn yet"} |\n'
    idx+='\n## Bought parts\n\n| Page | Section | Number |\n|---|---|---|\n'
    for k,(sec,n,need,_) in BUY.items():
        (OUT/f'buy-{slug(k)}.md').write_text(f'# {k.capitalize()}\n\n| | |\n|---|---|\n| Section | {sec} |\n| Number needed | {n} |\n| Must do | {need} |\n| Chosen product | none yet |\n| Price | none yet |\n'); idx+=f'| [{k}](buy-{slug(k)}.md) | {sec} | {n} |\n'
    idx+='\n## Assembly\n\n| Page | Shows |\n|---|---|\n'
    for k,v in ASM.items(): (OUT/f'assembly-{slug(k)}.md').write_text(f'# {k.capitalize()}\n\n{v}\n\nSteps: not written yet. They follow once the holes and screws are designed.\n'); idx+=f'| [{k}](assembly-{slug(k)}.md) | {v} |\n'
    (OUT/'README.md').write_text(idx); print(len(MADE),len(BUY),len(ASM),'pages')
if __name__=='__main__': main()
