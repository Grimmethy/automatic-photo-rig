import build123d as bd
w = 10.0
h = 10.0
with bd.BuildPart() as result:
    with bd.Locations((w/2, w/2, 0)):
        bd.Cylinder(w/2, h, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
if "show_object" in locals():
    show_object(result.part.wrapped, name="cyl")
