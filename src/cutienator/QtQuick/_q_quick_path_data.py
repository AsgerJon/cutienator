"""
QQuickPathData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQuickPathData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickPathData: a plain Python object standing in
  front of one C++ QQuickPathData.

  C++ hands a QQuickPathData around as a copy, so every C++ QQuickPathData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickPathData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickPathData that Python
  can read are attributes, 3 in all: 'index', 'endPoint', 'curves'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickPathData::~QQuickPathData()': the destructor: Python removes
    its C++ QQuickPathData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickPathData is created at the first use, not by
    'QQuickPathData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickPathData back gives a copy the ritual made for
    Python, in a new cute QQuickPathData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathData'

  #  Qt's '~QQuickPathData()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickPathData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QQuickPathDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  endPoint = Field()
  curves = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathData::index'.
    """
    #  reads the data member int QQuickPathData::index
    return self.uglySide.call('ritual_get_14QQuickPathData5index')

  @endPoint.GET
  def _getEndPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathData::endPoint' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickPathData. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QQuickPathData::endPoint
    address = self.uglySide.call('ritual_get_14QQuickPathData8endPoint')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @curves.GET
  def _getCurves(self) -> QList[QQuickCurve]:
    """
    Reads Qt's data member 'QList<QQuickCurve *> QQuickPathData::curves' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QQuickCurve *> QQuickPathData::curves
    address = self.uglySide.call('ritual_get_14QQuickPathData6curves')
    from . import QQuickCurve
    return QList[QQuickCurve]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathData::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQuickPathData::index
    self.uglySide.call('ritual_set_14QQuickPathData5index', value)

  @endPoint.SET
  def _setEndPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPathData::endPoint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('endPoint', value, QPointF)
    #  writes the data member QPointF QQuickPathData::endPoint
    self.uglySide.call(
        'ritual_set_14QQuickPathData8endPoint',
        self._valueOf(value, 'QPointF'),
    )

  @curves.SET
  def _setCurves(self, value: QList[QQuickCurve]) -> None:
    """
    Writes Qt's data member 'QList<QQuickCurve *> QQuickPathData::curves'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickCurve
    if isinstance(value, (list, tuple)):
      value = QList[QQuickCurve](value)
    if not isinstance(value, QList[QQuickCurve]):
      raise TypeException('curves', value, QList[QQuickCurve])
    #  writes the data member QList<QQuickCurve *> QQuickPathData::curves
    self.uglySide.call(
        'ritual_set_14QQuickPathData6curves', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickPathData:
    """
    Gives a new QQuickPathData made by Qt's copy constructor: a C++
    QQuickPathData of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickPathData(self)

  def __deepcopy__(self, memo: dict) -> QQuickPathData:
    """As '__copy__': C++ copies a QQuickPathData whole."""
    return QQuickPathData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickPathData::QQuickPathData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathdata.html#QQuickPathData
    """
    #  QQuickPathData::QQuickPathData()
    self._noteCreation(QQuickPathData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickPathDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickPathData) -> None:
    """
    Notes what was given, for Qt's 'QQuickPathData::QQuickPathData(const
    QQuickPathData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathdata.html#QQuickPathData

    Parameters
    ----------

    other : QQuickPathData
      Passed on as a value: Qt reads the C++ QQuickPathData, which stays
      Python's own.
    """
    #  QQuickPathData::QQuickPathData(const QQuickPathData &other)
    self._noteCreation(QQuickPathData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN14QQuickPathDataC1ERKS_', self._valueOf(other),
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
