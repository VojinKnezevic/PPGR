import numpy as np

def A_to_H(p):
    return np.array([p[0], p[1], 1.0])

def line_through_the_points(p, q):
    return np.cross(p,q)

def intersection_of_lines(l1, l2):
    p = np.cross(l1, l2)
    if abs(p[2]) < 1e-9:  
        return p   # NE radimo normalizaciju
    return p / p[2]

def osmoteme(points):
    P1, P2, P3, P5, P6, P7, P8 = [A_to_H(p) for p in points]
    
    l56 = line_through_the_points(P5, P6)
    l12 = line_through_the_points(P1, P2)
    
    P = intersection_of_lines(l12, l56)
    p3 = line_through_the_points(P, P3)
    
    l37 = line_through_the_points(P3, P7)
    l26 = line_through_the_points(P2, P6)
    
    Q = intersection_of_lines(l37, l26)
    q8 = line_through_the_points(Q, P8)
    
    P4 = intersection_of_lines(p3, q8)
    
    if abs(P4[2]) < 1e-9:
        return P4   # beskonačna tačka u homogenim koordinatama
    return P4 / P4[2]
    
    
P1 = (690, 412)
P2 = (409, 675)
P3 = (140, 585)
P5 = (701, 197)
P6 = (394, 398)
P7 = (113, 331)
P8 = (465, 166)

P4 = osmoteme([P1, P2, P3, P5, P6, P7, P8])
print(P4)
print(np.round(P4).astype(int))
print(P4[:2])

