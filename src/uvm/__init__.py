"""Assembler and interpreter for the educational virtual machine."""

from .assembler import assemble, encode
from .interpreter import execute

__all__ = ["assemble", "encode", "execute"]
