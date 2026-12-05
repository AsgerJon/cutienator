"""
QFileSelectorSharedData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfileselector_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFileSelectorSharedData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QStringList


class QFileSelectorSharedData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileSelectorSharedData: a plain Python object
  standing in front of one C++ QFileSelectorSharedData.

  C++ hands a QFileSelectorSharedData around as a copy, so every C++
  QFileSelectorSharedData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFileSelectorSharedData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QFileSelectorSharedData that Python can read are attributes, 2 in all:
  'staticSelectors', 'preloadedStatics'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileSelectorSharedData::~QFileSelectorSharedData()': the
    destructor: Python removes its C++ QFileSelectorSharedData by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QFileSelectorSharedData is created at the first use, not by
    'QFileSelectorSharedData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileSelectorSharedData back gives a copy the ritual
    made for Python, in a new cute QFileSelectorSharedData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileSelectorSharedData'

  #  Qt's '~QFileSelectorSharedData()'. Naming it makes this a value class:
  #  Python owns every C++ QFileSelectorSharedData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QFileSelectorSharedDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileSelectorSharedData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  staticSelectors = Field()
  preloadedStatics = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticSelectors.GET
  def _getStaticSelectors(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QFileSelectorSharedData::staticSelectors' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QFileSelectorSharedData. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QFileSelectorSharedData::staticSelectors
    address = self.uglySide.call(
        'ritual_get_23QFileSelectorSharedData15staticSelectors',
    )
    return QStringList._cuteInside(address, self)

  @preloadedStatics.GET
  def _getPreloadedStatics(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QFileSelectorSharedData::preloadedStatics' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QFileSelectorSharedData. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QFileSelectorSharedData::preloadedStatics
    address = self.uglySide.call(
        'ritual_get_23QFileSelectorSharedData16preloadedStatics',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticSelectors.SET
  def _setStaticSelectors(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QFileSelectorSharedData::staticSelectors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('staticSelectors', value, QStringList)
    #  writes the data member QStringList
    #      QFileSelectorSharedData::staticSelectors
    self.uglySide.call(
        'ritual_set_23QFileSelectorSharedData15staticSelectors',
        self._valueOf(value),
    )

  @preloadedStatics.SET
  def _setPreloadedStatics(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QFileSelectorSharedData::preloadedStatics'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('preloadedStatics', value, QStringList)
    #  writes the data member QStringList
    #      QFileSelectorSharedData::preloadedStatics
    self.uglySide.call(
        'ritual_set_23QFileSelectorSharedData16preloadedStatics',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFileSelectorSharedData:
    """
    Gives a new QFileSelectorSharedData made by Qt's copy constructor: a C++
    QFileSelectorSharedData of its own, which Python owns, holding what this
    one holds.
    """
    return QFileSelectorSharedData(self)

  def __deepcopy__(self, memo: dict) -> QFileSelectorSharedData:
    """As '__copy__': C++ copies a QFileSelectorSharedData whole."""
    return QFileSelectorSharedData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFileSelectorSharedData::QFileSelectorSharedData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileselectorshareddata.html
    """
    #  QFileSelectorSharedData::QFileSelectorSharedData()
    self._noteCreation(QFileSelectorSharedData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QFileSelectorSharedDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFileSelectorSharedData) -> None:
    """
    Notes what was given, for Qt's
    'QFileSelectorSharedData::QFileSelectorSharedData(const
    QFileSelectorSharedData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileselectorshareddata.html

    Parameters
    ----------

    other : QFileSelectorSharedData
      Passed on as a value: Qt reads the C++ QFileSelectorSharedData, which
      stays Python's own.
    """
    #  QFileSelectorSharedData::QFileSelectorSharedData(const
    #      QFileSelectorSharedData &other)
    self._noteCreation(QFileSelectorSharedData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QFileSelectorSharedDataC1ERKS_',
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
