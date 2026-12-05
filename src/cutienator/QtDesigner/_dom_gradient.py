"""
DomGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomGradient to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomGradientStop
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomGradientStop = WAIT['DomGradientStop']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomGradient(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomGradient: a plain Python object standing in front
  of one C++ DomGradient.

  What exists
  -----------

  Every function of Qt's DomGradient that has a ritual and that Python can
  call so far, 56 names in all: 'read', 'write', 'hasAttributeStartX',
  'attributeStartX', 'setAttributeStartX', 'clearAttributeStartX',
  'hasAttributeStartY', 'attributeStartY', 'setAttributeStartY',
  'clearAttributeStartY', 'hasAttributeEndX', 'attributeEndX',
  'setAttributeEndX', 'clearAttributeEndX', 'hasAttributeEndY',
  'attributeEndY', 'setAttributeEndY', 'clearAttributeEndY',
  'hasAttributeCentralX', 'attributeCentralX', 'setAttributeCentralX',
  'clearAttributeCentralX', 'hasAttributeCentralY', 'attributeCentralY',
  'setAttributeCentralY', 'clearAttributeCentralY', 'hasAttributeFocalX',
  'attributeFocalX', 'setAttributeFocalX', 'clearAttributeFocalX',
  'hasAttributeFocalY', 'attributeFocalY', 'setAttributeFocalY',
  'clearAttributeFocalY', 'hasAttributeRadius', 'attributeRadius',
  'setAttributeRadius', 'clearAttributeRadius', 'hasAttributeAngle',
  'attributeAngle', 'setAttributeAngle', 'clearAttributeAngle',
  'hasAttributeType', 'attributeType', 'setAttributeType',
  'clearAttributeType', 'hasAttributeSpread', 'attributeSpread',
  'setAttributeSpread', 'clearAttributeSpread', 'hasAttributeCoordinateMode',
  'attributeCoordinateMode', 'setAttributeCoordinateMode',
  'clearAttributeCoordinateMode', 'elementGradientStop',
  'setElementGradientStop'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomGradient that Python can read are
  attributes, 28 in all: 'm_attr_startX', 'm_has_attr_startX',
  'm_attr_startY', 'm_has_attr_startY', 'm_attr_endX', 'm_has_attr_endX',
  'm_attr_endY', 'm_has_attr_endY', 'm_attr_centralX', 'm_has_attr_centralX',
  'm_attr_centralY', 'm_has_attr_centralY', 'm_attr_focalX',
  'm_has_attr_focalX', 'm_attr_focalY', 'm_has_attr_focalY', 'm_attr_radius',
  'm_has_attr_radius', 'm_attr_angle', 'm_has_attr_angle', 'm_attr_type',
  'm_has_attr_type', 'm_attr_spread', 'm_has_attr_spread',
  'm_attr_coordinateMode', 'm_has_attr_coordinateMode', 'm_children',
  'm_gradientStop'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomGradient::~DomGradient()': the destructor: Python never removes
    a C++ DomGradient.

  What has no ritual
  ------------------

  4 of the 62 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomGradient is created at the first use, not by
    'DomGradient(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomGradient.
  """

  #  The enums Qt writes inside DomGradient, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomGradient::Child' of Qt, with the 1 names Qt gives in it.
    """

    GradientStop = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomGradient'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomGradient, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_startX = Field()
  m_has_attr_startX = Field()
  m_attr_startY = Field()
  m_has_attr_startY = Field()
  m_attr_endX = Field()
  m_has_attr_endX = Field()
  m_attr_endY = Field()
  m_has_attr_endY = Field()
  m_attr_centralX = Field()
  m_has_attr_centralX = Field()
  m_attr_centralY = Field()
  m_has_attr_centralY = Field()
  m_attr_focalX = Field()
  m_has_attr_focalX = Field()
  m_attr_focalY = Field()
  m_has_attr_focalY = Field()
  m_attr_radius = Field()
  m_has_attr_radius = Field()
  m_attr_angle = Field()
  m_has_attr_angle = Field()
  m_attr_type = Field()
  m_has_attr_type = Field()
  m_attr_spread = Field()
  m_has_attr_spread = Field()
  m_attr_coordinateMode = Field()
  m_has_attr_coordinateMode = Field()
  m_children = Field()
  m_gradientStop = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_startX.GET
  def _getM_attr_startX(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_startX'.
    """
    #  reads the data member double DomGradient::m_attr_startX
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_startX')

  @m_has_attr_startX.GET
  def _getM_has_attr_startX(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_startX'.
    """
    #  reads the data member bool DomGradient::m_has_attr_startX
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_startX')

  @m_attr_startY.GET
  def _getM_attr_startY(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_startY'.
    """
    #  reads the data member double DomGradient::m_attr_startY
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_startY')

  @m_has_attr_startY.GET
  def _getM_has_attr_startY(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_startY'.
    """
    #  reads the data member bool DomGradient::m_has_attr_startY
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_startY')

  @m_attr_endX.GET
  def _getM_attr_endX(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_endX'.
    """
    #  reads the data member double DomGradient::m_attr_endX
    return self.uglySide.call('ritual_get_11DomGradient11m_attr_endX')

  @m_has_attr_endX.GET
  def _getM_has_attr_endX(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_endX'.
    """
    #  reads the data member bool DomGradient::m_has_attr_endX
    return self.uglySide.call('ritual_get_11DomGradient15m_has_attr_endX')

  @m_attr_endY.GET
  def _getM_attr_endY(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_endY'.
    """
    #  reads the data member double DomGradient::m_attr_endY
    return self.uglySide.call('ritual_get_11DomGradient11m_attr_endY')

  @m_has_attr_endY.GET
  def _getM_has_attr_endY(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_endY'.
    """
    #  reads the data member bool DomGradient::m_has_attr_endY
    return self.uglySide.call('ritual_get_11DomGradient15m_has_attr_endY')

  @m_attr_centralX.GET
  def _getM_attr_centralX(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_centralX'.
    """
    #  reads the data member double DomGradient::m_attr_centralX
    return self.uglySide.call('ritual_get_11DomGradient15m_attr_centralX')

  @m_has_attr_centralX.GET
  def _getM_has_attr_centralX(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_centralX'.
    """
    #  reads the data member bool DomGradient::m_has_attr_centralX
    return self.uglySide.call(
        'ritual_get_11DomGradient19m_has_attr_centralX',
    )

  @m_attr_centralY.GET
  def _getM_attr_centralY(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_centralY'.
    """
    #  reads the data member double DomGradient::m_attr_centralY
    return self.uglySide.call('ritual_get_11DomGradient15m_attr_centralY')

  @m_has_attr_centralY.GET
  def _getM_has_attr_centralY(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_centralY'.
    """
    #  reads the data member bool DomGradient::m_has_attr_centralY
    return self.uglySide.call(
        'ritual_get_11DomGradient19m_has_attr_centralY',
    )

  @m_attr_focalX.GET
  def _getM_attr_focalX(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_focalX'.
    """
    #  reads the data member double DomGradient::m_attr_focalX
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_focalX')

  @m_has_attr_focalX.GET
  def _getM_has_attr_focalX(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_focalX'.
    """
    #  reads the data member bool DomGradient::m_has_attr_focalX
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_focalX')

  @m_attr_focalY.GET
  def _getM_attr_focalY(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_focalY'.
    """
    #  reads the data member double DomGradient::m_attr_focalY
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_focalY')

  @m_has_attr_focalY.GET
  def _getM_has_attr_focalY(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_focalY'.
    """
    #  reads the data member bool DomGradient::m_has_attr_focalY
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_focalY')

  @m_attr_radius.GET
  def _getM_attr_radius(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_radius'.
    """
    #  reads the data member double DomGradient::m_attr_radius
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_radius')

  @m_has_attr_radius.GET
  def _getM_has_attr_radius(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_radius'.
    """
    #  reads the data member bool DomGradient::m_has_attr_radius
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_radius')

  @m_attr_angle.GET
  def _getM_attr_angle(self) -> float:
    """
    Reads Qt's data member 'double DomGradient::m_attr_angle'.
    """
    #  reads the data member double DomGradient::m_attr_angle
    return self.uglySide.call('ritual_get_11DomGradient12m_attr_angle')

  @m_has_attr_angle.GET
  def _getM_has_attr_angle(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_angle'.
    """
    #  reads the data member bool DomGradient::m_has_attr_angle
    return self.uglySide.call('ritual_get_11DomGradient16m_has_attr_angle')

  @m_attr_type.GET
  def _getM_attr_type(self) -> str:
    """
    Reads Qt's data member 'QString DomGradient::m_attr_type'.
    """
    #  reads the data member QString DomGradient::m_attr_type
    return self.uglySide.call('ritual_get_11DomGradient11m_attr_type')

  @m_has_attr_type.GET
  def _getM_has_attr_type(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_type'.
    """
    #  reads the data member bool DomGradient::m_has_attr_type
    return self.uglySide.call('ritual_get_11DomGradient15m_has_attr_type')

  @m_attr_spread.GET
  def _getM_attr_spread(self) -> str:
    """
    Reads Qt's data member 'QString DomGradient::m_attr_spread'.
    """
    #  reads the data member QString DomGradient::m_attr_spread
    return self.uglySide.call('ritual_get_11DomGradient13m_attr_spread')

  @m_has_attr_spread.GET
  def _getM_has_attr_spread(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_spread'.
    """
    #  reads the data member bool DomGradient::m_has_attr_spread
    return self.uglySide.call('ritual_get_11DomGradient17m_has_attr_spread')

  @m_attr_coordinateMode.GET
  def _getM_attr_coordinateMode(self) -> str:
    """
    Reads Qt's data member 'QString DomGradient::m_attr_coordinateMode'.
    """
    #  reads the data member QString DomGradient::m_attr_coordinateMode
    return self.uglySide.call(
        'ritual_get_11DomGradient21m_attr_coordinateMode',
    )

  @m_has_attr_coordinateMode.GET
  def _getM_has_attr_coordinateMode(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradient::m_has_attr_coordinateMode'.
    """
    #  reads the data member bool DomGradient::m_has_attr_coordinateMode
    return self.uglySide.call(
        'ritual_get_11DomGradient25m_has_attr_coordinateMode',
    )

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomGradient::m_children'.
    """
    #  reads the data member uint DomGradient::m_children
    return self.uglySide.call('ritual_get_11DomGradient10m_children')

  @m_gradientStop.GET
  def _getM_gradientStop(self) -> QList[DomGradientStop]:
    """
    Reads Qt's data member 'QList<DomGradientStop *>
    DomGradient::m_gradientStop' in place: what it gives stands for the
    member itself, and a change made through it changes this DomGradient. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<DomGradientStop *>
    #      DomGradient::m_gradientStop
    address = self.uglySide.call('ritual_get_11DomGradient14m_gradientStop')
    from . import DomGradientStop
    return QList[DomGradientStop]._cuteInside(address, self)

  def hasAttributeStartX(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeStartX() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeStartX
    """
    #  bool DomGradient::hasAttributeStartX() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeStartXEv',
    )

  def attributeStartX(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeStartX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeStartX
    """
    #  double DomGradient::attributeStartX() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeStartXEv')

  def hasAttributeStartY(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeStartY() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeStartY
    """
    #  bool DomGradient::hasAttributeStartY() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeStartYEv',
    )

  def attributeStartY(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeStartY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeStartY
    """
    #  double DomGradient::attributeStartY() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeStartYEv')

  def hasAttributeEndX(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeEndX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#hasAttributeEndX
    """
    #  bool DomGradient::hasAttributeEndX() const
    return self.uglySide.call('ritual_ZNK11DomGradient16hasAttributeEndXEv')

  def attributeEndX(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeEndX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeEndX
    """
    #  double DomGradient::attributeEndX() const
    return self.uglySide.call('ritual_ZNK11DomGradient13attributeEndXEv')

  def hasAttributeEndY(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeEndY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#hasAttributeEndY
    """
    #  bool DomGradient::hasAttributeEndY() const
    return self.uglySide.call('ritual_ZNK11DomGradient16hasAttributeEndYEv')

  def attributeEndY(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeEndY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeEndY
    """
    #  double DomGradient::attributeEndY() const
    return self.uglySide.call('ritual_ZNK11DomGradient13attributeEndYEv')

  def hasAttributeCentralX(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeCentralX() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeCentralX
    """
    #  bool DomGradient::hasAttributeCentralX() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient20hasAttributeCentralXEv',
    )

  def attributeCentralX(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeCentralX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeCentralX
    """
    #  double DomGradient::attributeCentralX() const
    return self.uglySide.call('ritual_ZNK11DomGradient17attributeCentralXEv')

  def hasAttributeCentralY(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeCentralY() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeCentralY
    """
    #  bool DomGradient::hasAttributeCentralY() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient20hasAttributeCentralYEv',
    )

  def attributeCentralY(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeCentralY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeCentralY
    """
    #  double DomGradient::attributeCentralY() const
    return self.uglySide.call('ritual_ZNK11DomGradient17attributeCentralYEv')

  def hasAttributeFocalX(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeFocalX() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeFocalX
    """
    #  bool DomGradient::hasAttributeFocalX() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeFocalXEv',
    )

  def attributeFocalX(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeFocalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeFocalX
    """
    #  double DomGradient::attributeFocalX() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeFocalXEv')

  def hasAttributeFocalY(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeFocalY() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeFocalY
    """
    #  bool DomGradient::hasAttributeFocalY() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeFocalYEv',
    )

  def attributeFocalY(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeFocalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeFocalY
    """
    #  double DomGradient::attributeFocalY() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeFocalYEv')

  def hasAttributeRadius(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeRadius() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeRadius
    """
    #  bool DomGradient::hasAttributeRadius() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeRadiusEv',
    )

  def attributeRadius(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeRadius() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeRadius
    """
    #  double DomGradient::attributeRadius() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeRadiusEv')

  def hasAttributeAngle(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#hasAttributeAngle
    """
    #  bool DomGradient::hasAttributeAngle() const
    return self.uglySide.call('ritual_ZNK11DomGradient17hasAttributeAngleEv')

  def attributeAngle(self) -> float:
    """
    Calls Qt's 'double DomGradient::attributeAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeAngle
    """
    #  double DomGradient::attributeAngle() const
    return self.uglySide.call('ritual_ZNK11DomGradient14attributeAngleEv')

  def hasAttributeType(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#hasAttributeType
    """
    #  bool DomGradient::hasAttributeType() const
    return self.uglySide.call('ritual_ZNK11DomGradient16hasAttributeTypeEv')

  def attributeType(self) -> str:
    """
    Calls Qt's 'QString DomGradient::attributeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomGradient::attributeType() const
    return self.uglySide.call('ritual_ZNK11DomGradient13attributeTypeEv')

  def hasAttributeSpread(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeSpread() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeSpread
    """
    #  bool DomGradient::hasAttributeSpread() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient18hasAttributeSpreadEv',
    )

  def attributeSpread(self) -> str:
    """
    Calls Qt's 'QString DomGradient::attributeSpread() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#attributeSpread

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomGradient::attributeSpread() const
    return self.uglySide.call('ritual_ZNK11DomGradient15attributeSpreadEv')

  def hasAttributeCoordinateMode(self) -> bool:
    """
    Calls Qt's 'bool DomGradient::hasAttributeCoordinateMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#hasAttributeCoordinateMode
    """
    #  bool DomGradient::hasAttributeCoordinateMode() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient26hasAttributeCoordinateModeEv',
    )

  def attributeCoordinateMode(self) -> str:
    """
    Calls Qt's 'QString DomGradient::attributeCoordinateMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#attributeCoordinateMode

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomGradient::attributeCoordinateMode() const
    return self.uglySide.call(
        'ritual_ZNK11DomGradient23attributeCoordinateModeEv',
    )

  def elementGradientStop(self) -> QList[DomGradientStop]:
    """
    Calls Qt's 'QList<DomGradientStop *> DomGradient::elementGradientStop()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#elementGradientStop

    Returns
    -------

    QList[DomGradientStop]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomGradientStop *> DomGradient::elementGradientStop() const
    address = self.uglySide.call(
        'ritual_ZNK11DomGradient19elementGradientStopEv',
    )
    from . import DomGradientStop
    return QList[DomGradientStop]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_startX.SET
  def _setM_attr_startX(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_startX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_startX', value, int, float)
    #  writes the data member double DomGradient::m_attr_startX
    self.uglySide.call('ritual_set_11DomGradient13m_attr_startX', value)

  @m_has_attr_startX.SET
  def _setM_has_attr_startX(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_startX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_startX', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_startX
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_startX', value)

  @m_attr_startY.SET
  def _setM_attr_startY(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_startY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_startY', value, int, float)
    #  writes the data member double DomGradient::m_attr_startY
    self.uglySide.call('ritual_set_11DomGradient13m_attr_startY', value)

  @m_has_attr_startY.SET
  def _setM_has_attr_startY(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_startY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_startY', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_startY
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_startY', value)

  @m_attr_endX.SET
  def _setM_attr_endX(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_endX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_endX', value, int, float)
    #  writes the data member double DomGradient::m_attr_endX
    self.uglySide.call('ritual_set_11DomGradient11m_attr_endX', value)

  @m_has_attr_endX.SET
  def _setM_has_attr_endX(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_endX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_endX', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_endX
    self.uglySide.call('ritual_set_11DomGradient15m_has_attr_endX', value)

  @m_attr_endY.SET
  def _setM_attr_endY(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_endY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_endY', value, int, float)
    #  writes the data member double DomGradient::m_attr_endY
    self.uglySide.call('ritual_set_11DomGradient11m_attr_endY', value)

  @m_has_attr_endY.SET
  def _setM_has_attr_endY(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_endY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_endY', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_endY
    self.uglySide.call('ritual_set_11DomGradient15m_has_attr_endY', value)

  @m_attr_centralX.SET
  def _setM_attr_centralX(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_centralX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_centralX', value, int, float)
    #  writes the data member double DomGradient::m_attr_centralX
    self.uglySide.call('ritual_set_11DomGradient15m_attr_centralX', value)

  @m_has_attr_centralX.SET
  def _setM_has_attr_centralX(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_centralX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_centralX', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_centralX
    self.uglySide.call(
        'ritual_set_11DomGradient19m_has_attr_centralX', value,
    )

  @m_attr_centralY.SET
  def _setM_attr_centralY(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_centralY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_centralY', value, int, float)
    #  writes the data member double DomGradient::m_attr_centralY
    self.uglySide.call('ritual_set_11DomGradient15m_attr_centralY', value)

  @m_has_attr_centralY.SET
  def _setM_has_attr_centralY(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_centralY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_centralY', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_centralY
    self.uglySide.call(
        'ritual_set_11DomGradient19m_has_attr_centralY', value,
    )

  @m_attr_focalX.SET
  def _setM_attr_focalX(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_focalX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_focalX', value, int, float)
    #  writes the data member double DomGradient::m_attr_focalX
    self.uglySide.call('ritual_set_11DomGradient13m_attr_focalX', value)

  @m_has_attr_focalX.SET
  def _setM_has_attr_focalX(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_focalX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_focalX', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_focalX
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_focalX', value)

  @m_attr_focalY.SET
  def _setM_attr_focalY(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_focalY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_focalY', value, int, float)
    #  writes the data member double DomGradient::m_attr_focalY
    self.uglySide.call('ritual_set_11DomGradient13m_attr_focalY', value)

  @m_has_attr_focalY.SET
  def _setM_has_attr_focalY(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_focalY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_focalY', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_focalY
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_focalY', value)

  @m_attr_radius.SET
  def _setM_attr_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_radius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_radius', value, int, float)
    #  writes the data member double DomGradient::m_attr_radius
    self.uglySide.call('ritual_set_11DomGradient13m_attr_radius', value)

  @m_has_attr_radius.SET
  def _setM_has_attr_radius(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_radius'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_radius', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_radius
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_radius', value)

  @m_attr_angle.SET
  def _setM_attr_angle(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradient::m_attr_angle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_angle', value, int, float)
    #  writes the data member double DomGradient::m_attr_angle
    self.uglySide.call('ritual_set_11DomGradient12m_attr_angle', value)

  @m_has_attr_angle.SET
  def _setM_has_attr_angle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_angle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_angle', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_angle
    self.uglySide.call('ritual_set_11DomGradient16m_has_attr_angle', value)

  @m_attr_type.SET
  def _setM_attr_type(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomGradient::m_attr_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_type', value, str)
    #  writes the data member QString DomGradient::m_attr_type
    self.uglySide.call('ritual_set_11DomGradient11m_attr_type', value)

  @m_has_attr_type.SET
  def _setM_has_attr_type(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_type', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_type
    self.uglySide.call('ritual_set_11DomGradient15m_has_attr_type', value)

  @m_attr_spread.SET
  def _setM_attr_spread(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomGradient::m_attr_spread'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_spread', value, str)
    #  writes the data member QString DomGradient::m_attr_spread
    self.uglySide.call('ritual_set_11DomGradient13m_attr_spread', value)

  @m_has_attr_spread.SET
  def _setM_has_attr_spread(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_spread'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_spread', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_spread
    self.uglySide.call('ritual_set_11DomGradient17m_has_attr_spread', value)

  @m_attr_coordinateMode.SET
  def _setM_attr_coordinateMode(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomGradient::m_attr_coordinateMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_coordinateMode', value, str)
    #  writes the data member QString DomGradient::m_attr_coordinateMode
    self.uglySide.call(
        'ritual_set_11DomGradient21m_attr_coordinateMode', value,
    )

  @m_has_attr_coordinateMode.SET
  def _setM_has_attr_coordinateMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradient::m_has_attr_coordinateMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_coordinateMode', value, bool)
    #  writes the data member bool DomGradient::m_has_attr_coordinateMode
    self.uglySide.call(
        'ritual_set_11DomGradient25m_has_attr_coordinateMode', value,
    )

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomGradient::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomGradient::m_children
    self.uglySide.call('ritual_set_11DomGradient10m_children', value)

  @m_gradientStop.SET
  def _setM_gradientStop(self, value: QList[DomGradientStop]) -> None:
    """
    Writes Qt's data member 'QList<DomGradientStop *>
    DomGradient::m_gradientStop'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomGradientStop
    if isinstance(value, (list, tuple)):
      value = QList[DomGradientStop](value)
    if not isinstance(value, QList[DomGradientStop]):
      raise TypeException('m_gradientStop', value, QList[DomGradientStop])
    #  writes the data member QList<DomGradientStop *>
    #      DomGradient::m_gradientStop
    self.uglySide.call(
        'ritual_set_11DomGradient14m_gradientStop', self._valueOf(value),
    )

  @overload(float)
  def setAttributeStartX(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeStartX(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeStartX

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeStartX(double a)
    self.uglySide.call('ritual_ZN11DomGradient18setAttributeStartXEd', a)

  @overload(float)
  def setAttributeStartY(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeStartY(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeStartY

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeStartY(double a)
    self.uglySide.call('ritual_ZN11DomGradient18setAttributeStartYEd', a)

  @overload(float)
  def setAttributeEndX(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeEndX(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#setAttributeEndX

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeEndX(double a)
    self.uglySide.call('ritual_ZN11DomGradient16setAttributeEndXEd', a)

  @overload(float)
  def setAttributeEndY(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeEndY(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#setAttributeEndY

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeEndY(double a)
    self.uglySide.call('ritual_ZN11DomGradient16setAttributeEndYEd', a)

  @overload(float)
  def setAttributeCentralX(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeCentralX(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeCentralX

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeCentralX(double a)
    self.uglySide.call('ritual_ZN11DomGradient20setAttributeCentralXEd', a)

  @overload(float)
  def setAttributeCentralY(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeCentralY(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeCentralY

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeCentralY(double a)
    self.uglySide.call('ritual_ZN11DomGradient20setAttributeCentralYEd', a)

  @overload(float)
  def setAttributeFocalX(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeFocalX(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeFocalX

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeFocalX(double a)
    self.uglySide.call('ritual_ZN11DomGradient18setAttributeFocalXEd', a)

  @overload(float)
  def setAttributeFocalY(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeFocalY(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeFocalY

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeFocalY(double a)
    self.uglySide.call('ritual_ZN11DomGradient18setAttributeFocalYEd', a)

  @overload(float)
  def setAttributeRadius(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeRadius(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeRadius

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeRadius(double a)
    self.uglySide.call('ritual_ZN11DomGradient18setAttributeRadiusEd', a)

  @overload(float)
  def setAttributeAngle(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeAngle(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#setAttributeAngle

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradient::setAttributeAngle(double a)
    self.uglySide.call('ritual_ZN11DomGradient17setAttributeAngleEd', a)

  @overload(str)
  def setAttributeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeType(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#setAttributeType

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomGradient::setAttributeType(const QString &a)
    self.uglySide.call(
        'ritual_ZN11DomGradient16setAttributeTypeERK7QString', a,
    )

  @overload(str)
  def setAttributeSpread(self, a: str) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeSpread(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeSpread

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomGradient::setAttributeSpread(const QString &a)
    self.uglySide.call(
        'ritual_ZN11DomGradient18setAttributeSpreadERK7QString', a,
    )

  @overload(str)
  def setAttributeCoordinateMode(self, a: str) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeCoordinateMode(const QString
    &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setAttributeCoordinateMode

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomGradient::setAttributeCoordinateMode(const QString &a)
    self.uglySide.call(
        'ritual_ZN11DomGradient26setAttributeCoordinateModeERK7QString', a,
    )

  @overload(QList[DomGradientStop])
  def setElementGradientStop(self, a: QList[DomGradientStop]) -> None:
    """
    Calls Qt's 'void DomGradient::setElementGradientStop(const
    QList<DomGradientStop *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#setElementGradientStop

    Parameters
    ----------

    a : QList[DomGradientStop]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomGradient::setElementGradientStop(const QList<DomGradientStop
    #      *> &a)
    self.uglySide.call(
        'ritual_ZN11DomGradient22setElementGradientStopERK5QListIP15DomGrad'
        'ientStopE',
        self._valueOf(a),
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
    Notes what was given, for Qt's 'DomGradient::DomGradient()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#DomGradient
    """
    #  DomGradient::DomGradient()
    self._noteCreation(DomGradient, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN11DomGradientC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomGradient::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomGradient::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN11DomGradient4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomGradient::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradient.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomGradient::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK11DomGradient5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeStartX(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeStartX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeStartX
    """
    #  void DomGradient::clearAttributeStartX()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeStartXEv')

  def clearAttributeStartY(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeStartY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeStartY
    """
    #  void DomGradient::clearAttributeStartY()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeStartYEv')

  def clearAttributeEndX(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeEndX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeEndX
    """
    #  void DomGradient::clearAttributeEndX()
    self.uglySide.call('ritual_ZN11DomGradient18clearAttributeEndXEv')

  def clearAttributeEndY(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeEndY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeEndY
    """
    #  void DomGradient::clearAttributeEndY()
    self.uglySide.call('ritual_ZN11DomGradient18clearAttributeEndYEv')

  def clearAttributeCentralX(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeCentralX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeCentralX
    """
    #  void DomGradient::clearAttributeCentralX()
    self.uglySide.call('ritual_ZN11DomGradient22clearAttributeCentralXEv')

  def clearAttributeCentralY(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeCentralY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeCentralY
    """
    #  void DomGradient::clearAttributeCentralY()
    self.uglySide.call('ritual_ZN11DomGradient22clearAttributeCentralYEv')

  def clearAttributeFocalX(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeFocalX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeFocalX
    """
    #  void DomGradient::clearAttributeFocalX()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeFocalXEv')

  def clearAttributeFocalY(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeFocalY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeFocalY
    """
    #  void DomGradient::clearAttributeFocalY()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeFocalYEv')

  def clearAttributeRadius(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeRadius
    """
    #  void DomGradient::clearAttributeRadius()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeRadiusEv')

  def clearAttributeAngle(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeAngle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeAngle
    """
    #  void DomGradient::clearAttributeAngle()
    self.uglySide.call('ritual_ZN11DomGradient19clearAttributeAngleEv')

  def clearAttributeType(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeType
    """
    #  void DomGradient::clearAttributeType()
    self.uglySide.call('ritual_ZN11DomGradient18clearAttributeTypeEv')

  def clearAttributeSpread(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeSpread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeSpread
    """
    #  void DomGradient::clearAttributeSpread()
    self.uglySide.call('ritual_ZN11DomGradient20clearAttributeSpreadEv')

  def clearAttributeCoordinateMode(self) -> None:
    """
    Calls Qt's 'void DomGradient::clearAttributeCoordinateMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradient.html#clearAttributeCoordinateMode
    """
    #  void DomGradient::clearAttributeCoordinateMode()
    self.uglySide.call(
        'ritual_ZN11DomGradient28clearAttributeCoordinateModeEv',
    )
