from dataclasses import dataclass

from sortedcontainers import SortedDict # type: ignore

@dataclass
class X:
    age: int
    name: str

xs: SortedDict = SortedDict({10:X(10,"A"),15:X(15,"A"),
                             9:X(9,"A"), 100:X(100, "A")})
print(xs.values())
for x in xs.irange(8,11):# type: ignore
    print(xs[x])# type: ignore