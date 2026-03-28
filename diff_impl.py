#!/usr/bin/env python3
"""Diff algorithm (Myers) — zero-dep."""

def diff(a, b):
    """Compute edit script using Myers diff algorithm."""
    n,m=len(a),len(b); max_d=n+m
    v={1:0}; trace=[]
    for d in range(max_d+1):
        trace.append(dict(v))
        for k in range(-d,d+1,2):
            if k==-d or (k!=d and v.get(k-1,0)<v.get(k+1,0)):
                x=v.get(k+1,0)
            else:
                x=v.get(k-1,0)+1
            y=x-k
            while x<n and y<m and a[x]==b[y]: x+=1; y+=1
            v[k]=x
            if x>=n and y>=m:
                return _backtrack(trace,a,b,n,m)
    return []

def _backtrack(trace,a,b,n,m):
    x,y=n,m; ops=[]
    for d in range(len(trace)-1,-1,-1):
        v=trace[d]; k=x-y
        if k==-d or (k!=d and v.get(k-1,0)<v.get(k+1,0)):
            prev_k=k+1
        else:
            prev_k=k-1
        prev_x=v[prev_k]; prev_y=prev_x-prev_k
        while x>prev_x and y>prev_y: x-=1; y-=1; ops.append(("=",a[x]))
        if x==prev_x and y>prev_y: y-=1; ops.append(("+",b[y]))
        elif y==prev_y and x>prev_x: x-=1; ops.append(("-",a[x]))
    ops.reverse(); return ops

def unified_diff(a_lines, b_lines, a_name="a", b_name="b"):
    ops=diff(a_lines,b_lines); lines=[f"--- {a_name}",f"+++ {b_name}"]
    for op,line in ops:
        if op=="=": lines.append(f" {line}")
        elif op=="+": lines.append(f"+{line}")
        elif op=="-": lines.append(f"-{line}")
    return "\n".join(lines)

if __name__=="__main__":
    a="ABCABBA"; b="CBABAC"
    ops=diff(list(a),list(b))
    print(f"Diff '{a}' -> '{b}':")
    for op,c in ops: print(f"  {op} {c}")
    # Line diff
    a_lines=["one","two","three","four"]; b_lines=["one","TWO","three","four","five"]
    print(f"\n{unified_diff(a_lines,b_lines)}")
