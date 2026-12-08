"""Matra forensic foundation for supported Indic PDF diagnosis."""
from .forensics import diagnose_pdf
from .ir import AcceptVerdict, GlyphEvent, RepairTier, SemanticCluster, TextState

__all__ = ["AcceptVerdict", "GlyphEvent", "RepairTier", "SemanticCluster", "TextState", "diagnose_pdf"]
