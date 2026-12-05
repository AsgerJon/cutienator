"""
QCanvasBoxShadowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasboxshadow_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasBoxShadowPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QCanvasBrushPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QColor, QVector4D
  from . import QCPaint, QCanvasBoxShadow, QCanvasBrush, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasBoxShadow = WAIT['QCanvasBoxShadow']
  QCanvasBrush = WAIT['QCanvasBrush']
  QCanvasPainter = WAIT['QCanvasPainter']
  QColor = WAIT['QColor']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasBoxShadowPrivate(QCanvasBrushPrivate):
  """
  The cute side of Qt's QCanvasBoxShadowPrivate: a plain Python object
  standing in front of one C++ QCanvasBoxShadowPrivate.

  It is built on the cute 'QCanvasBrushPrivate', as Qt's
  QCanvasBoxShadowPrivate is built on Qt's QCanvasBrushPrivate, and has
  everything that class has.

  C++ hands a QCanvasBoxShadowPrivate around as a copy, so every C++
  QCanvasBoxShadowPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasBoxShadowPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'clone', 'equals', 'get', 'create',
  'getFromCanvasBrush', 'createPaint', 'createBoxShadow', 'clampedRadius',
  'clampedColor'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QCanvasBoxShadowPrivate that Python can read are
  attributes, 14 in all: 'paint', 'x', 'y', 'width', 'height', 'radius',
  'spread', 'topLeftRadius', 'topRightRadius', 'bottomLeftRadius',
  'bottomRightRadius', 'blur', 'color', 'changed'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasBoxShadowPrivate *QCanvasBoxShadowPrivate::get(const
    QCanvasBoxShadow *brush)': takes in Python what 'QCanvasBoxShadowPrivate
    *QCanvasBoxShadowPrivate::get(QCanvasBoxShadow *brush)' takes.
  - Qt's 'QCanvasBoxShadowPrivate::~QCanvasBoxShadowPrivate()': the
    destructor: Python removes its C++ QCanvasBoxShadowPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QCanvasBoxShadowPrivate is created at the first use, not by
    'QCanvasBoxShadowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasBoxShadowPrivate back gives a copy the ritual
    made for Python, in a new cute QCanvasBoxShadowPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanvasBoxShadow)
  @overload(NoneType)
  def get(
      brush: Optional[QCanvasBoxShadow],
  ) -> Optional[QCanvasBoxShadowPrivate]:
    """
    Calls Qt's 'QCanvasBoxShadowPrivate
    *QCanvasBoxShadowPrivate::get(QCanvasBoxShadow *brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#get

    Parameters
    ----------

    brush : Optional[QCanvasBoxShadow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasBoxShadowPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBoxShadowPrivate *QCanvasBoxShadowPrivate::get(QCanvasBoxShadow
    #      *brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN23QCanvasBoxShadowPrivate3getEP16QCanvasBoxShadow',
        CuteMixin._addressOf(brush),
    )
    return QCanvasBoxShadowPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def create(p: Optional[QCanvasBoxShadowPrivate]) -> QCanvasBoxShadow:
    """
    Calls Qt's 'QCanvasBoxShadow
    QCanvasBoxShadowPrivate::create(QCanvasBoxShadowPrivate *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#create

    Parameters
    ----------

    p : Optional[QCanvasBoxShadowPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCanvasBoxShadow
      A new cute QCanvasBoxShadow around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasBoxShadow
    #      QCanvasBoxShadowPrivate::create(QCanvasBoxShadowPrivate *p)
    address = Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN23QCanvasBoxShadowPrivate6createEPS_',
        CuteMixin._addressOf(p),
    )
    from . import QCanvasBoxShadow
    return QCanvasBoxShadow._cuteOwning(address)

  @staticmethod
  @overload(QCanvasBrush)
  def getFromCanvasBrush(brush: QCanvasBrush) -> QCanvasBoxShadow:
    """
    Calls Qt's 'QCanvasBoxShadow
    QCanvasBoxShadowPrivate::getFromCanvasBrush(const QCanvasBrush &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#getFromCanvasBrush

    Parameters
    ----------

    brush : QCanvasBrush
      Passed on as a value: Qt reads the C++ QCanvasBrush, which stays
      Python's own.

    Returns
    -------

    QCanvasBoxShadow
      A new cute QCanvasBoxShadow around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasBoxShadow QCanvasBoxShadowPrivate::getFromCanvasBrush(const
    #      QCanvasBrush &brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN23QCanvasBoxShadowPrivate18getFromCanvasBrushERK12QCanvas'
        'Brush',
        CuteMixin._valueOf(brush),
    )
    from . import QCanvasBoxShadow
    return QCanvasBoxShadow._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasBoxShadowPrivate'

  #  A C++ QCanvasBoxShadowPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasBoxShadowPrivate'

  #  Qt's '~QCanvasBoxShadowPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasBoxShadowPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QCanvasBoxShadowPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasBoxShadowPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  paint = Field()
  x = Field()
  y = Field()
  width = Field()
  height = Field()
  radius = Field()
  spread = Field()
  topLeftRadius = Field()
  topRightRadius = Field()
  bottomLeftRadius = Field()
  bottomRightRadius = Field()
  blur = Field()
  color = Field()
  changed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @paint.GET
  def _getPaint(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCanvasBoxShadowPrivate::paint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCanvasBoxShadowPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QCPaint QCanvasBoxShadowPrivate::paint
    address = self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate5paint',
    )
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::x'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::x
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::y'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::y
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate1y')

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::width'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::width
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate5width')

  @height.GET
  def _getHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::height'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::height
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate6height')

  @radius.GET
  def _getRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::radius'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::radius
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate6radius')

  @spread.GET
  def _getSpread(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::spread'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::spread
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate6spread')

  @topLeftRadius.GET
  def _getTopLeftRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::topLeftRadius'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::topLeftRadius
    return self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate13topLeftRadius',
    )

  @topRightRadius.GET
  def _getTopRightRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::topRightRadius'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::topRightRadius
    return self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate14topRightRadius',
    )

  @bottomLeftRadius.GET
  def _getBottomLeftRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::bottomLeftRadius'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::bottomLeftRadius
    return self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate16bottomLeftRadius',
    )

  @bottomRightRadius.GET
  def _getBottomRightRadius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QCanvasBoxShadowPrivate::bottomRightRadius'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::bottomRightRadius
    return self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate17bottomRightRadius',
    )

  @blur.GET
  def _getBlur(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasBoxShadowPrivate::blur'.
    """
    #  reads the data member qreal QCanvasBoxShadowPrivate::blur
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate4blur')

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasBoxShadowPrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCanvasBoxShadowPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QCanvasBoxShadowPrivate::color
    address = self.uglySide.call(
        'ritual_get_23QCanvasBoxShadowPrivate5color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @changed.GET
  def _getChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QCanvasBoxShadowPrivate::changed'.
    """
    #  reads the data member bool QCanvasBoxShadowPrivate::changed
    return self.uglySide.call('ritual_get_23QCanvasBoxShadowPrivate7changed')

  @overload(QCanvasBrushPrivate)
  def equals(self, other: QCanvasBrushPrivate) -> bool:
    """
    Calls Qt's 'bool QCanvasBoxShadowPrivate::equals(const
    QCanvasBrushPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#equals

    Parameters
    ----------

    other : QCanvasBrushPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCanvasBoxShadowPrivate::equals(const QCanvasBrushPrivate &other)
    #      const
    ritual = (
        'ritual_ZNK23QCanvasBoxShadowPrivate6equalsERK19QCanvasBrushPrivate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QCanvasBoxShadowPrivate6equalsERK19QCanvasBrushP'
          'rivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def createPaint(self, painter: Optional[QCanvasPainter]) -> QCPaint:
    """
    Calls Qt's 'QCPaint QCanvasBoxShadowPrivate::createPaint(QCanvasPainter
    *painter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#createPaint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCPaint
      A new cute QCPaint around the copy Qt gave back. Python owns it.
    """
    #  QCPaint QCanvasBoxShadowPrivate::createPaint(QCanvasPainter *painter)
    #      const
    ritual = (
        'ritual_ZNK23QCanvasBoxShadowPrivate11createPaintEP14QCanvasPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QCanvasBoxShadowPrivate11createPaintEP14QCanvasP'
          'ainter')
    address = self.uglySide.call(ritual, self._addressOf(painter))
    from . import QCPaint
    return QCPaint._cuteOwning(address)

  @overload(float, float, float)
  def clampedRadius(
      self,
      radius: float,
      width: float,
      height: float,
  ) -> float:
    """
    Calls Qt's 'qreal QCanvasBoxShadowPrivate::clampedRadius(qreal radius,
    qreal width, qreal height) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#clampedRadius

    Parameters
    ----------

    radius : float
      Passed on as it is.

    width : float
      Passed on as it is.

    height : float
      Passed on as it is.
    """
    #  qreal QCanvasBoxShadowPrivate::clampedRadius(qreal radius, qreal
    #      width, qreal height) const
    return self.uglySide.call(
        'ritual_ZNK23QCanvasBoxShadowPrivate13clampedRadiusEddd',
        radius, width, height,
    )

  def clampedColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCanvasBoxShadowPrivate::clampedColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#clampedColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCanvasBoxShadowPrivate::clampedColor() const
    address = self.uglySide.call(
        'ritual_ZNK23QCanvasBoxShadowPrivate12clampedColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @paint.SET
  def _setPaint(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCanvasBoxShadowPrivate::paint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('paint', value, QCPaint)
    #  writes the data member QCPaint QCanvasBoxShadowPrivate::paint
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate5paint', self._valueOf(value),
    )

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::x
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::y'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::y
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate1y', value)

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::width'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::width
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate5width', value)

  @height.SET
  def _setHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::height'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('height', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::height
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate6height', value)

  @radius.SET
  def _setRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::radius'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('radius', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::radius
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate6radius', value)

  @spread.SET
  def _setSpread(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::spread'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('spread', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::spread
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate6spread', value)

  @topLeftRadius.SET
  def _setTopLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::topLeftRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topLeftRadius', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::topLeftRadius
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate13topLeftRadius', value,
    )

  @topRightRadius.SET
  def _setTopRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::topRightRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topRightRadius', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::topRightRadius
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate14topRightRadius', value,
    )

  @bottomLeftRadius.SET
  def _setBottomLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QCanvasBoxShadowPrivate::bottomLeftRadius'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottomLeftRadius', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::bottomLeftRadius
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate16bottomLeftRadius', value,
    )

  @bottomRightRadius.SET
  def _setBottomRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QCanvasBoxShadowPrivate::bottomRightRadius'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottomRightRadius', value, int, float)
    #  writes the data member qreal
    #      QCanvasBoxShadowPrivate::bottomRightRadius
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate17bottomRightRadius', value,
    )

  @blur.SET
  def _setBlur(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasBoxShadowPrivate::blur'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('blur', value, int, float)
    #  writes the data member qreal QCanvasBoxShadowPrivate::blur
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate4blur', value)

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasBoxShadowPrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QCanvasBoxShadowPrivate::color
    self.uglySide.call(
        'ritual_set_23QCanvasBoxShadowPrivate5color', self._valueOf(value),
    )

  @changed.SET
  def _setChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanvasBoxShadowPrivate::changed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('changed', value, bool)
    #  writes the data member bool QCanvasBoxShadowPrivate::changed
    self.uglySide.call('ritual_set_23QCanvasBoxShadowPrivate7changed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasBoxShadowPrivate:
    """
    Gives a new QCanvasBoxShadowPrivate made by Qt's copy constructor: a C++
    QCanvasBoxShadowPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QCanvasBoxShadowPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasBoxShadowPrivate:
    """As '__copy__': C++ copies a QCanvasBoxShadowPrivate whole."""
    return QCanvasBoxShadowPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasBoxShadowPrivate::QCanvasBoxShadowPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html
    """
    #  QCanvasBoxShadowPrivate::QCanvasBoxShadowPrivate()
    self._noteCreation(QCanvasBoxShadowPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN23QCanvasBoxShadowPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QCanvasBoxShadowPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasBoxShadowPrivate::QCanvasBoxShadowPrivate(const
    QCanvasBoxShadowPrivate &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html

    Parameters
    ----------

    a0 : QCanvasBoxShadowPrivate
      Passed on as a value: Qt reads the C++ QCanvasBoxShadowPrivate, which
      stays Python's own.
    """
    #  QCanvasBoxShadowPrivate::QCanvasBoxShadowPrivate(const
    #      QCanvasBoxShadowPrivate &a0)
    self._noteCreation(QCanvasBoxShadowPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN23QCanvasBoxShadowPrivateC1ERKS_',
        self._valueOf(a0),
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

  def clone(self) -> Optional[QCanvasBrushPrivate]:
    """
    Calls Qt's 'QCanvasBrushPrivate *QCanvasBoxShadowPrivate::clone()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#clone

    Returns
    -------

    Optional[QCanvasBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBrushPrivate *QCanvasBoxShadowPrivate::clone()
    ritual = 'ritual_ZN23QCanvasBoxShadowPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QCanvasBoxShadowPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCanvasBrushPrivate._cuteAt(address)

  @overload(float, float, float, float, QVector4D, float, QColor)
  def createBoxShadow(
      self,
      x: float,
      y: float,
      width: float,
      height: float,
      radius: QVector4D,
      blur: float,
      color: QColor,
  ) -> None:
    """
    Calls Qt's 'void QCanvasBoxShadowPrivate::createBoxShadow(qreal x, qreal
    y, qreal width, qreal height, const QVector4D &radius, qreal blur, QColor
    color) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasboxshadowprivate.html#createBoxShadow

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    width : float
      Passed on as it is.

    height : float
      Passed on as it is.

    radius : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    blur : float
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCanvasBoxShadowPrivate::createBoxShadow(qreal x, qreal y, qreal
    #      width, qreal height, const QVector4D &radius, qreal blur, QColor
    #      color) const
    self.uglySide.call(
        'ritual_ZNK23QCanvasBoxShadowPrivate15createBoxShadowEddddRK9QVecto'
        'r4Dd6QColor',
        x, y, width, height, self._valueOf(radius), blur,
        self._valueOf(color),
    )
