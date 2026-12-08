"""
QAbstract3DAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qabstract3daxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstract3DAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate, QStringList
from . import QAbstract3DAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstract3DAxisPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstract3DAxisPrivate: a plain Python object
  standing in front of one C++ QAbstract3DAxisPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAbstract3DAxisPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstract3DAxisPrivate that has a ritual and that
  Python can call so far, 11 names in all: 'q_func', 'setOrientation',
  'isDefaultAxis', 'setDefaultAxis', 'setRange', 'setMin', 'setMax',
  'updateLabels', 'allowZero', 'allowNegatives', 'allowMinMaxSame'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstract3DAxisPrivate that Python can read are attributes, 15 in all:
  'm_title', 'm_labels', 'm_orientation', 'm_type', 'm_isDefaultAxis',
  'm_min', 'm_max', 'm_autoAdjust', 'm_scaleLabelsByCount', 'm_labelSize',
  'm_labelAutoAngle', 'm_titleOffset', 'm_titleVisible', 'm_labelsVisible',
  'm_titleFixed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstract3DAxis *QAbstract3DAxisPrivate::q_func() const':
    takes in Python what 'QAbstract3DAxis *QAbstract3DAxisPrivate::q_func()'
    takes.
  - Qt's 'QAbstract3DAxisPrivate::~QAbstract3DAxisPrivate()': the destructor:
    Python never removes a C++ QAbstract3DAxisPrivate.

  What to expect
  --------------

  - The C++ QAbstract3DAxisPrivate is created at the first use, not by
    'QAbstract3DAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstract3DAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  What C++ makes a QAbstract3DAxisPrivate of, unasked, where a
  #  QAbstract3DAxisPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstract3DAxisPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstract3DAxis.AxisType',)

  #  A C++ QAbstract3DAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstract3DAxisPrivate'

  #  The functions Qt calls itself that QAbstract3DAxisPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setRange': (
          ('_ZN22QAbstract3DAxisPrivate8setRangeEffb',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
               ('float', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'setMin': (
          ('_ZN22QAbstract3DAxisPrivate6setMinEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'setMax': (
          ('_ZN22QAbstract3DAxisPrivate6setMaxEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'updateLabels': (
          ('_ZN22QAbstract3DAxisPrivate12updateLabelsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'allowZero': (
          ('_ZN22QAbstract3DAxisPrivate9allowZeroEv',
           ('bool', 'number', ''),
           ()),
      ),
      'allowNegatives': (
          ('_ZN22QAbstract3DAxisPrivate14allowNegativesEv',
           ('bool', 'number', ''),
           ()),
      ),
      'allowMinMaxSame': (
          ('_ZN22QAbstract3DAxisPrivate15allowMinMaxSameEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DAxisPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_title = Field()
  m_labels = Field()
  m_orientation = Field()
  m_type = Field()
  m_isDefaultAxis = Field()
  m_min = Field()
  m_max = Field()
  m_autoAdjust = Field()
  m_scaleLabelsByCount = Field()
  m_labelSize = Field()
  m_labelAutoAngle = Field()
  m_titleOffset = Field()
  m_titleVisible = Field()
  m_labelsVisible = Field()
  m_titleFixed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString QAbstract3DAxisPrivate::m_title'.
    """
    #  reads the data member QString QAbstract3DAxisPrivate::m_title
    return self.uglySide.call('ritual_get_22QAbstract3DAxisPrivate7m_title')

  @m_labels.GET
  def _getM_labels(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QAbstract3DAxisPrivate::m_labels' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstract3DAxisPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QAbstract3DAxisPrivate::m_labels
    address = self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate8m_labels',
    )
    return QStringList._cuteInside(address, self)

  @m_orientation.GET
  def _getM_orientation(self) -> QAbstract3DAxis.AxisOrientation:
    """
    Reads Qt's data member 'QAbstract3DAxis::AxisOrientation
    QAbstract3DAxisPrivate::m_orientation'.
    """
    #  reads the data member QAbstract3DAxis::AxisOrientation
    #      QAbstract3DAxisPrivate::m_orientation
    return QAbstract3DAxis.AxisOrientation(self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate13m_orientation',
    ))

  @m_type.GET
  def _getM_type(self) -> QAbstract3DAxis.AxisType:
    """
    Reads Qt's data member 'QAbstract3DAxis::AxisType
    QAbstract3DAxisPrivate::m_type'.
    """
    #  reads the data member QAbstract3DAxis::AxisType
    #      QAbstract3DAxisPrivate::m_type
    return QAbstract3DAxis.AxisType(self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate6m_type',
    ))

  @m_isDefaultAxis.GET
  def _getM_isDefaultAxis(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DAxisPrivate::m_isDefaultAxis'.
    """
    #  reads the data member bool QAbstract3DAxisPrivate::m_isDefaultAxis
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate15m_isDefaultAxis',
    )

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'float QAbstract3DAxisPrivate::m_min'.
    """
    #  reads the data member float QAbstract3DAxisPrivate::m_min
    return self.uglySide.call('ritual_get_22QAbstract3DAxisPrivate5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'float QAbstract3DAxisPrivate::m_max'.
    """
    #  reads the data member float QAbstract3DAxisPrivate::m_max
    return self.uglySide.call('ritual_get_22QAbstract3DAxisPrivate5m_max')

  @m_autoAdjust.GET
  def _getM_autoAdjust(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DAxisPrivate::m_autoAdjust'.
    """
    #  reads the data member bool QAbstract3DAxisPrivate::m_autoAdjust
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate12m_autoAdjust',
    )

  @m_scaleLabelsByCount.GET
  def _getM_scaleLabelsByCount(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DAxisPrivate::m_scaleLabelsByCount'.
    """
    #  reads the data member bool
    #      QAbstract3DAxisPrivate::m_scaleLabelsByCount
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate20m_scaleLabelsByCount',
    )

  @m_labelSize.GET
  def _getM_labelSize(self) -> float:
    """
    Reads Qt's data member 'qreal QAbstract3DAxisPrivate::m_labelSize'.
    """
    #  reads the data member qreal QAbstract3DAxisPrivate::m_labelSize
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate11m_labelSize',
    )

  @m_labelAutoAngle.GET
  def _getM_labelAutoAngle(self) -> float:
    """
    Reads Qt's data member 'float QAbstract3DAxisPrivate::m_labelAutoAngle'.
    """
    #  reads the data member float QAbstract3DAxisPrivate::m_labelAutoAngle
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate16m_labelAutoAngle',
    )

  @m_titleOffset.GET
  def _getM_titleOffset(self) -> float:
    """
    Reads Qt's data member 'float QAbstract3DAxisPrivate::m_titleOffset'.
    """
    #  reads the data member float QAbstract3DAxisPrivate::m_titleOffset
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate13m_titleOffset',
    )

  @m_titleVisible.GET
  def _getM_titleVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DAxisPrivate::m_titleVisible'.
    """
    #  reads the data member bool QAbstract3DAxisPrivate::m_titleVisible
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate14m_titleVisible',
    )

  @m_labelsVisible.GET
  def _getM_labelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DAxisPrivate::m_labelsVisible'.
    """
    #  reads the data member bool QAbstract3DAxisPrivate::m_labelsVisible
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate15m_labelsVisible',
    )

  @m_titleFixed.GET
  def _getM_titleFixed(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DAxisPrivate::m_titleFixed'.
    """
    #  reads the data member bool QAbstract3DAxisPrivate::m_titleFixed
    return self.uglySide.call(
        'ritual_get_22QAbstract3DAxisPrivate12m_titleFixed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstract3DAxisPrivate::m_title'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString QAbstract3DAxisPrivate::m_title
    self.uglySide.call('ritual_set_22QAbstract3DAxisPrivate7m_title', value)

  @m_labels.SET
  def _setM_labels(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QAbstract3DAxisPrivate::m_labels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_labels', value, QStringList)
    #  writes the data member QStringList QAbstract3DAxisPrivate::m_labels
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate8m_labels', self._valueOf(value),
    )

  @m_orientation.SET
  def _setM_orientation(
      self,
      value: QAbstract3DAxis.AxisOrientation,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis::AxisOrientation
    QAbstract3DAxisPrivate::m_orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DAxis.AxisOrientation):
      raise TypeException(
          'm_orientation', value, QAbstract3DAxis.AxisOrientation)
    #  writes the data member QAbstract3DAxis::AxisOrientation
    #      QAbstract3DAxisPrivate::m_orientation
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate13m_orientation', value.value,
    )

  @m_type.SET
  def _setM_type(self, value: QAbstract3DAxis.AxisType) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis::AxisType
    QAbstract3DAxisPrivate::m_type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DAxis.AxisType):
      raise TypeException('m_type', value, QAbstract3DAxis.AxisType)
    #  writes the data member QAbstract3DAxis::AxisType
    #      QAbstract3DAxisPrivate::m_type
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate6m_type', value.value,
    )

  @m_isDefaultAxis.SET
  def _setM_isDefaultAxis(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DAxisPrivate::m_isDefaultAxis'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDefaultAxis', value, bool)
    #  writes the data member bool QAbstract3DAxisPrivate::m_isDefaultAxis
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate15m_isDefaultAxis', value,
    )

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAbstract3DAxisPrivate::m_min'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member float QAbstract3DAxisPrivate::m_min
    self.uglySide.call('ritual_set_22QAbstract3DAxisPrivate5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAbstract3DAxisPrivate::m_max'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member float QAbstract3DAxisPrivate::m_max
    self.uglySide.call('ritual_set_22QAbstract3DAxisPrivate5m_max', value)

  @m_autoAdjust.SET
  def _setM_autoAdjust(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DAxisPrivate::m_autoAdjust'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoAdjust', value, bool)
    #  writes the data member bool QAbstract3DAxisPrivate::m_autoAdjust
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate12m_autoAdjust', value,
    )

  @m_scaleLabelsByCount.SET
  def _setM_scaleLabelsByCount(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DAxisPrivate::m_scaleLabelsByCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_scaleLabelsByCount', value, bool)
    #  writes the data member bool
    #      QAbstract3DAxisPrivate::m_scaleLabelsByCount
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate20m_scaleLabelsByCount', value,
    )

  @m_labelSize.SET
  def _setM_labelSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAbstract3DAxisPrivate::m_labelSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelSize', value, int, float)
    #  writes the data member qreal QAbstract3DAxisPrivate::m_labelSize
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate11m_labelSize', value,
    )

  @m_labelAutoAngle.SET
  def _setM_labelAutoAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAbstract3DAxisPrivate::m_labelAutoAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelAutoAngle', value, int, float)
    #  writes the data member float QAbstract3DAxisPrivate::m_labelAutoAngle
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate16m_labelAutoAngle', value,
    )

  @m_titleOffset.SET
  def _setM_titleOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAbstract3DAxisPrivate::m_titleOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_titleOffset', value, int, float)
    #  writes the data member float QAbstract3DAxisPrivate::m_titleOffset
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate13m_titleOffset', value,
    )

  @m_titleVisible.SET
  def _setM_titleVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DAxisPrivate::m_titleVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleVisible', value, bool)
    #  writes the data member bool QAbstract3DAxisPrivate::m_titleVisible
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate14m_titleVisible', value,
    )

  @m_labelsVisible.SET
  def _setM_labelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DAxisPrivate::m_labelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsVisible', value, bool)
    #  writes the data member bool QAbstract3DAxisPrivate::m_labelsVisible
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate15m_labelsVisible', value,
    )

  @m_titleFixed.SET
  def _setM_titleFixed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DAxisPrivate::m_titleFixed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleFixed', value, bool)
    #  writes the data member bool QAbstract3DAxisPrivate::m_titleFixed
    self.uglySide.call(
        'ritual_set_22QAbstract3DAxisPrivate12m_titleFixed', value,
    )

  @overload(QAbstract3DAxis.AxisOrientation)
  def setOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstract3DAxisPrivate::setOrientation(QAbstract3DAxis::AxisOrientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#setOrientation

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.
    """
    #  void QAbstract3DAxisPrivate::setOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation)
    self.uglySide.call(
        'ritual_ZN22QAbstract3DAxisPrivate14setOrientationEN15QAbstract3DAx'
        'is15AxisOrientationE',
        orientation.value,
    )

  @overload(bool)
  def setDefaultAxis(self, isDefault: bool) -> None:
    """
    Calls Qt's 'void QAbstract3DAxisPrivate::setDefaultAxis(bool isDefault)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#setDefaultAxis

    Parameters
    ----------

    isDefault : bool
      Passed on as it is.
    """
    #  void QAbstract3DAxisPrivate::setDefaultAxis(bool isDefault)
    self.uglySide.call(
        'ritual_ZN22QAbstract3DAxisPrivate14setDefaultAxisEb', isDefault,
    )

  @overload(float, float)
  @overload(float, float, bool)
  def setRange(
      self,
      min: float,
      max: float,
      suppressWarnings: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QAbstract3DAxisPrivate::setRange(float min, float max,
    bool suppressWarnings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.

    suppressWarnings : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QAbstract3DAxisPrivate::setRange(float min, float max, bool
    #      suppressWarnings)
    ritual = 'ritual_ZN22QAbstract3DAxisPrivate8setRangeEffb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstract3DAxisPrivate8setRangeEffb'
    self.uglySide.call(ritual, min, max, suppressWarnings)

  @overload(float)
  def setMin(self, min: float) -> None:
    """
    Calls Qt's 'void QAbstract3DAxisPrivate::setMin(float min)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstract3daxisprivate.html#setMin

    Parameters
    ----------

    min : float
      Passed on as it is.
    """
    #  void QAbstract3DAxisPrivate::setMin(float min)
    ritual = 'ritual_ZN22QAbstract3DAxisPrivate6setMinEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstract3DAxisPrivate6setMinEf'
    self.uglySide.call(ritual, min)

  @overload(float)
  def setMax(self, max: float) -> None:
    """
    Calls Qt's 'void QAbstract3DAxisPrivate::setMax(float max)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstract3daxisprivate.html#setMax

    Parameters
    ----------

    max : float
      Passed on as it is.
    """
    #  void QAbstract3DAxisPrivate::setMax(float max)
    ritual = 'ritual_ZN22QAbstract3DAxisPrivate6setMaxEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstract3DAxisPrivate6setMaxEf'
    self.uglySide.call(ritual, max)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstract3DAxis.AxisType)
  def __init__(self, type: QAbstract3DAxis.AxisType) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DAxisPrivate::QAbstract3DAxisPrivate(QAbstract3DAxis::AxisType
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#QAbstract3DAxisPrivate

    Parameters
    ----------

    type : QAbstract3DAxis.AxisType
      Passed on as its number.
    """
    #  QAbstract3DAxisPrivate::QAbstract3DAxisPrivate(QAbstract3DAxis::
    #      AxisType type)
    self._noteCreation(QAbstract3DAxisPrivate, lambda: Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN22QAbstract3DAxisPrivateC1EN15QAbstract3DAxis8AxisTypeE',
        type.value,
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

  def q_func(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *QAbstract3DAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstract3daxisprivate.html#q_func

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QAbstract3DAxisPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QAbstract3DAxisPrivate6q_funcEv',
    )
    return QAbstract3DAxis._cuteAt(address)

  def isDefaultAxis(self) -> bool:
    """
    Calls Qt's 'bool QAbstract3DAxisPrivate::isDefaultAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#isDefaultAxis
    """
    #  bool QAbstract3DAxisPrivate::isDefaultAxis()
    return self.uglySide.call(
        'ritual_ZN22QAbstract3DAxisPrivate13isDefaultAxisEv',
    )

  def updateLabels(self) -> None:
    """
    Calls Qt's 'void QAbstract3DAxisPrivate::updateLabels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#updateLabels
    """
    #  void QAbstract3DAxisPrivate::updateLabels()
    ritual = 'ritual_ZN22QAbstract3DAxisPrivate12updateLabelsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstract3DAxisPrivate12updateLabelsEv'
    self.uglySide.call(ritual)

  @abstract
  def allowZero(self) -> bool:
    """
    Qt's 'bool QAbstract3DAxisPrivate::allowZero()', an abstract method: a
    class built on QAbstract3DAxisPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#allowZero
    """

  @abstract
  def allowNegatives(self) -> bool:
    """
    Qt's 'bool QAbstract3DAxisPrivate::allowNegatives()', an abstract method:
    a class built on QAbstract3DAxisPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#allowNegatives
    """

  @abstract
  def allowMinMaxSame(self) -> bool:
    """
    Qt's 'bool QAbstract3DAxisPrivate::allowMinMaxSame()', an abstract
    method: a class built on QAbstract3DAxisPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3daxisprivate.html#allowMinMaxSame
    """
