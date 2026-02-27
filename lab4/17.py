import math

def segment_in_circle_length(R, x1, y1, x2, y2):
    # Vector from P1 to P2
    dx = x2 - x1
    dy = y2 - y1
    seg_len_sq = dx*dx + dy*dy
    seg_len = math.sqrt(seg_len_sq)
    
    # Distances squared from origin
    d1_sq = x1*x1 + y1*y1
    d2_sq = x2*x2 + y2*y2
    
    # Both endpoints inside circle
    if d1_sq <= R*R and d2_sq <= R*R:
        return seg_len
    
    # Solve quadratic a t^2 + b t + c = 0 for t in [0,1]
    a = seg_len_sq
    b = 2 * (x1*dx + y1*dy)
    c = d1_sq - R*R
    
    # If segment is a point
    if a == 0:
        return 0.0 if d1_sq > R*R else 0.0  # point outside -> 0, inside -> 0 length
    
    disc = b*b - 4*a*c
    if disc < 0:
        return 0.0  # no intersection
    
    sqrt_disc = math.sqrt(disc)
    t1 = (-b - sqrt_disc) / (2*a)
    t2 = (-b + sqrt_disc) / (2*a)
    
    # Sort t values
    t_enter = min(t1, t2)
    t_exit = max(t1, t2)
    
    # Clip to [0,1]
    t_enter = max(0.0, t_enter)
    t_exit = min(1.0, t_exit)
    
    if t_exit <= t_enter:
        return 0.0
    
    return seg_len * (t_exit - t_enter)

def main():
    R = float(input().strip())
    x1, y1 = map(float, input().split())
    x2, y2 = map(float, input().split())
    
    length = segment_in_circle_length(R, x1, y1, x2, y2)
    print(f"{length:.10f}")

if __name__ == "__main__":
    main()
