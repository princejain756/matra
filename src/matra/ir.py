"""Stable intermediate representation for forensic glyph analysis."""
from dataclasses import dataclass
from enum import StrEnum


class RepairTier(StrEnum):
    TIER_A = "A"
    TIER_B = "B"
    TIER_C = "C"
    TIER_R = "R"


@dataclass(frozen=True)
class TextState:
    font_size: float
    char_spacing: float
    word_spacing: float
    horizontal_scaling: float
    leading: float
    rendering_mode: int
    rise: float


@dataclass(frozen=True)
class GlyphEvent:
    page_index: int
    resource_path: tuple[str, ...]
    font_ref: str
    source_code: bytes
    gid: int | None
    text_matrix: tuple[float, ...]
    current_transform: tuple[float, ...]
    origin: tuple[float, float]
    advance: tuple[float, float]
    paint_order: int
    text_state: TextState


@dataclass(frozen=True)
class SemanticCluster:
    unicode_nfc: str
    source_glyphs: tuple[GlyphEvent, ...]
    decoding_method: str
    ambiguous: bool
    ambiguity_reason: str | None = None


@dataclass(frozen=True)
class AcceptVerdict:
    S: bool
    U: bool
    G: bool
    V: bool
    X: bool
    P: bool
    reasons: tuple[str, ...] = ()

    @property
    def accepted(self) -> bool:
        return self.S and self.U and self.G and self.V and self.X and self.P
