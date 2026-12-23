"""
RitualPlaces reads off the name of a ritual which classes of Qt it takes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23 (the ledger's P222); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import os
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Places = Optional[Tuple[str, Tuple[str, ...]]]


class RitualPlaces:
  """
  Reads the name of a ritual, which has in it the name C++ gives the
  function of Qt the ritual runs: the class of that function, and the type of
  each argument. 'ritual_ZN11QThreadPool5startEP9QRunnablei' runs
  'QThreadPool::start(QRunnable *, int)'.

    RitualPlaces.typesOf('ritual_ZN11QThreadPool5startEP9QRunnablei')
    #  ('QThreadPool', ('QRunnable*', 'int'))
    RitualPlaces.classAt('ritual_ZN11QThreadPool5startEP9QRunnablei', 1, 3)
    #  'QRunnable'

  A cute object standing for two objects of C++, as one of 'class
  Worker(QObject, QRunnable)', is handed to Qt as the one the ritual takes;
  see 'HalfAddress'.

  How C++ writes the name is the Itanium C++ ABI, which every ritual file has
  on every system. Every type written a second time is written as its place
  among those before, 'S_', 'S0_' and so on, so the whole name is read, in
  order.

  What to expect
  --------------

  - A ritual written by hand, as 'ritual_cute_note_kept', has no such name:
    'typesOf' gives None. Its ritual file says what it takes; see
    'declaredAt'.
  - So does one whose name holds what no function of Qt with a ritual has:
    nothing is guessed.
  - Each name is read once.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The types of C++ the name has a letter for.
  __plain_types__ = {
      'v': 'void', 'w': 'wchar_t', 'b': 'bool', 'c': 'char',
      'a': 'signed char', 'h': 'unsigned char', 's': 'short',
      't': 'unsigned short', 'i': 'int', 'j': 'unsigned int', 'l': 'long',
      'm': 'unsigned long', 'x': 'long long', 'y': 'unsigned long long',
      'n': '__int128', 'o': 'unsigned __int128', 'f': 'float',
      'd': 'double', 'e': 'long double', 'g': '__float128', 'z': '...',
  }
  #  And those it has two for, after a 'D'.
  __later_types__ = {
      'n': 'std::nullptr_t', 's': 'char16_t', 'i': 'char32_t',
      'u': 'char8_t', 'a': 'auto', 'c': 'decltype(auto)', 'h': 'half',
  }
  #  The names of the library of C++ with letters of their own.
  __std_names__ = {
      'a': 'std::allocator', 'b': 'std::basic_string', 's': 'std::string',
      'i': 'std::istream', 'o': 'std::ostream', 'd': 'std::iostream',
  }
  #  What was read off each name so far, and off each ritual file.
  __known_names__ = dict()  # type: Dict[str, Places]
  __declared_types__ = dict()  # type: Dict[Tuple[str, str], Tuple]

  #  Private Variables
  #  The name, and how far it is read.
  __name_text__ = ''  # type: str
  __read_so_far__ = 0  # type: int
  #  The types and classes read so far, by their places.
  __seen_types__ = None  # type: Optional[List[str]]
  #  What the function template in the name is made for.
  __template_types__ = ()  # type: Tuple[str, ...]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str) -> None:
    """Begins to read a name of C++, after its 'Z'."""
    self.__name_text__ = text
    self.__seen_types__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _next(self, count: int = 1) -> str:
    """Gives the next letters without reading them, '' at the end."""
    at = self.__read_so_far__
    return self.__name_text__[at:at + count]

  def _take(self, count: int = 1) -> str:
    """
    Reads the next letters and gives them.

    Raises
    ------

    ValueError
      The name ends before.
    """
    found = self._next(count)
    if len(found) < count:
      raise ValueError('the name ends early')
    self.__read_so_far__ += count
    return found

  def _note(self, found: str) -> str:
    """Notes a type or a class by its place, and gives it."""
    self.__seen_types__.append(found)
    return found

  def _readWord(self) -> str:
    """Reads a name with its length before it, as '9QRunnable'."""
    digits = ''
    while self._next().isdigit():
      digits += self._take()
    return self._take(int(digits))

  def _readSeen(self) -> str:
    """Reads the place of a type written before, as 'S_' or 'S1_'; what a
    function template is made for, 'T_', is read alike."""
    letter, digits = self._take(), ''
    while self._next() != '_':
      digits += self._take()
    self._take()
    place = int(digits, 36) + 1 if digits else 0
    held = self.__seen_types__ if letter == 'S' else self.__template_types__
    if place >= len(held):
      raise ValueError('no type at the place')
    return held[place]

  def _readInside(self) -> Tuple[str, ...]:
    """Reads what a template is made for, between 'I' and 'E'."""
    self._take()
    found = []  # type: List[str]
    while self._next() != 'E':
      if self._next() == 'J':
        found.extend(self._readInside())
      elif self._next() == 'L':
        #  A number, with its type before it, as 'Lb1E'.
        self._take()
        kind, digits = self._readType(), ''
        while self._next() != 'E':
          digits += self._take()
        self._take()
        found.append('(%s)%s' % (kind, digits))
      else:
        found.append(self._readType())
    self._take()
    return (*found,)

  def _readStd(self) -> str:
    """Reads the begin of a name of the library of C++, 'St' or one of the
    letters of its own."""
    letter = self._take(2)[1]
    return 'std' if letter == 't' else self.__std_names__[letter]

  def _readNested(self, isFunction: bool) -> Tuple[str, str, bool]:
    """
    Reads a name written inside another, between 'N' and 'E'.

    Returns
    -------

    Tuple[str, str, bool]
      The name, what it is written inside, and whether it is that of a
      function template whose first type is what it gives.
    """
    self._take()
    while self._next() in ('r', 'V', 'K', 'R', 'O'):
      self._take()
    whole, inside, isTemplate, isPlain = '', '', False, False
    while self._next() != 'E':
      letter = self._next()
      if letter == 'S' and (self._next(2)[1:] == 't' or (
          self._next(2)[1:] in self.__std_names__)):
        whole = self._readStd()
        continue
      if letter in ('S', 'T'):
        whole = self._readSeen()
        if letter == 'T':
          self._note(whole)
        continue
      if letter == 'I':
        types = self._readInside()
        whole = '%s<%s>' % (whole, ', '.join(types))
        isTemplate = True
        if isFunction and self._next() == 'E':
          self.__template_types__ = types
      else:
        inside, isTemplate = whole, False
        word, isPlain = self._readPart()
        whole = '%s::%s' % (whole, word) if whole else word
      if not isFunction or self._next() != 'E':
        self._note(whole)
    self._take()
    return whole, inside, isTemplate and isPlain

  def _readPart(self) -> Tuple[str, bool]:
    """Reads one part of a name: a word, a constructor, a destructor or an
    operator, with whether a template of it says what it gives."""
    if self._next().isdigit():
      return self._readWord(), True
    letters = self._take(2)
    if letters[0] in 'CD' and letters[1].isdigit():
      return 'C' if letters[0] == 'C' else 'D', False
    if letters == 'cv':
      return 'operator %s' % self._readType(), False
    if letters == 'li':
      return 'operator""%s' % self._readWord(), True
    if not letters.isalpha() or not letters[0].islower():
      raise ValueError('no name of a function')
    return 'operator %s' % letters, True

  def _readType(self) -> str:
    """Reads one type."""
    letter = self._next()
    if letter in ('r', 'V', 'K'):
      while self._next() in ('r', 'V', 'K'):
        self._take()
      return self._note('%s const' % self._readType())
    if letter in ('P', 'R', 'O'):
      self._take()
      mark = {'P': '*', 'R': '&', 'O': '&&'}[letter]
      return self._note('%s%s' % (self._readType(), mark))
    if letter == 'F' or self._next(3) == 'DoF':
      self._take(1 if letter == 'F' else 3)
      types = []
      while self._next() != 'E':
        types.append(self._readType())
      self._take()
      return self._note(
          '%s (%s)' % (types[0], ', '.join(types[1:])))
    if letter == 'A':
      digits = self._take()
      while self._next() != '_':
        digits += self._take()
      self._take()
      return self._note('%s [%s]' % (self._readType(), digits[1:]))
    if letter == 'M':
      self._take()
      owner, member = self._readType(), self._readType()
      return self._note('%s %s::*' % (member, owner))
    if letter == 'D':
      second = self._take(2)[1]
      if second == 'p':
        return self._note('%s...' % self._readType())
      if second not in self.__later_types__:
        raise ValueError('no type')
      return self.__later_types__[second]
    if letter == 'N':
      return self._readNested(False)[0]
    if letter == 'S' and self._next(2) == 'St':
      self._take(2)
      return self._readTemplated(self._note('std::%s' % self._readWord()))
    if letter == 'S' and self._next(2)[1:] in self.__std_names__:
      return self._readTemplated(self._readStd())
    if letter == 'S':
      return self._readTemplated(self._readSeen())
    if letter == 'T':
      return self._readTemplated(self._note(self._readSeen()))
    if letter.isdigit():
      return self._readTemplated(self._note(self._readWord()))
    if letter not in self.__plain_types__:
      raise ValueError('no type')
    return self.__plain_types__[self._take()]

  def _readTemplated(self, name: str) -> str:
    """Reads what the template of a name is made for, where that is next."""
    if self._next() != 'I':
      return name
    return self._note('%s<%s>' % (name, ', '.join(self._readInside())))

  def _readWhole(self) -> Tuple[str, Tuple[str, ...]]:
    """Reads the whole name: the class of the function, '' for one of none,
    and the types it takes."""
    inside, isGiving = '', False
    if self._next() == 'N':
      _, inside, isGiving = self._readNested(True)
    else:
      if self._next(2) == 'St':
        self._take(2)
      name, isPlain = self._readPart()
      if self._next() == 'I':
        self._note(name)
        self.__template_types__ = self._readInside()
        isGiving = isPlain
    if isGiving:
      self._readType()
    types = []  # type: List[str]
    while self._next():
      types.append(self._readType())
    return inside, () if types == ['void'] else (*types,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def typesOf(cls, ritualName: str) -> Places:
    """
    Gives the class of the function of Qt a ritual runs, and the types the
    function takes.

    Parameters
    ----------

    ritualName : str
      The name of the ritual.

    Returns
    -------

    Optional[Tuple[str, Tuple[str, ...]]]
      The class as C++ names it, as 'Qt3DCore::QEntity', or '' for a function
      of no class; and the types, as 'QRunnable*'. None where the name does
      not say.
    """
    known = cls.__known_names__
    if ritualName in known:
      return known[ritualName]
    found = None  # type: Places
    #  One that takes a list, 'ritual_listed_Z...', takes it in the place of an
    #  address and a count: its ritual file says so; see 'declaredAt'.
    named = re.match(r'ritual_(?:own_|callback_)?Z(.+)', ritualName)
    if named is not None:
      try:
        found = cls(named.group(1))._readWhole()
      except (ValueError, KeyError):
        found = None
    known[ritualName] = found
    return found

  @classmethod
  def declaredAt(
      cls,
      ritualFile: str,
      ritualName: str,
      place: int,
      count: int,
  ) -> Optional[str]:
    """
    Gives the class of Qt of what a ritual written by hand takes at a place,
    as its ritual file declares it: 'QObject' for the second of 'void
    ritual_cute_action_set_menu(QAction *self, QObject *menu)'.

    Parameters
    ----------

    ritualFile : str
      The path of the ritual file.

    ritualName : str
      The name of the ritual.

    place : int
      The place among its arguments, from 0.

    count : int
      How many it is handed.

    Returns
    -------

    Optional[str]
      The class as C++ names it. None where the file has no such
      declaration, as where a macro writes it.
    """
    key = (ritualFile, ritualName)
    if key not in cls.__declared_types__:
      found = None
      if os.path.isfile(ritualFile):
        with open(ritualFile, encoding='utf-8') as file:
          found = re.search(
              r'\b%s\(([^()]*)\)\s*\{' % re.escape(ritualName),
              file.read())
      types = [] if found is None else re.split(
          r',(?![^<>]*>)', found.group(1))
      cls.__declared_types__[key] = (*(
          re.sub(r'\bconst\b|[*&\s]+\w*\s*$|[*&]', '', one).strip()
          for one in types),)
    types = cls.__declared_types__[key]
    if len(types) != count or types[place] in ('', 'void'):
      return None
    return types[place]

  @classmethod
  def classAt(
      cls, ritualName: str, place: int, count: int) -> Optional[str]:
    """
    Gives the class of Qt of what a ritual takes at a place.

    Parameters
    ----------

    ritualName : str
      The name of the ritual.

    place : int
      The place among its arguments, from 0.

    count : int
      How many it is handed. One more than the function of Qt takes, where
      the first is the object the function is called on.

    Returns
    -------

    Optional[str]
      The class as C++ names it, without what says that its address is
      taken. None where the name does not say, or what is taken there is no
      address of an object.
    """
    found = cls.typesOf(ritualName)
    if found is None:
      return None
    owner, types = found
    if owner and count == len(types) + 1:
      types = (owner, *types)
    if count != len(types):
      return None
    return re.sub(r'( const)?[*&]*( const)?[*&]*$', '', types[place])
