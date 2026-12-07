"""
QtPrivate::QTypeNormalizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost, save
#  '_runOnTypeText', 'normalizeIntegerTypes', 'skipQtNamespace',
#  'skipStructClassOrEnum', 'skipToken', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTypeNormalizer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QTypeNormalizer: a plain Python object
  standing in front of one C++ QtPrivate::QTypeNormalizer.

  C++ hands a QtPrivate::QTypeNormalizer around as a copy, so every C++
  QtPrivate::QTypeNormalizer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QTypeNormalizer that has a ritual and
  that Python can call so far, 15 names in all: 'is_ident_char', 'is_space',
  'is_number', 'starts_with_token', 'skipToken', 'skipString',
  'skipTemplate', 'append', 'replaceLast', 'appendStr',
  'normalizeIntegerTypes', 'skipStructClassOrEnum', 'skipQtNamespace',
  'normalizeTypeFromSignature', 'normalizeType'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::QTypeNormalizer that Python can read are attributes, 3 in all:
  'output', 'len', 'last'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QTypeNormalizer::~QTypeNormalizer()': the destructor:
    Python removes its C++ QtPrivate::QTypeNormalizer by it, and has no other
    use for it.
  - Qt's 'writes the data member char * QtPrivate::QTypeNormalizer::output':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member char QtPrivate::QTypeNormalizer::last': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::QTypeNormalizer is created at the first use, not by
    'QtPrivate::QTypeNormalizer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QTypeNormalizer back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QTypeNormalizer.
  - Qt's functions moving a 'const char *&' through a range of text,
    'normalizeIntegerTypes', 'skipQtNamespace', 'skipStructClassOrEnum',
    'skipToken', are written by hand, on their rituals written by hand on
    2026-11-25: the range from the pointer to its end is one text of
    Python, and the rest of it, from where Qt left the pointer, comes back
    after Qt's answer, as 'skipToken("const int", "const")' gives
    '(True, "int")'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def is_ident_char(s: str) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QTypeNormalizer::is_ident_char(char s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#is_ident_char

    Parameters
    ----------

    s : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool QtPrivate::QTypeNormalizer::is_ident_char(char s)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizer13is_ident_charEc',
        s.encode('latin-1'),
    )

  @staticmethod
  @overload(str)
  def is_space(s: str) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QTypeNormalizer::is_space(char s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#is_space

    Parameters
    ----------

    s : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool QtPrivate::QTypeNormalizer::is_space(char s)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizer8is_spaceEc',
        s.encode('latin-1'),
    )

  @staticmethod
  @overload(str)
  def is_number(s: str) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QTypeNormalizer::is_number(char s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#is_number

    Parameters
    ----------

    s : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool QtPrivate::QTypeNormalizer::is_number(char s)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizer9is_numberEc',
        s.encode('latin-1'),
    )

  @staticmethod
  @overload(str, str, str)
  @overload(str, str, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(NoneType, str, str)
  @overload(NoneType, str, NoneType)
  @overload(NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType)
  @overload(str, str, str, bool)
  @overload(str, str, NoneType, bool)
  @overload(str, NoneType, str, bool)
  @overload(str, NoneType, NoneType, bool)
  @overload(NoneType, str, str, bool)
  @overload(NoneType, str, NoneType, bool)
  @overload(NoneType, NoneType, str, bool)
  @overload(NoneType, NoneType, NoneType, bool)
  def starts_with_token(
      b: Optional[str],
      e: Optional[str],
      token: Optional[str],
      msvcKw: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QTypeNormalizer::starts_with_token(const char
    *b, const char *e, const char *token, bool msvcKw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#starts_with_token

    Parameters
    ----------

    b : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    e : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    token : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    msvcKw : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QtPrivate::QTypeNormalizer::starts_with_token(const char *b,
    #      const char *e, const char *token, bool msvcKw)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate15QTypeNormalizer17starts_with_tokenEPKcS2_S2_b',
        CuteMixin._bytesOf(b), CuteMixin._bytesOf(e),
        CuteMixin._bytesOf(token), msvcKw,
    )

  @staticmethod
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def skipString(x: Optional[str], e: Optional[str]) -> Optional[str]:
    """
    Calls Qt's 'const char *QtPrivate::QTypeNormalizer::skipString(const char
    *x, const char *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#skipString

    Parameters
    ----------

    x : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    e : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QtPrivate::QTypeNormalizer::skipString(const char *x,
    #      const char *e)
    chars = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizer10skipStringEPKcS2_',
        CuteMixin._bytesOf(x), CuteMixin._bytesOf(e),
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, bool)
  @overload(str, NoneType, bool)
  @overload(NoneType, str, bool)
  @overload(NoneType, NoneType, bool)
  def skipTemplate(
      x: Optional[str],
      e: Optional[str],
      stopAtComa: bool = False,
  ) -> Optional[str]:
    """
    Calls Qt's 'const char *QtPrivate::QTypeNormalizer::skipTemplate(const
    char *x, const char *e, bool stopAtComa)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#skipTemplate

    Parameters
    ----------

    x : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    e : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    stopAtComa : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QtPrivate::QTypeNormalizer::skipTemplate(const char *x,
    #      const char *e, bool stopAtComa)
    chars = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate15QTypeNormalizer12skipTemplateEPKcS2_b',
        CuteMixin._bytesOf(x), CuteMixin._bytesOf(e), stopAtComa,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QTypeNormalizer'

  #  Qt's '~QtPrivate::QTypeNormalizer()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QTypeNormalizer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate15QTypeNormalizerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QTypeNormalizer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  output = Field()
  len = Field()
  last = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @output.GET
  def _getOutput(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QtPrivate::QTypeNormalizer::output'.
    """
    #  reads the data member char * QtPrivate::QTypeNormalizer::output
    return self.uglySide.call(
        'ritual_get_9QtPrivate15QTypeNormalizer6output',
    )

  @len.GET
  def _getLen(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::QTypeNormalizer::len'.
    """
    #  reads the data member int QtPrivate::QTypeNormalizer::len
    return self.uglySide.call('ritual_get_9QtPrivate15QTypeNormalizer3len')

  @last.GET
  def _getLast(self) -> str:
    """
    Reads Qt's data member 'char QtPrivate::QTypeNormalizer::last'.
    """
    #  reads the data member char QtPrivate::QTypeNormalizer::last
    letter = self.uglySide.call(
        'ritual_get_9QtPrivate15QTypeNormalizer4last',
    )
    return letter.decode('latin-1')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @len.SET
  def _setLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::QTypeNormalizer::len'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('len', value, int)
    #  writes the data member int QtPrivate::QTypeNormalizer::len
    self.uglySide.call('ritual_set_9QtPrivate15QTypeNormalizer3len', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _runOnTypeText(text: str, call: object) -> tuple:
    """
    Runs one of Qt's functions moving a 'const char *&' through a range
    of text, as 'skipToken', on a text of Python, and gives what it gave
    and the rest of the text. Written by hand.

    Parameters
    ----------

    text : str
      The range, made bytes in UTF-8 in one piece of memory, with a zero
      byte after them, as Qt's functions read one byte past a word.

    call : object
      Called with the address of the pointer to where the bytes begin,
      which Qt moves, and the address where they end.

    Returns
    -------

    tuple
      What 'call' gave, and the text from where Qt left the pointer. Qt
      moves it past whole words and spaces only, so the rest begins at a
      letter of the text.
    """
    data = text.encode()
    held = ctypes.create_string_buffer(data)
    start = ctypes.addressof(held)
    begin = ctypes.c_void_p(start)
    given = call(ctypes.addressof(begin), start + len(data))
    moved = begin.value - start
    return given, data[moved:].decode()

  def __copy__(self) -> QTypeNormalizer:
    """
    Gives a new QtPrivate::QTypeNormalizer made by Qt's copy constructor: a
    C++ QtPrivate::QTypeNormalizer of its own, which Python owns, holding
    what this one holds.
    """
    return QTypeNormalizer(self)

  def __deepcopy__(self, memo: dict) -> QTypeNormalizer:
    """As '__copy__': C++ copies a QtPrivate::QTypeNormalizer whole."""
    return QTypeNormalizer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QTypeNormalizer::QTypeNormalizer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#QTypeNormalizer
    """
    #  QtPrivate::QTypeNormalizer::QTypeNormalizer()
    self._noteCreation(QTypeNormalizer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTypeNormalizer) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QTypeNormalizer::QTypeNormalizer(const
    QtPrivate::QTypeNormalizer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#QTypeNormalizer

    Parameters
    ----------

    other : QTypeNormalizer
      Passed on as a value: Qt reads the C++ QtPrivate::QTypeNormalizer,
      which stays Python's own.
    """
    #  QtPrivate::QTypeNormalizer::QTypeNormalizer(const
    #      QtPrivate::QTypeNormalizer &other)
    self._noteCreation(QTypeNormalizer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15QTypeNormalizerC1ERKS0_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def append(self, x: str) -> None:
    """
    Calls Qt's 'void QtPrivate::QTypeNormalizer::append(char x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#append

    Parameters
    ----------

    x : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void QtPrivate::QTypeNormalizer::append(char x)
    self.uglySide.call(
        'ritual_ZN9QtPrivate15QTypeNormalizer6appendEc', x.encode('latin-1'),
    )

  @overload(str)
  def replaceLast(self, x: str) -> None:
    """
    Calls Qt's 'void QtPrivate::QTypeNormalizer::replaceLast(char x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#replaceLast

    Parameters
    ----------

    x : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void QtPrivate::QTypeNormalizer::replaceLast(char x)
    self.uglySide.call(
        'ritual_ZN9QtPrivate15QTypeNormalizer11replaceLastEc',
        x.encode('latin-1'),
    )

  @overload(str)
  @overload(NoneType)
  def appendStr(self, x: Optional[str]) -> None:
    """
    Calls Qt's 'void QtPrivate::QTypeNormalizer::appendStr(const char *x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#appendStr

    Parameters
    ----------

    x : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QtPrivate::QTypeNormalizer::appendStr(const char *x)
    self.uglySide.call(
        'ritual_ZN9QtPrivate15QTypeNormalizer9appendStrEPKc',
        self._bytesOf(x),
    )

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def normalizeTypeFromSignature(
      self,
      begin: Optional[str],
      end: Optional[str],
  ) -> int:
    """
    Calls Qt's 'int
    QtPrivate::QTypeNormalizer::normalizeTypeFromSignature(const char *begin,
    const char *end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html

    Parameters
    ----------

    begin : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    end : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QtPrivate::QTypeNormalizer::normalizeTypeFromSignature(const char
    #      *begin, const char *end)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15QTypeNormalizer26normalizeTypeFromSignatureEP'
        'KcS2_',
        self._bytesOf(begin), self._bytesOf(end),
    )

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, bool)
  @overload(str, NoneType, bool)
  @overload(NoneType, str, bool)
  @overload(NoneType, NoneType, bool)
  def normalizeType(
      self,
      begin: Optional[str],
      end: Optional[str],
      adjustConst: bool = True,
  ) -> int:
    """
    Calls Qt's 'int QtPrivate::QTypeNormalizer::normalizeType(const char
    *begin, const char *end, bool adjustConst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html#normalizeType

    Parameters
    ----------

    begin : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    end : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    adjustConst : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  int QtPrivate::QTypeNormalizer::normalizeType(const char *begin, const
    #      char *end, bool adjustConst)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15QTypeNormalizer13normalizeTypeEPKcS2_b',
        self._bytesOf(begin), self._bytesOf(end), adjustConst,
    )

  @overload(str)
  def normalizeIntegerTypes(self, begin: str) -> str:
    """
    Reads the words of a whole number type at the start of a text, as
    'unsigned long int', and appends Qt's short name for it, as 'ulong',
    as Qt's 'void QtPrivate::QTypeNormalizer::normalizeIntegerTypes(const
    char *&begin, const char *end)'. Written by hand, on the ritual of it
    written by hand on 2026-11-25: Qt's 'begin' and 'end' are where a text
    begins and ends, so they are one text of Python, and Qt moves 'begin'
    past the words it read, so the rest of the text comes back.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html

    Parameters
    ----------

    begin : str
      The text from 'begin' to 'end', handed to Qt as its bytes in UTF-8.

    Returns
    -------

    str
      The rest of the text, from where Qt left 'begin': all of it where it
      starts with no such word. What Qt appended shows in 'len' and 'last'
      (and at 'output', where it points somewhere).
    """
    def call(beginAt: int, endAt: int) -> None:
      """Runs the ritual on the range."""
      #  void QtPrivate::QTypeNormalizer::normalizeIntegerTypes(const char
      #      *&begin, const char *end)
      self.uglySide.call(
          'ritual_ZN9QtPrivate15QTypeNormalizer21normalizeIntegerTypesERP'
          'KcS2_', beginAt, endAt,
      )

    return QTypeNormalizer._runOnTypeText(begin, call)[1]

  @overload(str)
  def skipQtNamespace(self, begin: str) -> str:
    """
    Skips the namespace Qt is built in, and the '::' after it, at the
    start of a text, as Qt's 'void
    QtPrivate::QTypeNormalizer::skipQtNamespace(const char *&begin, const
    char *end)'. Qt does so only where it is built in a namespace of its
    own (QT_NAMESPACE); else it leaves the text as it is. Written by hand,
    on the ritual of it written by hand on 2026-11-25: Qt's 'begin' and
    'end' are one text of Python, and the rest of it comes back.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html

    Parameters
    ----------

    begin : str
      The text from 'begin' to 'end', handed to Qt as its bytes in UTF-8.

    Returns
    -------

    str
      The rest of the text, from where Qt left 'begin'.
    """
    def call(beginAt: int, endAt: int) -> None:
      """Runs the ritual on the range."""
      #  void QtPrivate::QTypeNormalizer::skipQtNamespace(const char
      #      *&begin, const char *end)
      self.uglySide.call(
          'ritual_ZN9QtPrivate15QTypeNormalizer15skipQtNamespaceERPKcS2_',
          beginAt, endAt,
      )

    return QTypeNormalizer._runOnTypeText(begin, call)[1]

  @overload(str)
  def skipStructClassOrEnum(self, begin: str) -> str:
    """
    Skips the word 'struct', 'class' or 'enum', and the spaces after it,
    at the start of a text, as Qt's 'void
    QtPrivate::QTypeNormalizer::skipStructClassOrEnum(const char *&begin,
    const char *end)'. Written by hand, on the ritual of it written by
    hand on 2026-11-25: Qt's 'begin' and 'end' are one text of Python, and
    the rest of it comes back.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html

    Parameters
    ----------

    begin : str
      The text from 'begin' to 'end', handed to Qt as its bytes in UTF-8.

    Returns
    -------

    str
      The rest of the text, from where Qt left 'begin': all of it where it
      starts with none of the three words, as 'structure' does.
    """
    def call(beginAt: int, endAt: int) -> None:
      """Runs the ritual on the range."""
      #  void QtPrivate::QTypeNormalizer::skipStructClassOrEnum(const char
      #      *&begin, const char *end)
      self.uglySide.call(
          'ritual_ZN9QtPrivate15QTypeNormalizer21skipStructClassOrEnumERP'
          'KcS2_', beginAt, endAt,
      )

    return QTypeNormalizer._runOnTypeText(begin, call)[1]

  @staticmethod
  @overload(str, str)
  @overload(str, str, bool)
  def skipToken(x: str, token: str, msvcKw: bool = False) -> tuple:
    """
    Skips a word, and the spaces after it, at the start of a text, as
    Qt's 'bool QtPrivate::QTypeNormalizer::skipToken(const char *&x, const
    char *e, const char *token, bool msvcKw)': 'skipToken("const int",
    "const")' is '(True, "int")'. Written by hand, on the ritual of it
    written by hand on 2026-11-25: Qt's 'x' and 'e' are where a text
    begins and ends, so they are one text of Python, and Qt moves 'x'
    past the word, so the rest of the text comes back after the answer.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qtypenormalizer.html

    Parameters
    ----------

    x : str
      The text from 'x' to 'e', handed to Qt as its bytes in UTF-8.

    token : str
      The word, handed to Qt as its bytes in UTF-8. The text must start
      with all of it, and no letter, digit or '_' may follow it there.

    msvcKw : bool
      Passed on as it is. Qt reads it only where it is built with the
      compiler of Visual Studio. May be left out, as in Qt: it is then
      False.

    Returns
    -------

    tuple
      Qt's answer, whether the text starts with the word, and the rest of
      the text, from where Qt left 'x': past the word and the spaces after
      it, or all of it where the answer is False.
    """
    tokenBytes = token.encode()

    def call(xAt: int, eAt: int) -> bool:
      """Runs the ritual on the range."""
      #  bool QtPrivate::QTypeNormalizer::skipToken(const char *&x, const
      #      char *e, const char *token, bool msvcKw)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN9QtPrivate15QTypeNormalizer9skipTokenERPKcS2_S2_b',
          xAt, eAt, tokenBytes, msvcKw,
      )

    return QTypeNormalizer._runOnTypeText(x, call)

