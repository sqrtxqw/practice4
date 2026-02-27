def main():
    xa, ya = map(float, input().split())
    xb, yb = map(float, input().split())
    
    t = ya / (ya + yb)
    xr = xa + t * (xb - xa)
    yr = 0.0
    
    print(f"{xr:.10f} {yr:.10f}")

if __name__ == "__main__":
    main()