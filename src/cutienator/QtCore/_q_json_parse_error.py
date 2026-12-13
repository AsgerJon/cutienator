"""
QJsonParseError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qjsonparseerror.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QJsonParseError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonParseError: a plain Python object standing in
  front of one C++ QJsonParseError.

  C++ hands a QJsonParseError around as a copy, so every C++ QJsonParseError
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJsonParseError that has a ritual and that Python
  can call so far, 1 name in all: 'errorString'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QJsonParseError that
  Python can read are attributes, 2 in all: 'offset', 'error'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonParseError::~QJsonParseError()': the destructor: Python
    removes its C++ QJsonParseError by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QJsonParseError is created by 'QJsonParseError(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJsonParseError back gives a copy the ritual made for
    Python, in a new cute QJsonParseError.
  """

  #  The enums Qt writes inside QJsonParseError, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ParseError(CuteNum):
    """
    The enum 'QJsonParseError::ParseError' of Qt, with the 15 names Qt gives
    in it.
    """

    NoError = Kee[int](0)
    UnterminatedObject = Kee[int](1)
    MissingNameSeparator = Kee[int](2)
    UnterminatedArray = Kee[int](3)
    MissingValueSeparator = Kee[int](4)
    IllegalValue = Kee[int](5)
    TerminationByNumber = Kee[int](6)
    IllegalNumber = Kee[int](7)
    IllegalEscapeSequence = Kee[int](8)
    IllegalUTF8String = Kee[int](9)
    UnterminatedString = Kee[int](10)
    MissingObject = Kee[int](11)
    DeepNesting = Kee[int](12)
    DocumentTooLarge = Kee[int](13)
    GarbageAtEnd = Kee[int](14)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonParseError'

  #  Qt's '~QJsonParseError()'. Naming it makes this a value class: Python
  #  owns every C++ QJsonParseError behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QJsonParseErrorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJsonParseError, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  offset = Field()
  error = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'std::conditional_t<6 < 7, int, qint64>
    QJsonParseError::offset'.
    """
    #  reads the data member std::conditional_t<6 < 7, int, qint64>
    #      QJsonParseError::offset
    return self.uglySide.call('ritual_get_15QJsonParseError6offset')

  @error.GET
  def _getError(self) -> ParseError:
    """
    Reads Qt's data member 'QJsonParseError::ParseError
    QJsonParseError::error'.
    """
    #  reads the data member ParseError QJsonParseError::error
    return QJsonParseError.ParseError(self.uglySide.call(
        'ritual_get_15QJsonParseError5error',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QJsonParseError::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonparseerror.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJsonParseError::errorString() const
    return self.uglySide.call('ritual_ZNK15QJsonParseError11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'std::conditional_t<6 < 7, int, qint64>
    QJsonParseError::offset'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member std::conditional_t<6 < 7, int, qint64>
    #      QJsonParseError::offset
    self.uglySide.call('ritual_set_15QJsonParseError6offset', value)

  @error.SET
  def _setError(self, value: ParseError) -> None:
    """
    Writes Qt's data member 'QJsonParseError::ParseError
    QJsonParseError::error'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QJsonParseError.ParseError):
      raise TypeException('error', value, QJsonParseError.ParseError)
    #  writes the data member ParseError QJsonParseError::error
    self.uglySide.call('ritual_set_15QJsonParseError5error', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJsonParseError:
    """
    Gives a new QJsonParseError made by Qt's copy constructor: a C++
    QJsonParseError of its own, which Python owns, holding what this one
    holds.
    """
    return QJsonParseError(self)

  def __deepcopy__(self, memo: dict) -> QJsonParseError:
    """As '__copy__': C++ copies a QJsonParseError whole."""
    return QJsonParseError(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QJsonParseError::QJsonParseError()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsonparseerror.html#QJsonParseError
    """
    #  QJsonParseError::QJsonParseError()
    self._noteCreation(QJsonParseError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QJsonParseErrorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJsonParseError) -> None:
    """
    Calls Qt's 'QJsonParseError::QJsonParseError(const QJsonParseError
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsonparseerror.html#QJsonParseError

    Parameters
    ----------

    other : QJsonParseError
      Passed on as a value: Qt reads the C++ QJsonParseError, which stays
      Python's own.
    """
    #  QJsonParseError::QJsonParseError(const QJsonParseError &other)
    self._noteCreation(QJsonParseError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QJsonParseErrorC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
