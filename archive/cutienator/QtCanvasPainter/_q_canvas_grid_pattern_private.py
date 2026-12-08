"""
QCanvasGridPatternPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgridpattern_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasGridPatternPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

  from . import QCPaint, QCanvasBrush, QCanvasGridPattern, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasBrush = WAIT['QCanvasBrush']
  QCanvasGridPattern = WAIT['QCanvasGridPattern']
  QCanvasPainter = WAIT['QCanvasPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasGridPatternPrivate(QCanvasBrushPrivate):
  """
  The cute side of Qt's QCanvasGridPatternPrivate: a plain Python object
  standing in front of one C++ QCanvasGridPatternPrivate.

  It is built on the cute 'QCanvasBrushPrivate', as Qt's
  QCanvasGridPatternPrivate is built on Qt's QCanvasBrushPrivate, and has
  everything that class has.

  C++ hands a QCanvasGridPatternPrivate around as a copy, so every C++
  QCanvasGridPatternPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasGridPatternPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'clone', 'equals', 'createPaint',
  'get', 'create', 'getFromCanvasBrush', 'createGridPattern'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanvasGridPatternPrivate that Python can read are attributes, 11 in all:
  'paint', 'lineColor', 'backgroundColor', 'x', 'y', 'width', 'height',
  'feather', 'angle', 'lineWidth', 'changed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasGridPatternPrivate
    *QCanvasGridPatternPrivate::get(const QCanvasGridPattern *brush)': takes
    in Python what 'QCanvasGridPatternPrivate
    *QCanvasGridPatternPrivate::get(QCanvasGridPattern *brush)' takes.
  - Qt's 'QCanvasGridPatternPrivate::~QCanvasGridPatternPrivate()': the
    destructor: Python removes its C++ QCanvasGridPatternPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCanvasGridPatternPrivate is created at the first use, not by
    'QCanvasGridPatternPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasGridPatternPrivate back gives a copy the
    ritual made for Python, in a new cute QCanvasGridPatternPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanvasGridPattern)
  @overload(NoneType)
  def get(
      brush: Optional[QCanvasGridPattern],
  ) -> Optional[QCanvasGridPatternPrivate]:
    """
    Calls Qt's 'QCanvasGridPatternPrivate
    *QCanvasGridPatternPrivate::get(QCanvasGridPattern *brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#get

    Parameters
    ----------

    brush : Optional[QCanvasGridPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasGridPatternPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasGridPatternPrivate
    #      *QCanvasGridPatternPrivate::get(QCanvasGridPattern *brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN25QCanvasGridPatternPrivate3getEP18QCanvasGridPattern',
        CuteMixin._addressOf(brush),
    )
    return QCanvasGridPatternPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def create(p: Optional[QCanvasGridPatternPrivate]) -> QCanvasGridPattern:
    """
    Calls Qt's 'QCanvasGridPattern
    QCanvasGridPatternPrivate::create(QCanvasGridPatternPrivate *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#create

    Parameters
    ----------

    p : Optional[QCanvasGridPatternPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCanvasGridPattern
      A new cute QCanvasGridPattern around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasGridPattern
    #      QCanvasGridPatternPrivate::create(QCanvasGridPatternPrivate *p)
    address = Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasGridPatternPrivate6createEPS_',
        CuteMixin._addressOf(p),
    )
    from . import QCanvasGridPattern
    return QCanvasGridPattern._cuteOwning(address)

  @staticmethod
  @overload(QCanvasBrush)
  def getFromCanvasBrush(brush: QCanvasBrush) -> QCanvasGridPattern:
    """
    Calls Qt's 'QCanvasGridPattern
    QCanvasGridPatternPrivate::getFromCanvasBrush(const QCanvasBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#getFromCanvasBrush

    Parameters
    ----------

    brush : QCanvasBrush
      Passed on as a value: Qt reads the C++ QCanvasBrush, which stays
      Python's own.

    Returns
    -------

    QCanvasGridPattern
      A new cute QCanvasGridPattern around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasGridPattern QCanvasGridPatternPrivate::getFromCanvasBrush(const
    #      QCanvasBrush &brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN25QCanvasGridPatternPrivate18getFromCanvasBrushERK12QCanv'
        'asBrush',
        CuteMixin._valueOf(brush),
    )
    from . import QCanvasGridPattern
    return QCanvasGridPattern._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasGridPatternPrivate'

  #  A C++ QCanvasGridPatternPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasGridPatternPrivate'

  #  Qt's '~QCanvasGridPatternPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasGridPatternPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QCanvasGridPatternPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasGridPatternPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  paint = Field()
  lineColor = Field()
  backgroundColor = Field()
  x = Field()
  y = Field()
  width = Field()
  height = Field()
  feather = Field()
  angle = Field()
  lineWidth = Field()
  changed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @paint.GET
  def _getPaint(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCanvasGridPatternPrivate::paint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasGridPatternPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCPaint QCanvasGridPatternPrivate::paint
    address = self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate5paint',
    )
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @lineColor.GET
  def _getLineColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasGridPatternPrivate::lineColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasGridPatternPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QCanvasGridPatternPrivate::lineColor
    address = self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate9lineColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @backgroundColor.GET
  def _getBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QCanvasGridPatternPrivate::backgroundColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCanvasGridPatternPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QCanvasGridPatternPrivate::backgroundColor
    address = self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate15backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::x'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::x
    return self.uglySide.call('ritual_get_25QCanvasGridPatternPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::y'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::y
    return self.uglySide.call('ritual_get_25QCanvasGridPatternPrivate1y')

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::width'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::width
    return self.uglySide.call('ritual_get_25QCanvasGridPatternPrivate5width')

  @height.GET
  def _getHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::height'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::height
    return self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate6height',
    )

  @feather.GET
  def _getFeather(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::feather'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::feather
    return self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate7feather',
    )

  @angle.GET
  def _getAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::angle'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::angle
    return self.uglySide.call('ritual_get_25QCanvasGridPatternPrivate5angle')

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGridPatternPrivate::lineWidth'.
    """
    #  reads the data member qreal QCanvasGridPatternPrivate::lineWidth
    return self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate9lineWidth',
    )

  @changed.GET
  def _getChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QCanvasGridPatternPrivate::changed'.
    """
    #  reads the data member bool QCanvasGridPatternPrivate::changed
    return self.uglySide.call(
        'ritual_get_25QCanvasGridPatternPrivate7changed',
    )

  @overload(QCanvasBrushPrivate)
  def equals(self, other: QCanvasBrushPrivate) -> bool:
    """
    Calls Qt's 'bool QCanvasGridPatternPrivate::equals(const
    QCanvasBrushPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#equals

    Parameters
    ----------

    other : QCanvasBrushPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCanvasGridPatternPrivate::equals(const QCanvasBrushPrivate
    #      &other) const
    ritual = (
        'ritual_ZNK25QCanvasGridPatternPrivate6equalsERK19QCanvasBrushPriva'
        'te')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QCanvasGridPatternPrivate6equalsERK19QCanvasBrus'
          'hPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def createPaint(self, painter: Optional[QCanvasPainter]) -> QCPaint:
    """
    Calls Qt's 'QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter
    *painter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#createPaint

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
    #  QCPaint QCanvasGridPatternPrivate::createPaint(QCanvasPainter
    #      *painter) const
    ritual = (
        'ritual_ZNK25QCanvasGridPatternPrivate11createPaintEP14QCanvasPaint'
        'er')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QCanvasGridPatternPrivate11createPaintEP14QCanva'
          'sPainter')
    address = self.uglySide.call(ritual, self._addressOf(painter))
    from . import QCPaint
    return QCPaint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @paint.SET
  def _setPaint(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCanvasGridPatternPrivate::paint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('paint', value, QCPaint)
    #  writes the data member QCPaint QCanvasGridPatternPrivate::paint
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate5paint', self._valueOf(value),
    )

  @lineColor.SET
  def _setLineColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasGridPatternPrivate::lineColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('lineColor', value, QColor)
    #  writes the data member QColor QCanvasGridPatternPrivate::lineColor
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate9lineColor',
        self._valueOf(value),
    )

  @backgroundColor.SET
  def _setBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QCanvasGridPatternPrivate::backgroundColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('backgroundColor', value, QColor)
    #  writes the data member QColor
    #      QCanvasGridPatternPrivate::backgroundColor
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate15backgroundColor',
        self._valueOf(value),
    )

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::x'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::x
    self.uglySide.call('ritual_set_25QCanvasGridPatternPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::y'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::y
    self.uglySide.call('ritual_set_25QCanvasGridPatternPrivate1y', value)

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::width
    self.uglySide.call('ritual_set_25QCanvasGridPatternPrivate5width', value)

  @height.SET
  def _setHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::height'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('height', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::height
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate6height', value,
    )

  @feather.SET
  def _setFeather(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::feather'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('feather', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::feather
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate7feather', value,
    )

  @angle.SET
  def _setAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::angle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('angle', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::angle
    self.uglySide.call('ritual_set_25QCanvasGridPatternPrivate5angle', value)

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGridPatternPrivate::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, int, float)
    #  writes the data member qreal QCanvasGridPatternPrivate::lineWidth
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate9lineWidth', value,
    )

  @changed.SET
  def _setChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanvasGridPatternPrivate::changed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('changed', value, bool)
    #  writes the data member bool QCanvasGridPatternPrivate::changed
    self.uglySide.call(
        'ritual_set_25QCanvasGridPatternPrivate7changed', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasGridPatternPrivate:
    """
    Gives a new QCanvasGridPatternPrivate made by Qt's copy constructor: a
    C++ QCanvasGridPatternPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QCanvasGridPatternPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasGridPatternPrivate:
    """As '__copy__': C++ copies a QCanvasGridPatternPrivate whole."""
    return QCanvasGridPatternPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QCanvasGridPatternPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasGridPatternPrivate::QCanvasGridPatternPrivate(const
    QCanvasGridPatternPrivate &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html

    Parameters
    ----------

    a0 : QCanvasGridPatternPrivate
      Passed on as a value: Qt reads the C++ QCanvasGridPatternPrivate, which
      stays Python's own.
    """
    #  QCanvasGridPatternPrivate::QCanvasGridPatternPrivate(const
    #      QCanvasGridPatternPrivate &a0)
    self._noteCreation(QCanvasGridPatternPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasGridPatternPrivateC1ERKS_',
        self._valueOf(a0),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasGridPatternPrivate::QCanvasGridPatternPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html
    """
    #  QCanvasGridPatternPrivate::QCanvasGridPatternPrivate()
    self._noteCreation(QCanvasGridPatternPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasGridPatternPrivateC1Ev',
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
    Calls Qt's 'QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#clone

    Returns
    -------

    Optional[QCanvasBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBrushPrivate *QCanvasGridPatternPrivate::clone()
    ritual = 'ritual_ZN25QCanvasGridPatternPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QCanvasGridPatternPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCanvasBrushPrivate._cuteAt(address)

  def createGridPattern(self) -> None:
    """
    Calls Qt's 'void QCanvasGridPatternPrivate::createGridPattern() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgridpatternprivate.html#createGridPattern
    """
    #  void QCanvasGridPatternPrivate::createGridPattern() const
    self.uglySide.call(
        'ritual_ZNK25QCanvasGridPatternPrivate17createGridPatternEv',
    )
