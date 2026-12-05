"""
QPieSlicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qpieslice_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPieSlicePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QPieSlice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPieSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPieSeries = WAIT['QtGraphs:QPieSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPieSlicePrivate(QObjectPrivate):
  """
  The cute side of Qt's QPieSlicePrivate: a plain Python object standing in
  front of one C++ QPieSlicePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QPieSlicePrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPieSlicePrivate that has a ritual and that Python
  can call so far, 10 names in all: 'get', 'setPercentage', 'setStartAngle',
  'setAngleSpan', 'updateData', 'updateSeries', 'handleSliceChange',
  'setLabelVisible', 'setLabelPosition', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QPieSlicePrivate
  that Python can read are attributes, 31 in all: 'm_labelText',
  'm_isLabelVisible', 'm_labelPosition', 'm_color', 'm_labelColor',
  'm_labelFont', 'm_labelArmLengthFactor', 'm_value', 'm_percentage',
  'm_startAngle', 'm_angleSpan', 'm_hideLabel', 'm_isExploded',
  'm_explodeDistanceFactor', 'm_labelDirty', 'm_borderColor',
  'm_borderWidth', 'm_shapePainterPath', 'm_labelPainterPath',
  'm_isLabelPathVisible', 'm_labelItem', 'm_shapePath', 'm_labelShape',
  'm_labelPath', 'm_largeArc', 'm_centerLine', 'm_labelArm', 'm_series',
  'm_sum', 'm_subSlices', 'm_subSlicesRatio'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPieSlicePrivate *QPieSlicePrivate::get(const QPieSlice
    *item)': takes in Python what 'QPieSlicePrivate
    *QPieSlicePrivate::get(QPieSlice *item)' takes.
  - Qt's 'QPieSlicePrivate::~QPieSlicePrivate()': the destructor: Python
    never removes a C++ QPieSlicePrivate.
  - Qt's 'const QPieSlice *QPieSlicePrivate::q_func() const': takes in Python
    what 'QPieSlice *QPieSlicePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QPieSlicePrivate is created at the first use, not by
    'QPieSlicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPieSlicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPieSlice)
  @overload(NoneType)
  def get(item: Optional[QPieSlice]) -> Optional[QPieSlicePrivate]:
    """
    Calls Qt's 'QPieSlicePrivate *QPieSlicePrivate::get(QPieSlice *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qpiesliceprivate.html#get

    Parameters
    ----------

    item : Optional[QPieSlice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPieSlicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPieSlicePrivate *QPieSlicePrivate::get(QPieSlice *item)
    address = Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QPieSlicePrivate3getEP9QPieSlice',
        CuteMixin._addressOf(item),
    )
    return QPieSlicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPieSlicePrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QPieSlicePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPieSlicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPieSlicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_labelText = Field()
  m_isLabelVisible = Field()
  m_labelPosition = Field()
  m_color = Field()
  m_labelColor = Field()
  m_labelFont = Field()
  m_labelArmLengthFactor = Field()
  m_value = Field()
  m_percentage = Field()
  m_startAngle = Field()
  m_angleSpan = Field()
  m_hideLabel = Field()
  m_isExploded = Field()
  m_explodeDistanceFactor = Field()
  m_labelDirty = Field()
  m_borderColor = Field()
  m_borderWidth = Field()
  m_shapePainterPath = Field()
  m_labelPainterPath = Field()
  m_isLabelPathVisible = Field()
  m_labelItem = Field()
  m_shapePath = Field()
  m_labelShape = Field()
  m_labelPath = Field()
  m_largeArc = Field()
  m_centerLine = Field()
  m_labelArm = Field()
  m_series = Field()
  m_sum = Field()
  m_subSlices = Field()
  m_subSlicesRatio = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_labelText.GET
  def _getM_labelText(self) -> str:
    """
    Reads Qt's data member 'QString QPieSlicePrivate::m_labelText'.
    """
    #  reads the data member QString QPieSlicePrivate::m_labelText
    return self.uglySide.call('ritual_get_16QPieSlicePrivate11m_labelText')

  @m_isLabelVisible.GET
  def _getM_isLabelVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QPieSlicePrivate::m_isLabelVisible'.
    """
    #  reads the data member bool QPieSlicePrivate::m_isLabelVisible
    return self.uglySide.call(
        'ritual_get_16QPieSlicePrivate16m_isLabelVisible',
    )

  @m_labelPosition.GET
  def _getM_labelPosition(self) -> QPieSlice.LabelPosition:
    """
    Reads Qt's data member 'QPieSlice::LabelPosition
    QPieSlicePrivate::m_labelPosition'.
    """
    #  reads the data member QPieSlice::LabelPosition
    #      QPieSlicePrivate::m_labelPosition
    return QPieSlice.LabelPosition(self.uglySide.call(
        'ritual_get_16QPieSlicePrivate15m_labelPosition',
    ))

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QPieSlicePrivate::m_color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QPieSlicePrivate::m_color
    address = self.uglySide.call('ritual_get_16QPieSlicePrivate7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelColor.GET
  def _getM_labelColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QPieSlicePrivate::m_labelColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QPieSlicePrivate::m_labelColor
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate12m_labelColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelFont.GET
  def _getM_labelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QPieSlicePrivate::m_labelFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QPieSlicePrivate::m_labelFont
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate11m_labelFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_labelArmLengthFactor.GET
  def _getM_labelArmLengthFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_labelArmLengthFactor'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_labelArmLengthFactor
    return self.uglySide.call(
        'ritual_get_16QPieSlicePrivate22m_labelArmLengthFactor',
    )

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_value'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_value
    return self.uglySide.call('ritual_get_16QPieSlicePrivate7m_value')

  @m_percentage.GET
  def _getM_percentage(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_percentage'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_percentage
    return self.uglySide.call('ritual_get_16QPieSlicePrivate12m_percentage')

  @m_startAngle.GET
  def _getM_startAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_startAngle'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_startAngle
    return self.uglySide.call('ritual_get_16QPieSlicePrivate12m_startAngle')

  @m_angleSpan.GET
  def _getM_angleSpan(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_angleSpan'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_angleSpan
    return self.uglySide.call('ritual_get_16QPieSlicePrivate11m_angleSpan')

  @m_hideLabel.GET
  def _getM_hideLabel(self) -> bool:
    """
    Reads Qt's data member 'bool QPieSlicePrivate::m_hideLabel'.
    """
    #  reads the data member bool QPieSlicePrivate::m_hideLabel
    return self.uglySide.call('ritual_get_16QPieSlicePrivate11m_hideLabel')

  @m_isExploded.GET
  def _getM_isExploded(self) -> bool:
    """
    Reads Qt's data member 'bool QPieSlicePrivate::m_isExploded'.
    """
    #  reads the data member bool QPieSlicePrivate::m_isExploded
    return self.uglySide.call('ritual_get_16QPieSlicePrivate12m_isExploded')

  @m_explodeDistanceFactor.GET
  def _getM_explodeDistanceFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_explodeDistanceFactor'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_explodeDistanceFactor
    return self.uglySide.call(
        'ritual_get_16QPieSlicePrivate23m_explodeDistanceFactor',
    )

  @m_labelDirty.GET
  def _getM_labelDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QPieSlicePrivate::m_labelDirty'.
    """
    #  reads the data member bool QPieSlicePrivate::m_labelDirty
    return self.uglySide.call('ritual_get_16QPieSlicePrivate12m_labelDirty')

  @m_borderColor.GET
  def _getM_borderColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QPieSlicePrivate::m_borderColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QPieSlicePrivate::m_borderColor
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate13m_borderColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_borderWidth.GET
  def _getM_borderWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_borderWidth'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_borderWidth
    return self.uglySide.call('ritual_get_16QPieSlicePrivate13m_borderWidth')

  @m_shapePainterPath.GET
  def _getM_shapePainterPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath
    QPieSlicePrivate::m_shapePainterPath' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPieSlicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath
    #      QPieSlicePrivate::m_shapePainterPath
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate18m_shapePainterPath',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_labelPainterPath.GET
  def _getM_labelPainterPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath
    QPieSlicePrivate::m_labelPainterPath' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPieSlicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath
    #      QPieSlicePrivate::m_labelPainterPath
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate18m_labelPainterPath',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_isLabelPathVisible.GET
  def _getM_isLabelPathVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QPieSlicePrivate::m_isLabelPathVisible'.
    """
    #  reads the data member bool QPieSlicePrivate::m_isLabelPathVisible
    return self.uglySide.call(
        'ritual_get_16QPieSlicePrivate20m_isLabelPathVisible',
    )

  @m_labelItem.GET
  def _getM_labelItem(self) -> Optional[QQuickText]:
    """
    Reads Qt's data member 'QQuickText * QPieSlicePrivate::m_labelItem'.
    """
    #  reads the data member QQuickText * QPieSlicePrivate::m_labelItem
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate11m_labelItem',
    )
    from ..QtQuick import QQuickText
    return QQuickText._cuteAt(address)

  @m_shapePath.GET
  def _getM_shapePath(self) -> Optional[QQuickShapePath]:
    """
    Reads Qt's data member 'QQuickShapePath * QPieSlicePrivate::m_shapePath'.
    """
    #  reads the data member QQuickShapePath * QPieSlicePrivate::m_shapePath
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate11m_shapePath',
    )
    from ..QtQuickShapes import QQuickShapePath
    return QQuickShapePath._cuteAt(address)

  @m_labelShape.GET
  def _getM_labelShape(self) -> Optional[QQuickShape]:
    """
    Reads Qt's data member 'QQuickShape * QPieSlicePrivate::m_labelShape'.
    """
    #  reads the data member QQuickShape * QPieSlicePrivate::m_labelShape
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate12m_labelShape',
    )
    from ..QtQuickShapes import QQuickShape
    return QQuickShape._cuteAt(address)

  @m_labelPath.GET
  def _getM_labelPath(self) -> Optional[QQuickShapePath]:
    """
    Reads Qt's data member 'QQuickShapePath * QPieSlicePrivate::m_labelPath'.
    """
    #  reads the data member QQuickShapePath * QPieSlicePrivate::m_labelPath
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate11m_labelPath',
    )
    from ..QtQuickShapes import QQuickShapePath
    return QQuickShapePath._cuteAt(address)

  @m_largeArc.GET
  def _getM_largeArc(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPieSlicePrivate::m_largeArc' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPieSlicePrivate::m_largeArc
    address = self.uglySide.call('ritual_get_16QPieSlicePrivate10m_largeArc')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_centerLine.GET
  def _getM_centerLine(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPieSlicePrivate::m_centerLine' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPieSlicePrivate::m_centerLine
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate12m_centerLine',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_labelArm.GET
  def _getM_labelArm(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPieSlicePrivate::m_labelArm' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPieSlicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPieSlicePrivate::m_labelArm
    address = self.uglySide.call('ritual_get_16QPieSlicePrivate10m_labelArm')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_series.GET
  def _getM_series(self) -> Optional[QPieSeries]:
    """
    Reads Qt's data member 'QPieSeries * QPieSlicePrivate::m_series'.
    """
    #  reads the data member QPieSeries * QPieSlicePrivate::m_series
    address = self.uglySide.call('ritual_get_16QPieSlicePrivate8m_series')
    from . import QPieSeries
    return QPieSeries._cuteAt(address)

  @m_sum.GET
  def _getM_sum(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_sum'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_sum
    return self.uglySide.call('ritual_get_16QPieSlicePrivate5m_sum')

  @m_subSlices.GET
  def _getM_subSlices(self) -> QList[QPieSlice]:
    """
    Reads Qt's data member 'QList<QPieSlice *> QPieSlicePrivate::m_subSlices'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPieSlicePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPieSlice *> QPieSlicePrivate::m_subSlices
    address = self.uglySide.call(
        'ritual_get_16QPieSlicePrivate11m_subSlices',
    )
    return QList[QPieSlice]._cuteInside(address, self)

  @m_subSlicesRatio.GET
  def _getM_subSlicesRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QPieSlicePrivate::m_subSlicesRatio'.
    """
    #  reads the data member qreal QPieSlicePrivate::m_subSlicesRatio
    return self.uglySide.call(
        'ritual_get_16QPieSlicePrivate16m_subSlicesRatio',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_labelText.SET
  def _setM_labelText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPieSlicePrivate::m_labelText'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_labelText', value, str)
    #  writes the data member QString QPieSlicePrivate::m_labelText
    self.uglySide.call('ritual_set_16QPieSlicePrivate11m_labelText', value)

  @m_isLabelVisible.SET
  def _setM_isLabelVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPieSlicePrivate::m_isLabelVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isLabelVisible', value, bool)
    #  writes the data member bool QPieSlicePrivate::m_isLabelVisible
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate16m_isLabelVisible', value,
    )

  @m_labelPosition.SET
  def _setM_labelPosition(self, value: QPieSlice.LabelPosition) -> None:
    """
    Writes Qt's data member 'QPieSlice::LabelPosition
    QPieSlicePrivate::m_labelPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPieSlice.LabelPosition):
      raise TypeException('m_labelPosition', value, QPieSlice.LabelPosition)
    #  writes the data member QPieSlice::LabelPosition
    #      QPieSlicePrivate::m_labelPosition
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate15m_labelPosition', value.value,
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QPieSlicePrivate::m_color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QPieSlicePrivate::m_color
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate7m_color', self._valueOf(value),
    )

  @m_labelColor.SET
  def _setM_labelColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QPieSlicePrivate::m_labelColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelColor', value, QColor)
    #  writes the data member QColor QPieSlicePrivate::m_labelColor
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate12m_labelColor', self._valueOf(value),
    )

  @m_labelFont.SET
  def _setM_labelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QPieSlicePrivate::m_labelFont'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelFont', value, QFont)
    #  writes the data member QFont QPieSlicePrivate::m_labelFont
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate11m_labelFont', self._valueOf(value),
    )

  @m_labelArmLengthFactor.SET
  def _setM_labelArmLengthFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_labelArmLengthFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelArmLengthFactor', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_labelArmLengthFactor
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate22m_labelArmLengthFactor', value,
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_value
    self.uglySide.call('ritual_set_16QPieSlicePrivate7m_value', value)

  @m_percentage.SET
  def _setM_percentage(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_percentage'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_percentage', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_percentage
    self.uglySide.call('ritual_set_16QPieSlicePrivate12m_percentage', value)

  @m_startAngle.SET
  def _setM_startAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_startAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_startAngle', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_startAngle
    self.uglySide.call('ritual_set_16QPieSlicePrivate12m_startAngle', value)

  @m_angleSpan.SET
  def _setM_angleSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_angleSpan'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_angleSpan', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_angleSpan
    self.uglySide.call('ritual_set_16QPieSlicePrivate11m_angleSpan', value)

  @m_hideLabel.SET
  def _setM_hideLabel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPieSlicePrivate::m_hideLabel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hideLabel', value, bool)
    #  writes the data member bool QPieSlicePrivate::m_hideLabel
    self.uglySide.call('ritual_set_16QPieSlicePrivate11m_hideLabel', value)

  @m_isExploded.SET
  def _setM_isExploded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPieSlicePrivate::m_isExploded'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isExploded', value, bool)
    #  writes the data member bool QPieSlicePrivate::m_isExploded
    self.uglySide.call('ritual_set_16QPieSlicePrivate12m_isExploded', value)

  @m_explodeDistanceFactor.SET
  def _setM_explodeDistanceFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QPieSlicePrivate::m_explodeDistanceFactor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_explodeDistanceFactor', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_explodeDistanceFactor
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate23m_explodeDistanceFactor', value,
    )

  @m_labelDirty.SET
  def _setM_labelDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPieSlicePrivate::m_labelDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelDirty', value, bool)
    #  writes the data member bool QPieSlicePrivate::m_labelDirty
    self.uglySide.call('ritual_set_16QPieSlicePrivate12m_labelDirty', value)

  @m_borderColor.SET
  def _setM_borderColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QPieSlicePrivate::m_borderColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_borderColor', value, QColor)
    #  writes the data member QColor QPieSlicePrivate::m_borderColor
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate13m_borderColor', self._valueOf(value),
    )

  @m_borderWidth.SET
  def _setM_borderWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_borderWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_borderWidth', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_borderWidth
    self.uglySide.call('ritual_set_16QPieSlicePrivate13m_borderWidth', value)

  @m_shapePainterPath.SET
  def _setM_shapePainterPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QPieSlicePrivate::m_shapePainterPath'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_shapePainterPath', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QPieSlicePrivate::m_shapePainterPath
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate18m_shapePainterPath',
        self._valueOf(value),
    )

  @m_labelPainterPath.SET
  def _setM_labelPainterPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QPieSlicePrivate::m_labelPainterPath'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_labelPainterPath', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QPieSlicePrivate::m_labelPainterPath
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate18m_labelPainterPath',
        self._valueOf(value),
    )

  @m_isLabelPathVisible.SET
  def _setM_isLabelPathVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPieSlicePrivate::m_isLabelPathVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isLabelPathVisible', value, bool)
    #  writes the data member bool QPieSlicePrivate::m_isLabelPathVisible
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate20m_isLabelPathVisible', value,
    )

  @m_labelItem.SET
  def _setM_labelItem(self, value: QQuickText) -> None:
    """
    Writes Qt's data member 'QQuickText * QPieSlicePrivate::m_labelItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickText
    if not isinstance(value, (QQuickText, NoneType)):
      raise TypeException('m_labelItem', value, QQuickText, NoneType)
    #  writes the data member QQuickText * QPieSlicePrivate::m_labelItem
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate11m_labelItem', self._addressOf(value),
    )

  @m_shapePath.SET
  def _setM_shapePath(self, value: QQuickShapePath) -> None:
    """
    Writes Qt's data member 'QQuickShapePath *
    QPieSlicePrivate::m_shapePath'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShapePath
    if not isinstance(value, (QQuickShapePath, NoneType)):
      raise TypeException('m_shapePath', value, QQuickShapePath, NoneType)
    #  writes the data member QQuickShapePath * QPieSlicePrivate::m_shapePath
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate11m_shapePath', self._addressOf(value),
    )

  @m_labelShape.SET
  def _setM_labelShape(self, value: QQuickShape) -> None:
    """
    Writes Qt's data member 'QQuickShape * QPieSlicePrivate::m_labelShape'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShape
    if not isinstance(value, (QQuickShape, NoneType)):
      raise TypeException('m_labelShape', value, QQuickShape, NoneType)
    #  writes the data member QQuickShape * QPieSlicePrivate::m_labelShape
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate12m_labelShape',
        self._addressOf(value),
    )

  @m_labelPath.SET
  def _setM_labelPath(self, value: QQuickShapePath) -> None:
    """
    Writes Qt's data member 'QQuickShapePath *
    QPieSlicePrivate::m_labelPath'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShapePath
    if not isinstance(value, (QQuickShapePath, NoneType)):
      raise TypeException('m_labelPath', value, QQuickShapePath, NoneType)
    #  writes the data member QQuickShapePath * QPieSlicePrivate::m_labelPath
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate11m_labelPath', self._addressOf(value),
    )

  @m_largeArc.SET
  def _setM_largeArc(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPieSlicePrivate::m_largeArc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_largeArc', value, QPointF)
    #  writes the data member QPointF QPieSlicePrivate::m_largeArc
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate10m_largeArc',
        self._valueOf(value, 'QPointF'),
    )

  @m_centerLine.SET
  def _setM_centerLine(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPieSlicePrivate::m_centerLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_centerLine', value, QPointF)
    #  writes the data member QPointF QPieSlicePrivate::m_centerLine
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate12m_centerLine',
        self._valueOf(value, 'QPointF'),
    )

  @m_labelArm.SET
  def _setM_labelArm(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPieSlicePrivate::m_labelArm'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_labelArm', value, QPointF)
    #  writes the data member QPointF QPieSlicePrivate::m_labelArm
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate10m_labelArm',
        self._valueOf(value, 'QPointF'),
    )

  @m_series.SET
  def _setM_series(self, value: QPieSeries) -> None:
    """
    Writes Qt's data member 'QPieSeries * QPieSlicePrivate::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPieSeries
    if not isinstance(value, (QPieSeries, NoneType)):
      raise TypeException('m_series', value, QPieSeries, NoneType)
    #  writes the data member QPieSeries * QPieSlicePrivate::m_series
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate8m_series', self._addressOf(value),
    )

  @m_sum.SET
  def _setM_sum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_sum'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sum', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_sum
    self.uglySide.call('ritual_set_16QPieSlicePrivate5m_sum', value)

  @m_subSlices.SET
  def _setM_subSlices(self, value: QList[QPieSlice]) -> None:
    """
    Writes Qt's data member 'QList<QPieSlice *>
    QPieSlicePrivate::m_subSlices'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPieSlice](value)
    if not isinstance(value, QList[QPieSlice]):
      raise TypeException('m_subSlices', value, QList[QPieSlice])
    #  writes the data member QList<QPieSlice *>
    #      QPieSlicePrivate::m_subSlices
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate11m_subSlices', self._valueOf(value),
    )

  @m_subSlicesRatio.SET
  def _setM_subSlicesRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPieSlicePrivate::m_subSlicesRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_subSlicesRatio', value, int, float)
    #  writes the data member qreal QPieSlicePrivate::m_subSlicesRatio
    self.uglySide.call(
        'ritual_set_16QPieSlicePrivate16m_subSlicesRatio', value,
    )

  @overload(float)
  def setPercentage(self, percentage: float) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::setPercentage(qreal percentage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#setPercentage

    Parameters
    ----------

    percentage : float
      Passed on as it is.
    """
    #  void QPieSlicePrivate::setPercentage(qreal percentage)
    self.uglySide.call(
        'ritual_ZN16QPieSlicePrivate13setPercentageEd', percentage,
    )

  @overload(float)
  def setStartAngle(self, angle: float) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::setStartAngle(qreal angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#setStartAngle

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QPieSlicePrivate::setStartAngle(qreal angle)
    self.uglySide.call('ritual_ZN16QPieSlicePrivate13setStartAngleEd', angle)

  @overload(float)
  def setAngleSpan(self, span: float) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::setAngleSpan(qreal span)'.

    Qt's own words: https://doc.qt.io/qt-6/qpiesliceprivate.html#setAngleSpan

    Parameters
    ----------

    span : float
      Passed on as it is.
    """
    #  void QPieSlicePrivate::setAngleSpan(qreal span)
    self.uglySide.call('ritual_ZN16QPieSlicePrivate12setAngleSpanEd', span)

  @overload(bool)
  @overload(bool, bool)
  def setLabelVisible(
      self,
      visible: bool,
      forceHidden: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::setLabelVisible(bool visible, bool
    forceHidden)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#setLabelVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    forceHidden : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QPieSlicePrivate::setLabelVisible(bool visible, bool forceHidden)
    self.uglySide.call(
        'ritual_ZN16QPieSlicePrivate15setLabelVisibleEbb',
        visible, forceHidden,
    )

  @overload(QPieSlice.LabelPosition)
  def setLabelPosition(self, position: QPieSlice.LabelPosition) -> None:
    """
    Calls Qt's 'void
    QPieSlicePrivate::setLabelPosition(QPieSlice::LabelPosition position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#setLabelPosition

    Parameters
    ----------

    position : QPieSlice.LabelPosition
      Passed on as its number.
    """
    #  void QPieSlicePrivate::setLabelPosition(QPieSlice::LabelPosition
    #      position)
    self.uglySide.call(
        'ritual_ZN16QPieSlicePrivate16setLabelPositionEN9QPieSlice13LabelPo'
        'sitionE',
        position.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPieSlicePrivate::QPieSlicePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#QPieSlicePrivate
    """
    #  QPieSlicePrivate::QPieSlicePrivate()
    self._noteCreation(QPieSlicePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QPieSlicePrivateC1Ev',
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

  @overload()
  @overload(bool)
  def updateData(self, clearHidden: bool = False) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::updateData(bool clearHidden)'.

    Qt's own words: https://doc.qt.io/qt-6/qpiesliceprivate.html#updateData

    Parameters
    ----------

    clearHidden : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QPieSlicePrivate::updateData(bool clearHidden)
    self.uglySide.call(
        'ritual_ZN16QPieSlicePrivate10updateDataEb', clearHidden,
    )

  @overload(QPieSeries)
  @overload(NoneType)
  def updateSeries(self, series: Optional[QPieSeries]) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::updateSeries(QPieSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qpiesliceprivate.html#updateSeries

    Parameters
    ----------

    series : Optional[QPieSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPieSlicePrivate::updateSeries(QPieSeries *series)
    self.uglySide.call(
        'ritual_ZN16QPieSlicePrivate12updateSeriesEP10QPieSeries',
        self._addressOf(series),
    )

  def handleSliceChange(self) -> None:
    """
    Calls Qt's 'void QPieSlicePrivate::handleSliceChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiesliceprivate.html#handleSliceChange
    """
    #  void QPieSlicePrivate::handleSliceChange()
    self.uglySide.call('ritual_ZN16QPieSlicePrivate17handleSliceChangeEv')

  def q_func(self) -> Optional[QPieSlice]:
    """
    Calls Qt's 'QPieSlice *QPieSlicePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpiesliceprivate.html#q_func

    Returns
    -------

    Optional[QPieSlice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPieSlice *QPieSlicePrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QPieSlicePrivate6q_funcEv')
    return QPieSlice._cuteAt(address)
