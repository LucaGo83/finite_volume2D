import gmsh

gmsh.initialize()
gmsh.model.add("domaine_L")

lc = 0.01

# 1. Sommets du L
p1 = gmsh.model.geo.addPoint(0.0, 0.0, 0.0, lc)
p2 = gmsh.model.geo.addPoint(1.0, 0.0, 0.0, lc)
p3 = gmsh.model.geo.addPoint(1.0, 0.5, 0.0, lc)
p4 = gmsh.model.geo.addPoint(0.5, 0.5, 0.0, lc)
p5 = gmsh.model.geo.addPoint(0.5, 1.0, 0.0, lc)
p6 = gmsh.model.geo.addPoint(0.0, 1.0, 0.0, lc)

# 2. Segments
l1 = gmsh.model.geo.addLine(p1, p2)  # Bas
l2 = gmsh.model.geo.addLine(p2, p3)  # Droite bas
l3 = gmsh.model.geo.addLine(p3, p4)  # Coin rentrant horizontal
l4 = gmsh.model.geo.addLine(p4, p5)  # Coin rentrant vertical
l5 = gmsh.model.geo.addLine(p5, p6)  # Haut
l6 = gmsh.model.geo.addLine(p6, p1)  # Gauche

# 3. Surface
contour = gmsh.model.geo.addCurveLoop([l1, l2, l3, l4, l5, l6])
surface = gmsh.model.geo.addPlaneSurface([contour])

gmsh.model.geo.synchronize()

# 4. IMPORTANT : Définition des Groupes Physiques (Labels FreeFEM)
# Si aucun groupe physique n'est défini, Gmsh n'exporte pas les éléments dans le .msh
gmsh.model.addPhysicalGroup(1, [l3], tag=1) 
gmsh.model.addPhysicalGroup(1, [l4], tag=2) 
gmsh.model.addPhysicalGroup(
    1, [l1, l2,  l5, l6], tag=3
)  # Label 2 : reste du bord
gmsh.model.addPhysicalGroup(2, [surface], tag=10)  # Label 10 : région intérieure

# 5. Algorithme Delaunay + Format MSH 2.2 obligatoire pour FreeFEM
gmsh.option.setNumber("Mesh.Algorithm",5) 
gmsh.option.setNumber("Mesh.Smoothing", 0) #Commenter pour avoir un maillage non Delaunay (pour des maillages fins)
gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)

gmsh.model.mesh.generate(2)
gmsh.write("domaine_L.msh")

gmsh.finalize()