from dataclasses import dataclass
from typing import Optional

@dataclass
class Livro:
    titulo: str
    autor: str
    ano: Optional[int] = None

    def to_dict(self) -> dict:
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "ano": self.ano,
        }
