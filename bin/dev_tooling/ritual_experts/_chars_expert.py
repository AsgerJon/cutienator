"""CharsExpert says how text as C has it crosses: 'const char *'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import TypeExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Record = Dict[str, Any]
  Handed = Tuple[str, str, Tuple[str, str, str]]


class CharsExpert(TypeExpert):
  """
  Says how text as C has it crosses, 'const char *': as it is, and its
  word in the sigil is 'chars'. A function Python takes over hands it to
  Python as its address; see 'handOver'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('chars',)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def claims(self, written: str, plain: str) -> bool:
    """Claims 'const char *'."""
    return plain == 'const char *'

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says that the text crosses as it is."""
    return dict(kind='chars', word='chars')

  def handOver(
      self,
      name: str,
      written: str,
      passing: Record,
  ) -> Optional[Handed]:
    """
    Says how a function Python takes over in a cute class hands Python
    text as C has it: by its address, as it is, which may be no address;
    its word is 'address', so that Python is handed a whole number and
    reads the letters there itself. What Python makes of it, the text
    up to its zero byte ('chars') or bytes as many as a length after it
    says ('bytes'), is the cute function's to say; see
    'FunctionPlan.findHandedWords'. Giving text as C has it back is not
    written: Python would have to keep the letters alive after the
    call.
    """
    return written, name, ('address', 'chars', '')
