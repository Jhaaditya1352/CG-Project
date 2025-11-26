import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
v0 = (0, 0, 0)
v1 = (1, 0, 0)
v2 = (1, 1, 0)
v3 = (0, 1, 0)
v4 = (0, 0, 1)
v5 = (1, 0, 1)
v6 = (1, 1, 1)
v7 = (0, 1, 1)
apex = (0.5, 0.5, 1.6) 
walls = [
 [v0, v1, v2, v3], 
 [v4, v5, v6, v7], 
 [v0, v1, v5, v4], 
 [v1, v2, v6, v5],
 [v2, v3, v7, v6], 
 [v3, v0, v4, v7],
 ]
roof = [
 [v4, v5, apex],
 [v5, v6, apex],
 [v6, v7, apex],
 [v7, v4, apex],
]
door = [[(0.02, 0.45, 0), (0.02, 0.55, 0), (0.02, 0.55, 0.5), (0.02, 0.45, 
0.5)]]
window = [[(0.02, 0.2, 0.7), (0.02, 0.35, 0.7), (0.02, 0.35, 0.85), 
(0.02, 0.2, 0.85)]]
fig = plt.figure(figsize=(6,6))
ax = fig.add_subplot(111, projection='3d')
ax.add_collection3d(Poly3DCollection(walls, 
facecolors='lightgray', edgecolors='k', linewidths=0.7, alpha=1.0))
ax.add_collection3d(Poly3DCollection(roof, 
facecolors='saddlebrown', edgecolors='k', linewidths=0.7, 
alpha=1.0))
ax.add_collection3d(Poly3DCollection(door, facecolors='sienna', 
edgecolors='k', linewidths=0.6))
ax.add_collection3d(Poly3DCollection(window, 
facecolors='skyblue', edgecolors='k', linewidths=0.6, alpha=0.9))
ax.set_xlim(-0.2, 1.2)
ax.set_ylim(-0.2, 1.2)
ax.set_zlim(0, 1.8)
ax.set_box_aspect([1,1,0.9]) 
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.view_init(elev=25, azim=30) 
plt.title("Muvva gopiraju ,Alladi srikanth,Aditya kumar\n 3D House")
plt.tight_layout()
plt.show()