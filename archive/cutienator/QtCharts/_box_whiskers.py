"""
BoxWhiskers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/boxwhiskers_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means BoxWhiskers to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList
from ..QtWidgets import QGraphicsObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF, QSizeF
  from ..QtGui import QBrush, QPainter, QPen
  from ..QtWidgets import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from ..QtWidgets import QStyleOptionGraphicsItem, QWidget
  from . import AbstractDomain, BoxWhiskersData, QBoxSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  AbstractDomain = WAIT['AbstractDomain']
  BoxWhiskersData = WAIT['BoxWhiskersData']
  QBoxSet = WAIT['QBoxSet']
  QBrush = WAIT['QBrush']
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QPainter = WAIT['QPainter']
  QPen = WAIT['QPen']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BoxWhiskers(QGraphicsObject):
  """
  The cute side of Qt's BoxWhiskers: a plain Python object standing in front
  of one C++ BoxWhiskers.

  It is built on the cute 'QGraphicsObject', as Qt's BoxWhiskers is built on
  Qt's QGraphicsObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's BoxWhiskers that has a ritual and that Python can
  call so far, 22 names in all: 'metaObject', 'tr', 'setBrush', 'setPen',
  'setLayout', 'setBoxOutlined', 'setBoxWidth', 'mousePressEvent',
  'hoverEnterEvent', 'hoverLeaveEvent', 'mouseReleaseEvent',
  'mouseDoubleClickEvent', 'boundingRect', 'paint', 'updateGeometry',
  'sizeHint', 'setGeometry', 'clicked', 'hovered', 'pressed', 'released',
  'doubleClicked'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's BoxWhiskers that Python can read are attributes, 19 in
  all: 'm_boxSet', 'm_domain', 'm_boxPath', 'm_boundingRect', 'm_hovering',
  'm_validData', 'm_brush', 'm_pen', 'm_medianPen', 'm_outlinePen',
  'm_boxOutlined', 'm_boxWidth', 'm_data', 'm_domainSize', 'm_middleBox',
  'm_geometryMedian', 'm_geometryLeft', 'm_geometryRight', 'm_mousePressed';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *BoxWhiskers::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int BoxWhiskers::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'BoxWhiskers::~BoxWhiskers()': the destructor: Python never removes
    a C++ BoxWhiskers.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ BoxWhiskers is created at the first use, not by
    'BoxWhiskers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ BoxWhiskers.
  - Qt tells when it has removed the C++ BoxWhiskers. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString BoxWhiskers::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString BoxWhiskers::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN11BoxWhiskers2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BoxWhiskers'
  #  The signals Qt declares in BoxWhiskers, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'clicked', 'hovered', 'pressed', 'released', 'doubleClicked',
  )

  #  A C++ BoxWhiskers Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_BoxWhiskers'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BoxWhiskers, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_boxSet = Field()
  m_domain = Field()
  m_boxPath = Field()
  m_boundingRect = Field()
  m_hovering = Field()
  m_validData = Field()
  m_brush = Field()
  m_pen = Field()
  m_medianPen = Field()
  m_outlinePen = Field()
  m_boxOutlined = Field()
  m_boxWidth = Field()
  m_data = Field()
  m_domainSize = Field()
  m_middleBox = Field()
  m_geometryMedian = Field()
  m_geometryLeft = Field()
  m_geometryRight = Field()
  m_mousePressed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boxSet.GET
  def _getM_boxSet(self) -> Optional[QBoxSet]:
    """
    Reads Qt's data member 'QBoxSet * BoxWhiskers::m_boxSet'.
    """
    #  reads the data member QBoxSet * BoxWhiskers::m_boxSet
    address = self.uglySide.call('ritual_get_11BoxWhiskers8m_boxSet')
    from . import QBoxSet
    return QBoxSet._cuteAt(address)

  @m_domain.GET
  def _getM_domain(self) -> Optional[AbstractDomain]:
    """
    Reads Qt's data member 'AbstractDomain * BoxWhiskers::m_domain'.
    """
    #  reads the data member AbstractDomain * BoxWhiskers::m_domain
    address = self.uglySide.call('ritual_get_11BoxWhiskers8m_domain')
    from . import AbstractDomain
    return AbstractDomain._cuteAt(address)

  @m_boxPath.GET
  def _getM_boxPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath BoxWhiskers::m_boxPath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath BoxWhiskers::m_boxPath
    address = self.uglySide.call('ritual_get_11BoxWhiskers9m_boxPath')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_boundingRect.GET
  def _getM_boundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF BoxWhiskers::m_boundingRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF BoxWhiskers::m_boundingRect
    address = self.uglySide.call('ritual_get_11BoxWhiskers14m_boundingRect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_hovering.GET
  def _getM_hovering(self) -> bool:
    """
    Reads Qt's data member 'bool BoxWhiskers::m_hovering'.
    """
    #  reads the data member bool BoxWhiskers::m_hovering
    return self.uglySide.call('ritual_get_11BoxWhiskers10m_hovering')

  @m_validData.GET
  def _getM_validData(self) -> bool:
    """
    Reads Qt's data member 'bool BoxWhiskers::m_validData'.
    """
    #  reads the data member bool BoxWhiskers::m_validData
    return self.uglySide.call('ritual_get_11BoxWhiskers11m_validData')

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush BoxWhiskers::m_brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush BoxWhiskers::m_brush
    address = self.uglySide.call('ritual_get_11BoxWhiskers7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen BoxWhiskers::m_pen' in place: what it gives
    stands for the member itself, and a change made through it changes this
    BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QPen BoxWhiskers::m_pen
    address = self.uglySide.call('ritual_get_11BoxWhiskers5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_medianPen.GET
  def _getM_medianPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen BoxWhiskers::m_medianPen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QPen BoxWhiskers::m_medianPen
    address = self.uglySide.call('ritual_get_11BoxWhiskers11m_medianPen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_outlinePen.GET
  def _getM_outlinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen BoxWhiskers::m_outlinePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QPen BoxWhiskers::m_outlinePen
    address = self.uglySide.call('ritual_get_11BoxWhiskers12m_outlinePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_boxOutlined.GET
  def _getM_boxOutlined(self) -> bool:
    """
    Reads Qt's data member 'bool BoxWhiskers::m_boxOutlined'.
    """
    #  reads the data member bool BoxWhiskers::m_boxOutlined
    return self.uglySide.call('ritual_get_11BoxWhiskers13m_boxOutlined')

  @m_boxWidth.GET
  def _getM_boxWidth(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskers::m_boxWidth'.
    """
    #  reads the data member qreal BoxWhiskers::m_boxWidth
    return self.uglySide.call('ritual_get_11BoxWhiskers10m_boxWidth')

  @m_data.GET
  def _getM_data(self) -> BoxWhiskersData:
    """
    Reads Qt's data member 'BoxWhiskersData BoxWhiskers::m_data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member BoxWhiskersData BoxWhiskers::m_data
    address = self.uglySide.call('ritual_get_11BoxWhiskers6m_data')
    from . import BoxWhiskersData
    return BoxWhiskersData._cuteInside(address, self)

  @m_domainSize.GET
  def _getM_domainSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF BoxWhiskers::m_domainSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF BoxWhiskers::m_domainSize
    address = self.uglySide.call('ritual_get_11BoxWhiskers12m_domainSize')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_middleBox.GET
  def _getM_middleBox(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF BoxWhiskers::m_middleBox' in place: what
    it gives stands for the member itself, and a change made through it
    changes this BoxWhiskers. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF BoxWhiskers::m_middleBox
    address = self.uglySide.call('ritual_get_11BoxWhiskers11m_middleBox')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_geometryMedian.GET
  def _getM_geometryMedian(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskers::m_geometryMedian'.
    """
    #  reads the data member qreal BoxWhiskers::m_geometryMedian
    return self.uglySide.call('ritual_get_11BoxWhiskers16m_geometryMedian')

  @m_geometryLeft.GET
  def _getM_geometryLeft(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskers::m_geometryLeft'.
    """
    #  reads the data member qreal BoxWhiskers::m_geometryLeft
    return self.uglySide.call('ritual_get_11BoxWhiskers14m_geometryLeft')

  @m_geometryRight.GET
  def _getM_geometryRight(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskers::m_geometryRight'.
    """
    #  reads the data member qreal BoxWhiskers::m_geometryRight
    return self.uglySide.call('ritual_get_11BoxWhiskers15m_geometryRight')

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool BoxWhiskers::m_mousePressed'.
    """
    #  reads the data member bool BoxWhiskers::m_mousePressed
    return self.uglySide.call('ritual_get_11BoxWhiskers14m_mousePressed')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *BoxWhiskers::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *BoxWhiskers::metaObject() const
    address = self.uglySide.call('ritual_ZNK11BoxWhiskers10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF BoxWhiskers::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF BoxWhiskers::boundingRect() const
    ritual = 'ritual_ZNK11BoxWhiskers12boundingRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11BoxWhiskers12boundingRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(Qt.SizeHint, QSizeF)
  def sizeHint(self, which: Qt.SizeHint, constraint: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF BoxWhiskers::sizeHint(Qt::SizeHint which, const QSizeF
    &constraint) const'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF BoxWhiskers::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    address = self.uglySide.call(
        'ritual_ZNK11BoxWhiskers8sizeHintEN2Qt8SizeHintERK6QSizeF',
        which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boxSet.SET
  def _setM_boxSet(self, value: QBoxSet) -> None:
    """
    Writes Qt's data member 'QBoxSet * BoxWhiskers::m_boxSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBoxSet
    if not isinstance(value, (QBoxSet, NoneType)):
      raise TypeException('m_boxSet', value, QBoxSet, NoneType)
    #  writes the data member QBoxSet * BoxWhiskers::m_boxSet
    self.uglySide.call(
        'ritual_set_11BoxWhiskers8m_boxSet', self._addressOf(value),
    )

  @m_domain.SET
  def _setM_domain(self, value: AbstractDomain) -> None:
    """
    Writes Qt's data member 'AbstractDomain * BoxWhiskers::m_domain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import AbstractDomain
    if not isinstance(value, (AbstractDomain, NoneType)):
      raise TypeException('m_domain', value, AbstractDomain, NoneType)
    #  writes the data member AbstractDomain * BoxWhiskers::m_domain
    self.uglySide.call(
        'ritual_set_11BoxWhiskers8m_domain', self._addressOf(value),
    )

  @m_boxPath.SET
  def _setM_boxPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath BoxWhiskers::m_boxPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_boxPath', value, QPainterPath)
    #  writes the data member QPainterPath BoxWhiskers::m_boxPath
    self.uglySide.call(
        'ritual_set_11BoxWhiskers9m_boxPath', self._valueOf(value),
    )

  @m_boundingRect.SET
  def _setM_boundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF BoxWhiskers::m_boundingRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_boundingRect', value, QRectF)
    #  writes the data member QRectF BoxWhiskers::m_boundingRect
    self.uglySide.call(
        'ritual_set_11BoxWhiskers14m_boundingRect', self._valueOf(value),
    )

  @m_hovering.SET
  def _setM_hovering(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BoxWhiskers::m_hovering'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hovering', value, bool)
    #  writes the data member bool BoxWhiskers::m_hovering
    self.uglySide.call('ritual_set_11BoxWhiskers10m_hovering', value)

  @m_validData.SET
  def _setM_validData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BoxWhiskers::m_validData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_validData', value, bool)
    #  writes the data member bool BoxWhiskers::m_validData
    self.uglySide.call('ritual_set_11BoxWhiskers11m_validData', value)

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush BoxWhiskers::m_brush'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush BoxWhiskers::m_brush
    self.uglySide.call(
        'ritual_set_11BoxWhiskers7m_brush', self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen BoxWhiskers::m_pen'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen BoxWhiskers::m_pen
    self.uglySide.call(
        'ritual_set_11BoxWhiskers5m_pen', self._valueOf(value),
    )

  @m_medianPen.SET
  def _setM_medianPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen BoxWhiskers::m_medianPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_medianPen', value, QPen)
    #  writes the data member QPen BoxWhiskers::m_medianPen
    self.uglySide.call(
        'ritual_set_11BoxWhiskers11m_medianPen', self._valueOf(value),
    )

  @m_outlinePen.SET
  def _setM_outlinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen BoxWhiskers::m_outlinePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_outlinePen', value, QPen)
    #  writes the data member QPen BoxWhiskers::m_outlinePen
    self.uglySide.call(
        'ritual_set_11BoxWhiskers12m_outlinePen', self._valueOf(value),
    )

  @m_boxOutlined.SET
  def _setM_boxOutlined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BoxWhiskers::m_boxOutlined'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_boxOutlined', value, bool)
    #  writes the data member bool BoxWhiskers::m_boxOutlined
    self.uglySide.call('ritual_set_11BoxWhiskers13m_boxOutlined', value)

  @m_boxWidth.SET
  def _setM_boxWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskers::m_boxWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_boxWidth', value, int, float)
    #  writes the data member qreal BoxWhiskers::m_boxWidth
    self.uglySide.call('ritual_set_11BoxWhiskers10m_boxWidth', value)

  @m_data.SET
  def _setM_data(self, value: BoxWhiskersData) -> None:
    """
    Writes Qt's data member 'BoxWhiskersData BoxWhiskers::m_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import BoxWhiskersData
    if not isinstance(value, BoxWhiskersData):
      raise TypeException('m_data', value, BoxWhiskersData)
    #  writes the data member BoxWhiskersData BoxWhiskers::m_data
    self.uglySide.call(
        'ritual_set_11BoxWhiskers6m_data', self._valueOf(value),
    )

  @m_domainSize.SET
  def _setM_domainSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF BoxWhiskers::m_domainSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_domainSize', value, QSizeF)
    #  writes the data member QSizeF BoxWhiskers::m_domainSize
    self.uglySide.call(
        'ritual_set_11BoxWhiskers12m_domainSize', self._valueOf(value),
    )

  @m_middleBox.SET
  def _setM_middleBox(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF BoxWhiskers::m_middleBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_middleBox', value, QRectF)
    #  writes the data member QRectF BoxWhiskers::m_middleBox
    self.uglySide.call(
        'ritual_set_11BoxWhiskers11m_middleBox', self._valueOf(value),
    )

  @m_geometryMedian.SET
  def _setM_geometryMedian(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskers::m_geometryMedian'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_geometryMedian', value, int, float)
    #  writes the data member qreal BoxWhiskers::m_geometryMedian
    self.uglySide.call('ritual_set_11BoxWhiskers16m_geometryMedian', value)

  @m_geometryLeft.SET
  def _setM_geometryLeft(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskers::m_geometryLeft'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_geometryLeft', value, int, float)
    #  writes the data member qreal BoxWhiskers::m_geometryLeft
    self.uglySide.call('ritual_set_11BoxWhiskers14m_geometryLeft', value)

  @m_geometryRight.SET
  def _setM_geometryRight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskers::m_geometryRight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_geometryRight', value, int, float)
    #  writes the data member qreal BoxWhiskers::m_geometryRight
    self.uglySide.call('ritual_set_11BoxWhiskers15m_geometryRight', value)

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BoxWhiskers::m_mousePressed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool BoxWhiskers::m_mousePressed
    self.uglySide.call('ritual_set_11BoxWhiskers14m_mousePressed', value)

  @overload(QBrush)
  def setBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setBrush(const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void BoxWhiskers::setBrush(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers8setBrushERK6QBrush', self._valueOf(brush),
    )

  @overload(QPen)
  def setPen(self, pen: QPen) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setPen(const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setPen

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void BoxWhiskers::setPen(const QPen &pen)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers6setPenERK4QPen', self._valueOf(pen),
    )

  @overload(BoxWhiskersData)
  def setLayout(self, data: BoxWhiskersData) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setLayout(const BoxWhiskersData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setLayout

    Parameters
    ----------

    data : BoxWhiskersData
      Passed on as a value: Qt reads the C++ BoxWhiskersData, which stays
      Python's own.
    """
    #  void BoxWhiskers::setLayout(const BoxWhiskersData &data)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers9setLayoutERK15BoxWhiskersData',
        self._valueOf(data),
    )

  @overload(bool)
  def setBoxOutlined(self, outlined: bool) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setBoxOutlined(const bool outlined)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setBoxOutlined

    Parameters
    ----------

    outlined : bool
      Passed on as it is.
    """
    #  void BoxWhiskers::setBoxOutlined(const bool outlined)
    self.uglySide.call('ritual_ZN11BoxWhiskers14setBoxOutlinedEb', outlined)

  @overload(float)
  def setBoxWidth(self, width: float) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setBoxWidth(const qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setBoxWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void BoxWhiskers::setBoxWidth(const qreal width)
    self.uglySide.call('ritual_ZN11BoxWhiskers11setBoxWidthEd', width)

  @overload(QRectF)
  def setGeometry(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void BoxWhiskers::setGeometry(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#setGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void BoxWhiskers::setGeometry(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers11setGeometryERK6QRectF', self._valueOf(rect),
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

  @overload(QBoxSet, AbstractDomain, QGraphicsObject)
  @overload(QBoxSet, AbstractDomain, NoneType)
  @overload(QBoxSet, NoneType, QGraphicsObject)
  @overload(QBoxSet, NoneType, NoneType)
  @overload(NoneType, AbstractDomain, QGraphicsObject)
  @overload(NoneType, AbstractDomain, NoneType)
  @overload(NoneType, NoneType, QGraphicsObject)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      set: Optional[QBoxSet],
      domain: Optional[AbstractDomain],
      parent: Optional[QGraphicsObject],
  ) -> None:
    """
    Notes what was given, for Qt's 'BoxWhiskers::BoxWhiskers(QBoxSet *set,
    AbstractDomain *domain, QGraphicsObject *parent)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#BoxWhiskers

    Parameters
    ----------

    set : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    domain : Optional[AbstractDomain]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QGraphicsObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  BoxWhiskers::BoxWhiskers(QBoxSet *set, AbstractDomain *domain,
    #      QGraphicsObject *parent)
    self._noteCreation(BoxWhiskers, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN11BoxWhiskersC1EP7QBoxSetP14AbstractDomainP15QGraphicsObj'
        'ect',
        self._addressOf(set), self._addressOf(domain),
        self._addressOf(parent),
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

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void BoxWhiskers::mousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::mousePressEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN11BoxWhiskers15mousePressEventEP24QGraphicsSceneMouseEven'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers15mousePressEventEP24QGraphicsSceneMou'
          'seEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverEnterEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void BoxWhiskers::hoverEnterEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#hoverEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN11BoxWhiskers15hoverEnterEventEP24QGraphicsSceneHoverEven'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers15hoverEnterEventEP24QGraphicsSceneHov'
          'erEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void BoxWhiskers::hoverLeaveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#hoverLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN11BoxWhiskers15hoverLeaveEventEP24QGraphicsSceneHoverEven'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers15hoverLeaveEventEP24QGraphicsSceneHov'
          'erEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void BoxWhiskers::mouseReleaseEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN11BoxWhiskers17mouseReleaseEventEP24QGraphicsSceneMouseEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers17mouseReleaseEventEP24QGraphicsSceneM'
          'ouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    BoxWhiskers::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/boxwhiskers.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN11BoxWhiskers21mouseDoubleClickEventEP24QGraphicsSceneMou'
        'seEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers21mouseDoubleClickEventEP24QGraphicsSc'
          'eneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPainter, QStyleOptionGraphicsItem)
  @overload(QPainter, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem)
  @overload(NoneType, NoneType)
  @overload(QPainter, QStyleOptionGraphicsItem, QWidget)
  @overload(QPainter, QStyleOptionGraphicsItem, NoneType)
  @overload(QPainter, NoneType, QWidget)
  @overload(QPainter, NoneType, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem, QWidget)
  @overload(NoneType, QStyleOptionGraphicsItem, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def paint(
      self,
      painter: Optional[QPainter],
      option: Optional[QStyleOptionGraphicsItem],
      widget: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'void BoxWhiskers::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void BoxWhiskers::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN11BoxWhiskers5paintEP8QPainterPK24QStyleOptionGraphicsIte'
        'mP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11BoxWhiskers5paintEP8QPainterPK24QStyleOptionGraph'
          'icsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )

  @overload(AbstractDomain)
  @overload(NoneType)
  def updateGeometry(self, domain: Optional[AbstractDomain]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::updateGeometry(AbstractDomain *domain)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#updateGeometry

    Parameters
    ----------

    domain : Optional[AbstractDomain]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::updateGeometry(AbstractDomain *domain)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers14updateGeometryEP14AbstractDomain',
        self._addressOf(domain),
    )

  @overload(QBoxSet)
  @overload(NoneType)
  def clicked(self, boxset: Optional[QBoxSet]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::clicked(QBoxSet *boxset)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#clicked

    Parameters
    ----------

    boxset : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::clicked(QBoxSet *boxset)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers7clickedEP7QBoxSet', self._addressOf(boxset),
    )

  @overload(bool, QBoxSet)
  @overload(bool, NoneType)
  def hovered(self, status: bool, boxset: Optional[QBoxSet]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::hovered(bool status, QBoxSet *boxset)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#hovered

    Parameters
    ----------

    status : bool
      Passed on as it is.

    boxset : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::hovered(bool status, QBoxSet *boxset)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers7hoveredEbP7QBoxSet',
        status, self._addressOf(boxset),
    )

  @overload(QBoxSet)
  @overload(NoneType)
  def pressed(self, boxset: Optional[QBoxSet]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::pressed(QBoxSet *boxset)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#pressed

    Parameters
    ----------

    boxset : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::pressed(QBoxSet *boxset)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers7pressedEP7QBoxSet', self._addressOf(boxset),
    )

  @overload(QBoxSet)
  @overload(NoneType)
  def released(self, boxset: Optional[QBoxSet]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::released(QBoxSet *boxset)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#released

    Parameters
    ----------

    boxset : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::released(QBoxSet *boxset)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers8releasedEP7QBoxSet', self._addressOf(boxset),
    )

  @overload(QBoxSet)
  @overload(NoneType)
  def doubleClicked(self, boxset: Optional[QBoxSet]) -> None:
    """
    Calls Qt's 'void BoxWhiskers::doubleClicked(QBoxSet *boxset)'.

    Qt's own words: https://doc.qt.io/qt-6/boxwhiskers.html#doubleClicked

    Parameters
    ----------

    boxset : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BoxWhiskers::doubleClicked(QBoxSet *boxset)
    self.uglySide.call(
        'ritual_ZN11BoxWhiskers13doubleClickedEP7QBoxSet',
        self._addressOf(boxset),
    )


#  Qt's 'QList<BoxWhiskers *>': the list of BoxWhiskers, which
#  'QList[BoxWhiskers]' gives. It is made here, so that there is one as soon
#  as there can be a BoxWhiskers.
QList.createSpecialization(
    BoxWhiskers, 'address',
    make='ritual_list_make_BoxWhiskers_ptr',
    add='ritual_list_add_BoxWhiskers_ptr',
    size='ritual_list_size_BoxWhiskers_ptr',
    at='ritual_list_at_BoxWhiskers_ptr',
    drop='ritual_list_drop_BoxWhiskers_ptr',
)


#  Qt's 'QHash<QBoxSet *, BoxWhiskers *>', which 'QHash[QBoxSet,
#  BoxWhiskers]' gives. It is completed here, in the file of the class whose
#  rituals it has.
from . import QBoxSet
QHash.createSpecialization(
    QBoxSet, BoxWhiskers, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    put='ritual_map_put_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    size='ritual_map_size_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    key='ritual_map_key_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    value='ritual_map_value_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    has='ritual_map_has_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    get='ritual_map_get_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
    drop='ritual_map_drop_QHash_QBoxSet_ptr_BoxWhiskers_ptr',
)
