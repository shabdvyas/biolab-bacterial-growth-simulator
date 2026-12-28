import math
def simulate(n0=1000,rate=0.9,capacity=1e9,hours=14):
    print(f"Start {n0} cells, growth rate {rate}/h, capacity {capacity:g}")
    print(f"Doubling time in exponential phase: {math.log(2)/rate*60:.0f} minutes")
    for h in range(hours+1):
        n=capacity/(1+((capacity-n0)/n0)*math.exp(-rate*h))
        bar="#"*int(math.log10(max(n,1))*4)
        print(f" h={h:2d} population={n:12.0f} {bar}")
def main():
    simulate(); print(); simulate(n0=100,rate=0.4,capacity=1e8,hours=20)
if __name__=="__main__": main()
