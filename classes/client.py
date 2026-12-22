class Client:
    def __init__(self, name, last_name, jmbg):
        self.name = name
        self.last_name = last_name
        self.jmbg = jmbg

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name == "":
            raise ValueError("Name is required field")
        self._name = name

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, last_name):
        if last_name == "":
            raise ValueError("Last name is required field")
        self._last_name = last_name

    @property
    def jmbg(self):
        return self._jmbg

    @jmbg.setter
    def jmbg(self, jmbg):
        if len(jmbg) != 13 or not jmbg.isdigit():
            raise ValueError("jmbg is wrong format")
        self._jmbg = jmbg
