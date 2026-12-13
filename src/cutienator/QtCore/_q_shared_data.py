"""
QSharedData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSharedData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSharedData: a plain Python object standing in front
  of one C++ QSharedData.

  C++ hands a QSharedData around as a copy, so every C++ QSharedData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSharedData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QSharedData that Python can read
  are attributes, 1 in all: 'ref'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSharedData::~QSharedData()': the destructor: Python removes its
    C++ QSharedData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QSharedData is created by 'QSharedData(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSharedData back gives a copy the ritual made for
    Python, in a new cute QSharedData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSharedData'

  #  Qt's '~QSharedData()'. Naming it makes this a value class: Python owns
  #  every C++ QSharedData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QSharedDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSharedData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ref = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QSharedData::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSharedData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QSharedData::ref
    address = self.uglySide.call('ritual_get_11QSharedData3ref')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QSharedData::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QSharedData::ref
    self.uglySide.call('ritual_set_11QSharedData3ref', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSharedData:
    """
    Gives a new QSharedData made by Qt's copy constructor: a C++ QSharedData
    of its own, which Python owns, holding what this one holds.
    """
    return QSharedData(self)

  def __deepcopy__(self, memo: dict) -> QSharedData:
    """As '__copy__': C++ copies a QSharedData whole."""
    return QSharedData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSharedData::QSharedData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshareddata.html#QSharedData
    """
    #  QSharedData::QSharedData()
    self._noteCreation(QSharedData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QSharedDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QSharedData) -> None:
    """
    Calls Qt's 'QSharedData::QSharedData(const QSharedData &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qshareddata.html#QSharedData

    Parameters
    ----------

    a0 : QSharedData
      Passed on as a value: Qt reads the C++ QSharedData, which stays
      Python's own.
    """
    #  QSharedData::QSharedData(const QSharedData &a0)
    self._noteCreation(QSharedData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QSharedDataC1ERKS_', self._valueOf(a0),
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
