import math

def visviva(gravconst: float, centralMass:float, orbitMass:float, radius:float, smaxis:float) -> float: 
    """
    gravconst: Graviational constant 
    centralMass: Mass of the central body
    orbitMass: Mass of the orbiting body
    radius: Orbit radius at initial point
    smaxis: Semji-major axis of the orbit
    """
    u = gravconst * (centralMass + orbitMass)    # Standard gravitational parameter
    v = math.sqrt(u * ((2/radius) - (1/smaxis))) # Vis-viva equation
    return v
