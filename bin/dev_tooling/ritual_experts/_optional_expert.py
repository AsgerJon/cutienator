"""OptionalExpert says how 'std::optional' of a number, an enum, a
combination of flags or a value of a class crosses: as the value, or
as nothing."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import CppText, TypeExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]


class OptionalExpert(TypeExpert):
  """
  Says how a value that may be there or not crosses, 'std::optional<T>'
  of C++, where 'T' is a number, an enum, a combination of flags, a
  span of time or a value of a class, as
  'std::optional<QFile::Permissions>' or 'std::optional<QSize>'. Python
  has it as the value itself, or None where there is none.

  Either way it crosses as an address, its word in the sigil
  'address', and no address is no value:

  - A number, an enum, a combination or a span of time (the number of
    its steps) crosses as the address of a number of C++ as wide as
    any: 'double' for a number counted in fractions, 'bool' for
    'bool', 'unsigned long long' for a number with no sign and 'long
    long' for any other. The ritual taking one
    makes the value of the number there. The ritual giving one keeps
    the number in a place of its own, one for each ritual and thread,
    and gives its address: Python reads it at once, so nothing is left
    to remove.
  - A value of a class crosses as the address of an object of the
    class: the ritual taking one makes the value of a copy of it, and
    the ritual giving one makes a copy with 'new', which Python owns,
    as 'ValueExpert' does.

  Of every other type, 'HeldValueExpert' holds the 'std::optional'
  whole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What 'std::optional' begins with, as the compiler writes it.
  __optional_start__ = 'std::optional<'
  #  The kinds of the types inside that cross so.
  __inner_kinds__ = ('number', 'enum', 'flags', 'duration', 'value')
  #  The numbers counted in fractions.
  __fraction_types__ = ('float', 'double', 'long double')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('optional',)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _findInside(cls, cppType: str) -> Optional[str]:
    """Gives the type inside 'std::optional<...>', as 'QSize', or None
    for any other type."""
    bare = CppText.stripReadOnly(cppType.strip()).strip()
    if bare.endswith('&'):
      bare = bare[:-1].strip()
    start = cls.__optional_start__
    if not bare.startswith(start) or not bare.endswith('>'):
      return None
    inside = bare[len(start):-1].strip()
    depth = 0
    for letter in inside:
      depth += {'<': 1, '>': -1}.get(letter, 0)
      if depth < 0 or (letter == ',' and depth == 0):
        return None
    return inside if depth == 0 and inside else None

  def _findInner(self, written: str, plain: str) -> Optional[Record]:
    """Gives how the type inside crosses, as 'RitualGenerator' passes
    it alone, or None where it is of no kind this expert takes."""
    innerWritten = self._findInside(written)
    innerPlain = self._findInside(plain)
    if innerWritten is None or innerPlain is None:
      return None
    inner = self.getGenerator()._findPassing(innerWritten, innerPlain)
    if inner is None or inner['kind'] not in self.__inner_kinds__:
      return None
    if inner['kind'] != 'value' and not inner['word']:
      return None
    if inner['kind'] == 'number' and inner['className'] == 'char':
      return None
    generator = self.getGenerator()
    return dict(
        inner, written=innerWritten,
        plain=generator._followAliases(innerPlain))

  def claims(self, written: str, plain: str) -> bool:
    """Claims 'std::optional' of a number, an enum, a combination of
    flags or a value of a class."""
    return self._findInner(written, plain) is not None

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """
    Says how the value crosses: 'className', the 'std::optional' as
    C++ writes it; 'inner', how the type inside crosses alone, with
    'written' and 'plain'; 'held', the number of C++ a number, an enum
    or a combination crosses as, or '' for a value of a class.
    """
    inner = self._findInner(written, plain)
    className = 'std::optional<%s>' % inner['written']
    held = ''
    if inner['kind'] == 'number':
      number = inner['className']
      if number in self.__fraction_types__:
        held = 'double'
      elif number == 'bool':
        held = 'bool'
      elif number.startswith('unsigned'):
        held = 'unsigned long long'
      else:
        held = 'long long'
    elif inner['kind'] == 'duration':
      held = 'double' if inner['word'] == 'double' else 'long long'
    elif inner['kind'] in ('enum', 'flags'):
      held = 'long long'
    return dict(
        kind='optional', word='address', className=className,
        inner=inner, held=held)

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """The value is made of what lies at the address, or is none where
    there is no address."""
    inner, optional = passing['inner'], passing['className']
    if inner['kind'] == 'value':
      valueName = inner['className']
      handed = '%s ? %s(*%s) : %s()' % (name, optional, name, optional)
      return 'const %s *' % valueName, handed, (valueName,)
    if inner['kind'] == 'flags':
      flags = inner['className']
      made = '%s::fromInt(static_cast<%s::Int>(*%s))' % (flags, flags, name)
    elif inner['kind'] == 'duration':
      made = '%s(*%s)' % (inner['className'], name)
    else:
      made = 'static_cast<%s>(*%s)' % (inner['written'], name)
    handed = '%s ? %s(%s) : %s()' % (name, optional, made, optional)
    return 'const %s *' % passing['held'], handed, ()

  def writeGiven(self, given: str, giving: Record) -> Given:
    """
    The value goes back as an address, or as none where there is none:
    a copy of a value of a class made with 'new'; a number in the
    place each ritual keeps for it.
    """
    inner, optional = giving['inner'], giving['className']
    if inner['kind'] == 'value':
      valueName = inner['className']
      opening = '\n'.join((
          'return [](%s given) -> %s * {' % (optional, valueName),
          '    return given ? new %s(std::move(*given)) : nullptr;' % (
              valueName,),
          '  }('))
      return '%s *' % valueName, opening, '));', (valueName,)
    held = giving['held']
    if inner['kind'] == 'flags':
      number = 'static_cast<%s>(given->toInt())' % held
    elif inner['kind'] == 'duration':
      number = 'static_cast<%s>(given->count())' % held
    else:
      number = 'static_cast<%s>(*given)' % held
    #  The place stands in the exported function itself, which the
    #  lambda reaches without taking it: a static inside the lambda would
    #  be exported with it on Windows, which refuses a thread_local one.
    opening = '\n'.join((
        'static thread_local %s held;' % held,
        '  return [](const %s &given) -> %s * {' % (optional, held),
        '    if (!given) return nullptr;',
        '    held = %s;' % number,
        '    return &held;',
        '  }('))
    return '%s *' % held, opening, '));', ()
