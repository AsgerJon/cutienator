"""
QtPrivate::QTypeNormalizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost.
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
  that Python can call so far, 11 names in all: 'is_ident_char', 'is_space',
  'is_number', 'starts_with_token', 'skipString', 'skipTemplate', 'append',
  'replaceLast', 'appendStr', 'normalizeTypeFromSignature', 'normalizeType'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtPrivate::QTypeNormalizer that Python can read are attributes, 3 in
  all: 'output', 'len', 'last'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QTypeNormalizer::~QTypeNormalizer()': the destructor:
    Python removes its C++ QtPrivate::QTypeNormalizer by it, and has no other
    use for it.
  - Qt's 'writes the data member char * QtPrivate::QTypeNormalizer::output':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member char QtPrivate::QTypeNormalizer::last': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 4 takes or gives a type that cannot be
  passed yet.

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
  - Each name of Qt's QtPrivate::QTypeNormalizer that has no cute function
    yet, 'normalizeIntegerTypes', 'skipQtNamespace', 'skipStructClassOrEnum',
    'skipToken', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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

  @staticmethod
  def normalizeIntegerTypes(*__, **_) -> Never:
    """
    Qt's 'void QtPrivate::QTypeNormalizer::normalizeIntegerTypes(const char
    *&begin, const char *end)': takes or gives a type that cannot be passed
    yet: const char *&.
    """
    raise NotImplementedError(
        "'QtPrivate.QTypeNormalizer.normalizeIntegerTypes' has no cute "
        "function yet. Qt's 'void "
        "QtPrivate::QTypeNormalizer::normalizeIntegerTypes(const char "
        "*&begin, const char *end)': takes or gives a type that cannot be "
        "passed yet: const char *&.")

  @staticmethod
  def skipQtNamespace(*__, **_) -> Never:
    """
    Qt's 'void QtPrivate::QTypeNormalizer::skipQtNamespace(const char
    *&begin, const char *end)': takes or gives a type that cannot be passed
    yet: const char *&.
    """
    raise NotImplementedError(
        "'QtPrivate.QTypeNormalizer.skipQtNamespace' has no cute function "
        "yet. Qt's 'void QtPrivate::QTypeNormalizer::skipQtNamespace(const "
        "char *&begin, const char *end)': takes or gives a type that cannot "
        "be passed yet: const char *&.")

  @staticmethod
  def skipStructClassOrEnum(*__, **_) -> Never:
    """
    Qt's 'void QtPrivate::QTypeNormalizer::skipStructClassOrEnum(const char
    *&begin, const char *end)': takes or gives a type that cannot be passed
    yet: const char *&.
    """
    raise NotImplementedError(
        "'QtPrivate.QTypeNormalizer.skipStructClassOrEnum' has no cute "
        "function yet. Qt's 'void "
        "QtPrivate::QTypeNormalizer::skipStructClassOrEnum(const char "
        "*&begin, const char *end)': takes or gives a type that cannot be "
        "passed yet: const char *&.")

  @staticmethod
  def skipToken(*__, **_) -> Never:
    """
    Qt's 'bool QtPrivate::QTypeNormalizer::skipToken(const char *&x, const
    char *e, const char *token, bool msvcKw)': takes or gives a type that
    cannot be passed yet: const char *&.
    """
    raise NotImplementedError(
        "'QtPrivate.QTypeNormalizer.skipToken' has no cute function yet. "
        "Qt's 'bool QtPrivate::QTypeNormalizer::skipToken(const char *&x, "
        "const char *e, const char *token, bool msvcKw)': takes or gives a "
        "type that cannot be passed yet: const char *&.")
