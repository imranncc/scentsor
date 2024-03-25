"""Independent fourth-order integration with exact command boundaries."""
from math import sqrt


def rates(p, u, state):
    x,y,z = state
    limited = y / sqrt(1 + (p.compression*y)**2)
    return ((u-x-p.feedback*y)/p.a, (x-y)/p.b, (limited-z)/p.persistence)


def integrate(p, segments, subdivisions=64):
    if type(subdivisions) is not int or not 4 <= subdivisions <= 4096:
        raise ValueError('use 4 to 4096 steps per segment')
    x=y=z=t=0.
    for segment in segments:
        h = segment.width/subdivisions
        u = segment.command
        for _ in range(subdivisions):
            a,b,c = rates(p,u,(x,y,z))
            d,e,f = rates(p,u,(x+h*a/2,y+h*b/2,z+h*c/2))
            g,i,j = rates(p,u,(x+h*d/2,y+h*e/2,z+h*f/2))
            k,l,m = rates(p,u,(x+h*g,y+h*i,z+h*j))
            x += h*(a+2*d+2*g+k)/6
            y += h*(b+2*e+2*i+l)/6
            z += h*(c+2*f+2*j+m)/6
        t += segment.width
        yield t,x,y,z
