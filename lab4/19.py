import math

def solve():
    try:
        r = float(input().strip())
        x1, y1 = map(float, input().split())
        x2, y2 = map(float, input().split())
        
        # Basic distances
        dist_sq = (x2 - x1)**2 + (y2 - y1)**2
        dist_ab = math.sqrt(dist_sq)
        
        # Check if direct path is possible
        # Distance from origin to line AB
        cross_product = abs(x1 * y2 - y1 * x2)
        h = cross_product / dist_ab
        
        # Check if origin projection is within segment AB using dot products
        dot1 = (x2 - x1) * (-x1) + (y2 - y1) * (-y1)
        dot2 = (x1 - x2) * (-x2) + (y1 - y2) * (-y2)
        
        if h >= r or dot1 <= 0 or dot2 <= 0:
            print(f"{dist_ab:.10f}")
        else:
            # Path is blocked by the circle
            oa = math.sqrt(x1**2 + y1**2)
            ob = math.sqrt(x2**2 + y2**2)
            
            # Lengths of tangents
            s1 = math.sqrt(oa**2 - r**2)
            s2 = math.sqrt(ob**2 - r**2)
            
            # Angles
            gamma = math.acos(max(-1, min(1, (x1*x2 + y1*y2) / (oa*ob))))
            alpha = math.acos(r / oa)
            beta = math.acos(r / ob)
            
            theta = gamma - alpha - beta
            arc_len = r * theta
            
            print(f"{(s1 + s2 + arc_len):.10f}")
            
    except (EOFError, ValueError):
        pass

solve()
