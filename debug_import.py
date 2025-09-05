import asteroidfield, sys
print("module:", asteroidfield)
print("attrs:", [n for n in dir(asteroidfield) if n.startswith("Ast")])
print("file:", asteroidfield.__file__)
print("version:", sys.version)