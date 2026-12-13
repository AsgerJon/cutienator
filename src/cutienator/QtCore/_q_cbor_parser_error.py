"""
QCborParserError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcborvalue.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCborParserError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCborParserError: a plain Python object standing in
  front of one C++ QCborParserError.

  C++ hands a QCborParserError around as a copy, so every C++
  QCborParserError behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCborParserError that has a ritual and that Python
  can call so far, 1 name in all: 'errorString'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCborParserError that
  Python can read are attributes, 2 in all: 'offset', 'error'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCborParserError::~QCborParserError()': the destructor: Python
    removes its C++ QCborParserError by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCborParserError is created by 'QCborParserError(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCborParserError back gives a copy the ritual made
    for Python, in a new cute QCborParserError.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborParserError'

  #  Qt's '~QCborParserError()'. Naming it makes this a value class: Python
  #  owns every C++ QCborParserError behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QCborParserErrorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCborParserError, each read and written by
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
    Reads Qt's data member 'qint64 QCborParserError::offset'.
    """
    #  reads the data member qint64 QCborParserError::offset
    return self.uglySide.call('ritual_get_16QCborParserError6offset')

  @error.GET
  def _getError(self) -> QCborError:
    """
    Reads Qt's data member 'QCborError QCborParserError::error' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCborParserError. It keeps this object alive while it is
    held.
    """
    #  reads the data member QCborError QCborParserError::error
    address = self.uglySide.call('ritual_get_16QCborParserError5error')
    from . import QCborError
    return QCborError._cuteInside(address, self)

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QCborParserError::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborparsererror.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCborParserError::errorString() const
    return self.uglySide.call('ritual_ZNK16QCborParserError11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QCborParserError::offset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member qint64 QCborParserError::offset
    self.uglySide.call('ritual_set_16QCborParserError6offset', value)

  @error.SET
  def _setError(self, value: QCborError) -> None:
    """
    Writes Qt's data member 'QCborError QCborParserError::error'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QCborError
    if not isinstance(value, QCborError):
      raise TypeException('error', value, QCborError)
    #  writes the data member QCborError QCborParserError::error
    self.uglySide.call(
        'ritual_set_16QCborParserError5error', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCborParserError:
    """
    Gives a new QCborParserError made by Qt's copy constructor: a C++
    QCborParserError of its own, which Python owns, holding what this one
    holds.
    """
    return QCborParserError(self)

  def __deepcopy__(self, memo: dict) -> QCborParserError:
    """As '__copy__': C++ copies a QCborParserError whole."""
    return QCborParserError(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCborParserError::QCborParserError()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborparsererror.html#QCborParserError
    """
    #  QCborParserError::QCborParserError()
    self._noteCreation(QCborParserError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCborParserErrorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCborParserError) -> None:
    """
    Calls Qt's 'QCborParserError::QCborParserError(const QCborParserError
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborparsererror.html#QCborParserError

    Parameters
    ----------

    other : QCborParserError
      Passed on as a value: Qt reads the C++ QCborParserError, which stays
      Python's own.
    """
    #  QCborParserError::QCborParserError(const QCborParserError &other)
    self._noteCreation(QCborParserError, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCborParserErrorC1ERKS_', self._valueOf(other),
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
