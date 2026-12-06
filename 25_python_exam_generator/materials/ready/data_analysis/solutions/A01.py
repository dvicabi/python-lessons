import numpy as np

def assign_centers(points, centers):
    points = np.asarray(points, dtype=float)
    centers = np.asarray(centers, dtype=float)
    differences = points[:, None, :] - centers[None, :, :]
    squared_distances = np.sum(differences * differences, axis=2)
    assignment = np.argmin(squared_distances, axis=1)
    counts = np.bincount(assignment, minlength=centers.shape[0])
    return squared_distances, assignment, counts
