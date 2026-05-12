from abc import ABC, abstractmethod


class Unit(ABC):
    """Базовый класс для всех существ."""

    def __init__(
            self, strength: float, dexterity: float, physique: float,
            wisdom: float, intelligence: float, charisma: float):
        self.strength = strength
        self.dexterity = dexterity
        self.physique = physique
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

    @abstractmethod
    def calculate_max_health(self):
        """Общий метод, возвращающий максимальное здоровье существа."""
        pass

    @abstractmethod
    def calculate_damage(self):
        """Общий метод, возвращающий урон от существа."""
        pass

    @abstractmethod
    def calculate_defense(self):
        """Общий метод, возвращающий защиту существа."""
        pass


class Character(Unit):
    """Класс для персонажей."""

    def __init__(
            self, strength: float, dexterity: float, physique: float,
            wisdom: float, intelligence: float, charisma: float):
        super().__init__(strength, dexterity, physique, wisdom,
                         intelligence, charisma)

    def calculate_max_health(self):
        """Переопределенный метод, возвращающий максимальное
        здоровье персонажа."""
        return int(self.physique*10 + self.strength/2)

    def calculate_damage(self):
        """Переопределенный метод, возвращающий урон от персонажа."""
        return int(self.strength*1.5 + self.dexterity/4)

    def calculate_defense(self):
        """Переопределенный метод, возвращающий защиту персонажа."""
        return int(self.physique*1.5 + self.dexterity/3)


class Monster(Unit):
    """Класс для монстров."""

    def __init__(
            self, strength: float, dexterity: float, physique: float,
            wisdom: float, intelligence: float, charisma: float):
        super().__init__(strength, dexterity, physique, wisdom,
                         intelligence, charisma)

    def calculate_max_health(self):
        """Переопределенный метод, возвращающий максимальное
        здоровье монстра."""
        return int(self.physique*8 + self.strength/3)

    def calculate_damage(self):
        """Переопределенный метод, возвращающий урон от монстра."""
        return int(self.strength*2 + self.physique/5)

    def calculate_defense(self):
        """Переопределенный метод, возвращающий защиту монстра."""
        return int(self.physique*1.2 + self.strength/5)