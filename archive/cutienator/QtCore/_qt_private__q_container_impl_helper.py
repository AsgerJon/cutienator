"""
QtPrivate::QContainerImplHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qarraydata.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class QContainerImplHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QContainerImplHelper: a plain Python
  object standing in front of one C++ QtPrivate::QContainerImplHelper.

  C++ hands a QtPrivate::QContainerImplHelper around as a copy, so every C++
  QtPrivate::QContainerImplHelper behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QContainerImplHelper that has a ritual
  and that Python can call so far, 1 name in all: 'mid'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QContainerImplHelper::~QContainerImplHelper()': the
    destructor: Python removes its C++ QtPrivate::QContainerImplHelper by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QContainerImplHelper is created at the first use, not
    by 'QtPrivate::QContainerImplHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QContainerImplHelper back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QContainerImplHelper.
  """

  #  The enums Qt writes inside QtPrivate::QContainerImplHelper, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class CutResult(CuteNum):
    """
    The enum 'QtPrivate::QContainerImplHelper::CutResult' of Qt, with the 4
    names Qt gives in it.
    """

    Null = Kee[int](0)
    Empty = Kee[int](1)
    Full = Kee[int](2)
    Subset = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def mid(originalLength: int) -> Tuple[CutResult, int, int]:
    """
    Calls Qt's 'CutResult QtPrivate::QContainerImplHelper::mid(qsizetype
    originalLength, qsizetype *_position, qsizetype *_length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcontainerimplhelper.html#mid

    Parameters
    ----------

    originalLength : int
      Passed on as it is.

    Returns
    -------

    Tuple[CutResult, int, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'CutResult(number)' gives.
      Then what Qt left in '_position' and '_length'.
    """
    #  CutResult QtPrivate::QContainerImplHelper::mid(qsizetype
    #      originalLength, qsizetype *_position, qsizetype *_length)
    _position = ctypes.c_longlong()
    _length = ctypes.c_longlong()
    given = QContainerImplHelper.CutResult(Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate20QContainerImplHelper3midExPxS1_',
        originalLength, ctypes.addressof(_position),
        ctypes.addressof(_length),
    ))
    return given, _position.value, _length.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QContainerImplHelper'

  #  Qt's '~QtPrivate::QContainerImplHelper()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QContainerImplHelper behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate20QContainerImplHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QContainerImplHelper:
    """
    Gives a new QtPrivate::QContainerImplHelper made by Qt's copy
    constructor: a C++ QtPrivate::QContainerImplHelper of its own, which
    Python owns, holding what this one holds.
    """
    return QContainerImplHelper(self)

  def __deepcopy__(self, memo: dict) -> QContainerImplHelper:
    """As '__copy__': C++ copies a QtPrivate::QContainerImplHelper whole."""
    return QContainerImplHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QContainerImplHelper::QContainerImplHelper()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcontainerimplhelper.html
    """
    #  QtPrivate::QContainerImplHelper::QContainerImplHelper()
    self._noteCreation(QContainerImplHelper, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate20QContainerImplHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QContainerImplHelper) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QContainerImplHelper::QContainerImplHelper(const
    QtPrivate::QContainerImplHelper &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qcontainerimplhelper.html

    Parameters
    ----------

    other : QContainerImplHelper
      Passed on as a value: Qt reads the C++ QtPrivate::QContainerImplHelper,
      which stays Python's own.
    """
    #  QtPrivate::QContainerImplHelper::QContainerImplHelper(const
    #      QtPrivate::QContainerImplHelper &other)
    self._noteCreation(QContainerImplHelper, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate20QContainerImplHelperC1ERKS0_',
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
