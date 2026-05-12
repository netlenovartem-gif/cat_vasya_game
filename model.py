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
        self.spells = []
        self.mana = 0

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

    def add_spell(self, spell):
        """Добавляет заклинание в список."""
        self.spells.append(spell)

    def cast_spell(self, index):
        """Использует заклинание по индексу, если хватает маны."""
        if index < 0 or index >= len(self.spells):
            raise IndexError("Некорректный индекс заклинания!")
        
        spell = self.spells[index]

        if self.mana < spell.mana_cost:
            raise ValueError(
                f"Недостаточно маны! Нужно {spell.mana_cost}, "
                f"доступно {self.mana}"
            )

        self.mana -= spell.mana_cost
        return spell.cast()


class Character(Unit):
    """Класс для персонажей."""

    def __init__(
            self, strength: float, dexterity: float, physique: float,
            wisdom: float, intelligence: float, charisma: float,
            character_class: str):
        super().__init__(strength, dexterity, physique, wisdom,
                         intelligence, charisma)
        self.character_class = character_class

        if (character_class != "warrior" 
                and character_class != "mage" 
                and character_class != "hunter"):
            raise Exception("Ошибка! Класс неизвестен!")
        
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.mana = self.calculate_max_mana()

    def calculate_max_health(self):
        """Переопределенный метод, возвращающий максимальное
        здоровье персонажа."""
        return int(self.physique*10 + self.strength//2)

    def calculate_damage(self):
        """Переопределенный метод, возвращающий урон от персонажа."""
        if self.character_class == "warrior":
            return int(self.strength*2.2 + self.physique//3)
        elif self.character_class == "mage":
            return int(self.intelligence*2.5 + self.wisdom//2)
        elif self.character_class == "hunter":
            return int(self.dexterity*1.9 + self.strength//3)
        else:
            raise Exception("Ошибка! Класс неизвестен!")

    def calculate_defense(self):
        """Переопределенный метод, возвращающий защиту персонажа."""
        if self.character_class == "warrior":
            return int(self.physique*1.8 + self.strength//4)
        elif self.character_class == "mage":
            return int(self.wisdom*1.3 + self.intelligence//6)
        elif self.character_class == "hunter":
            return int(self.dexterity*1.6 + self.physique//5)
        else:
            raise Exception("Ошибка! Класс неизвестен!")
        
    def calculate_max_mana(self):
        """Рассчитывает максимальную ману в зависимости от класса."""
        if self.character_class == "warrior":
            return int(self.intelligence + self.strength//2)
        elif self.character_class == "mage":
            return int(self.intelligence*3 + self.wisdom)
        elif self.character_class == "hunter":
            return int(self.dexterity*1.5 + self.wisdom//2)
        else:
            raise Exception("Ошибка! Класс неизвестен!")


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
        return int(self.physique*8 + self.strength//3)

    def calculate_damage(self):
        """Переопределенный метод, возвращающий урон от монстра."""
        return int(self.strength*2 + self.physique//5)

    def calculate_defense(self):
        """Переопределенный метод, возвращающий защиту монстра."""
        return int(self.physique*1.2 + self.strength//5)


class Spell(ABC):
    """Абстрактный класс для заклинаний."""

    def __init__(self, name: str, damage: float, mana_cost: float):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        """Возвращает урон от заклинания."""
        pass


class Fireball(Spell):
    """Огненный шар"""

    def __init__(self):
        super().__init__("Огненный шар", 35, 15)

    def cast(self):
        return self.damage
    

class IceLance(Spell):
    """Ледяное копьё."""

    def __init__(self):
        super().__init__("Ледяное копьё", 25, 10)

    def cast(self):
        return self.damage


class LightningBolt(Spell):
    """Разряд молнии."""

    def __init__(self):
        super().__init__("Разряд молнии", 40, 20)

    def cast(self):
        return self.damage