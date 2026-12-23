class Planet:
    def __init__(self, name, planet_type, star):

        if (not isinstance(name, str) or
            not isinstance(planet_type, str) or
            not isinstance(star, str)):
            raise TypeError("name, planet type, and star must be strings")
        
        if name == "" or planet_type == "" or star == "":
            raise ValueError("name, planet_type, and star must be non-empty strings")
    
        self.name = name
        self.planet_type = planet_type
        self.star = star

    def orbit():
        return f"{name} is orbitting around {star}..."