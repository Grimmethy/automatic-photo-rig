import build123d as bd
w = 10.0
d = 10.0
h = 10.0
with bd.BuildPart() as result:
    bd.Box(w, d, h, align=(bd.Align.MIN,)*3)
if "show_object" in locals():
    show_object(result.part.wrapped, name="box")
