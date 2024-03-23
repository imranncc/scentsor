"""Fixed scenario families for testing three observation policies."""
from dataclasses import dataclass
from .background import measure
from .display import readout
from .history import paths


@dataclass(frozen=True)
class Scene:
    name: str
    lag: tuple
    ambient: tuple
    reference: tuple
    missing: tuple = ()


BASE = (0.5,2)
REFERENCE = (
    Scene('clean',BASE,(0,)*4,(0,)*4),
    Scene('fixed',BASE,(8,)*4,(8,)*4),
    Scene('drift',BASE,(2,5,8,11),(2,5,8,11)))
CHALLENGE = (
    Scene('offset',BASE,(4,8,12,16),(7,10,10,13)),
    Scene('gap',BASE,(4,8,12,16),(7,10,10,13),(2,)),
    Scene('reversed',BASE[::-1],(4,8,12,16),(7,10,10,13)),
    Scene('off grid',(1,3),(4,8,12,16),(7,10,10,13)))


def panel(scene):
    for p in paths():
        pairs = measure(readout(p,scene.lag),scene.ambient,scene.reference)
        observed = tuple(None if i in scene.missing else raw.value
                         for i,(raw,_,_) in enumerate(pairs))
        yield p, observed, scene.reference
