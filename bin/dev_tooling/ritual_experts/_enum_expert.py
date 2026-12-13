"""EnumExpert says how an enum crosses: as the number it is kept as."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import CppText, NumberExpert, TypeExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]
  Handed = Tuple[str, str, Tuple[str, str, str]]
  HandedBack = Tuple[str, Tuple[str, str, str], str]


class EnumExpert(TypeExpert):
  """
  Says how an enum crosses, as 'Qt::TimerType': as the number type it
  is kept as, and by that number's word in the sigil. An enum kept as a
  type that is no number cannot be passed.

  An enum Qt takes or gives to be read only, as 'const
  QLocale::Language &', crosses the same way: the ritual takes and
  gives the enum itself, which C++ hands Qt's reference to. The
  compiler's records hold no type behind such a reference, so the enum
  is found by its name, as 'NumberExpert' finds a number.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('enum',)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findEnumName(self, plain: str) -> str:
    """
    Gives the enum a type hands around as a copy, every second name
    followed: 'QLocale::Language' for 'QLocale::Language', 'const
    QLocale::Language' and 'const QLocale::Language &'. Gives '' for any
    other type, as 'QLocale::Language &', which the function may
    change, and for an enum Python has nothing for; see
    'RitualGenerator._getTypeTables'.
    """
    generator = self.getGenerator()
    enumName = generator._followAliases(CppText.stripReadOnly(plain))
    if enumName in generator._getTypeTables()['enums']:
      return enumName
    return ''

  def claims(self, written: str, plain: str) -> bool:
    """Claims every enum Python has something for, also taken to be
    read only; see 'findEnumName'."""
    return True if self.findEnumName(plain) else False

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says how the enum crosses, with its name as 'enumName', or None
    for one kept as a type that is no number."""
    generator = self.getGenerator()
    enumName = self.findEnumName(plain)
    tables = generator._getTypeTables()
    fixedWritten, fixedPlain = tables['enumTypes'].get(
        enumName, ('int',) * 2)
    fixedPlain = generator._followAliases(fixedPlain)
    if fixedPlain not in NumberExpert.getNumberTypes():
      return None
    word = NumberExpert.findNumberWord(fixedWritten, fixedPlain)
    return dict(kind='enum', word=word, enumName=enumName)

  @staticmethod
  def _findOwnType(written: str) -> str:
    """Gives the type the ritual itself takes or gives for the enum: as
    the header writes it, without the 'const' and '&' of a reference,
    which no C function can take or give."""
    if written.endswith('&'):
      return CppText.stripReadOnly(written)
    return written

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """The enum is taken as itself, and handed Qt as it is."""
    return self._findOwnType(written), name, ()

  def writeGiven(self, given: str, giving: Record) -> Given:
    """The enum goes back as itself, a copy of one Qt gives by
    reference."""
    return self._findOwnType(given), 'return ', ');', ()

  def handOver(
      self,
      name: str,
      written: str,
      passing: Record,
  ) -> Optional[Handed]:
    """The enum goes to Python as its number."""
    enumName = CppText.stripReadOnly(written)
    return 'int', 'static_cast<int>(%s)' % name, ('int', 'enum', enumName)

  def handBack(self, written: str, giving: Record) -> Optional[HandedBack]:
    """The number Python gives is made the enum again, named without
    the 'const' of one given as 'const Qt::Orientation', as 'handOver'
    names it. A function giving a reference to the enum it keeps, as
    'const Qt::Orientation &', cannot give one made for the call."""
    if '&' in written:
      return None
    enumName = CppText.stripReadOnly(written)
    given = 'static_cast<%s>(cuteGiven)' % enumName
    return 'int', ('int', 'enum', enumName), given
