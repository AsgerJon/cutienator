"""
QCanvasImagePatternPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasimagepattern_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasImagePatternPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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

  from . import QCPaint, QCanvasBrush, QCanvasImagePattern, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasBrush = WAIT['QCanvasBrush']
  QCanvasImagePattern = WAIT['QCanvasImagePattern']
  QCanvasPainter = WAIT['QCanvasPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasImagePatternPrivate(QCanvasBrushPrivate):
  """
  The cute side of Qt's QCanvasImagePatternPrivate: a plain Python object
  standing in front of one C++ QCanvasImagePatternPrivate.

  It is built on the cute 'QCanvasBrushPrivate', as Qt's
  QCanvasImagePatternPrivate is built on Qt's QCanvasBrushPrivate, and has
  everything that class has.

  C++ hands a QCanvasImagePatternPrivate around as a copy, so every C++
  QCanvasImagePatternPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QCanvasImagePatternPrivate that has a ritual and
  that Python can call so far, 7 names in all: 'nextSerialNumber', 'clone',
  'equals', 'createPaint', 'get', 'create', 'getFromCanvasBrush'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanvasImagePatternPrivate that Python can read are attributes, 10 in all:
  'image', 'paint', 'tintColor', 'x', 'y', 'width', 'height', 'angle',
  'changed', 'serialNumber'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasImagePatternPrivate
    *QCanvasImagePatternPrivate::get(const QCanvasImagePattern *brush)':
    takes in Python what 'QCanvasImagePatternPrivate
    *QCanvasImagePatternPrivate::get(QCanvasImagePattern *brush)' takes.
  - Qt's 'QCanvasImagePatternPrivate::~QCanvasImagePatternPrivate()': the
    destructor: Python removes its C++ QCanvasImagePatternPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCanvasImagePatternPrivate is created at the first use, not by
    'QCanvasImagePatternPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasImagePatternPrivate back gives a copy the
    ritual made for Python, in a new cute QCanvasImagePatternPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def nextSerialNumber() -> int:
    """
    Calls Qt's 'uint QCanvasImagePatternPrivate::nextSerialNumber()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#nextSerialNumber
    """
    #  uint QCanvasImagePatternPrivate::nextSerialNumber()
    return Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN26QCanvasImagePatternPrivate16nextSerialNumberEv',
    )

  @staticmethod
  @overload(QCanvasImagePattern)
  @overload(NoneType)
  def get(
      brush: Optional[QCanvasImagePattern],
  ) -> Optional[QCanvasImagePatternPrivate]:
    """
    Calls Qt's 'QCanvasImagePatternPrivate
    *QCanvasImagePatternPrivate::get(QCanvasImagePattern *brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#get

    Parameters
    ----------

    brush : Optional[QCanvasImagePattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasImagePatternPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasImagePatternPrivate
    #      *QCanvasImagePatternPrivate::get(QCanvasImagePattern *brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN26QCanvasImagePatternPrivate3getEP19QCanvasImagePattern',
        CuteMixin._addressOf(brush),
    )
    return QCanvasImagePatternPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def create(p: Optional[QCanvasImagePatternPrivate]) -> QCanvasImagePattern:
    """
    Calls Qt's 'QCanvasImagePattern
    QCanvasImagePatternPrivate::create(QCanvasImagePatternPrivate *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#create

    Parameters
    ----------

    p : Optional[QCanvasImagePatternPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCanvasImagePattern
      A new cute QCanvasImagePattern around the copy Qt gave back. Python
      owns it.
    """
    #  QCanvasImagePattern
    #      QCanvasImagePatternPrivate::create(QCanvasImagePatternPrivate *p)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN26QCanvasImagePatternPrivate6createEPS_',
        CuteMixin._addressOf(p),
    )
    from . import QCanvasImagePattern
    return QCanvasImagePattern._cuteOwning(address)

  @staticmethod
  @overload(QCanvasBrush)
  def getFromCanvasBrush(brush: QCanvasBrush) -> QCanvasImagePattern:
    """
    Calls Qt's 'QCanvasImagePattern
    QCanvasImagePatternPrivate::getFromCanvasBrush(const QCanvasBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#getFromCanvasBrush

    Parameters
    ----------

    brush : QCanvasBrush
      Passed on as a value: Qt reads the C++ QCanvasBrush, which stays
      Python's own.

    Returns
    -------

    QCanvasImagePattern
      A new cute QCanvasImagePattern around the copy Qt gave back. Python
      owns it.
    """
    #  QCanvasImagePattern
    #      QCanvasImagePatternPrivate::getFromCanvasBrush(const QCanvasBrush
    #      &brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN26QCanvasImagePatternPrivate18getFromCanvasBrushERK12QCan'
        'vasBrush',
        CuteMixin._valueOf(brush),
    )
    from . import QCanvasImagePattern
    return QCanvasImagePattern._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasImagePatternPrivate'

  #  A C++ QCanvasImagePatternPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasImagePatternPrivate'

  #  Qt's '~QCanvasImagePatternPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QCanvasImagePatternPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QCanvasImagePatternPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasImagePatternPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  image = Field()
  paint = Field()
  tintColor = Field()
  x = Field()
  y = Field()
  width = Field()
  height = Field()
  angle = Field()
  changed = Field()
  serialNumber = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @image.GET
  def _getImage(self) -> QCanvasImage:
    """
    Reads Qt's data member 'QCanvasImage QCanvasImagePatternPrivate::image'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasImagePatternPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCanvasImage QCanvasImagePatternPrivate::image
    address = self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate5image',
    )
    from . import QCanvasImage
    return QCanvasImage._cuteInside(address, self)

  @paint.GET
  def _getPaint(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCanvasImagePatternPrivate::paint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasImagePatternPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCPaint QCanvasImagePatternPrivate::paint
    address = self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate5paint',
    )
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @tintColor.GET
  def _getTintColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasImagePatternPrivate::tintColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasImagePatternPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QCanvasImagePatternPrivate::tintColor
    address = self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate9tintColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePatternPrivate::x'.
    """
    #  reads the data member qreal QCanvasImagePatternPrivate::x
    return self.uglySide.call('ritual_get_26QCanvasImagePatternPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePatternPrivate::y'.
    """
    #  reads the data member qreal QCanvasImagePatternPrivate::y
    return self.uglySide.call('ritual_get_26QCanvasImagePatternPrivate1y')

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePatternPrivate::width'.
    """
    #  reads the data member qreal QCanvasImagePatternPrivate::width
    return self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate5width',
    )

  @height.GET
  def _getHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePatternPrivate::height'.
    """
    #  reads the data member qreal QCanvasImagePatternPrivate::height
    return self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate6height',
    )

  @angle.GET
  def _getAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePatternPrivate::angle'.
    """
    #  reads the data member qreal QCanvasImagePatternPrivate::angle
    return self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate5angle',
    )

  @changed.GET
  def _getChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QCanvasImagePatternPrivate::changed'.
    """
    #  reads the data member bool QCanvasImagePatternPrivate::changed
    return self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate7changed',
    )

  @serialNumber.GET
  def _getSerialNumber(self) -> int:
    """
    Reads Qt's data member 'uint QCanvasImagePatternPrivate::serialNumber'.
    """
    #  reads the data member uint QCanvasImagePatternPrivate::serialNumber
    return self.uglySide.call(
        'ritual_get_26QCanvasImagePatternPrivate12serialNumber',
    )

  @overload(QCanvasBrushPrivate)
  def equals(self, other: QCanvasBrushPrivate) -> bool:
    """
    Calls Qt's 'bool QCanvasImagePatternPrivate::equals(const
    QCanvasBrushPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#equals

    Parameters
    ----------

    other : QCanvasBrushPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCanvasImagePatternPrivate::equals(const QCanvasBrushPrivate
    #      &other) const
    ritual = (
        'ritual_ZNK26QCanvasImagePatternPrivate6equalsERK19QCanvasBrushPriv'
        'ate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QCanvasImagePatternPrivate6equalsERK19QCanvasBru'
          'shPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def createPaint(self, painter: Optional[QCanvasPainter]) -> QCPaint:
    """
    Calls Qt's 'QCPaint
    QCanvasImagePatternPrivate::createPaint(QCanvasPainter *painter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#createPaint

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
    #  QCPaint QCanvasImagePatternPrivate::createPaint(QCanvasPainter
    #      *painter) const
    ritual = (
        'ritual_ZNK26QCanvasImagePatternPrivate11createPaintEP14QCanvasPain'
        'ter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QCanvasImagePatternPrivate11createPaintEP14QCanv'
          'asPainter')
    address = self.uglySide.call(ritual, self._addressOf(painter))
    from . import QCPaint
    return QCPaint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @image.SET
  def _setImage(self, value: QCanvasImage) -> None:
    """
    Writes Qt's data member 'QCanvasImage QCanvasImagePatternPrivate::image'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCanvasImage
    if not isinstance(value, QCanvasImage):
      raise TypeException('image', value, QCanvasImage)
    #  writes the data member QCanvasImage QCanvasImagePatternPrivate::image
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate5image',
        self._valueOf(value),
    )

  @paint.SET
  def _setPaint(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCanvasImagePatternPrivate::paint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('paint', value, QCPaint)
    #  writes the data member QCPaint QCanvasImagePatternPrivate::paint
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate5paint',
        self._valueOf(value),
    )

  @tintColor.SET
  def _setTintColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasImagePatternPrivate::tintColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('tintColor', value, QColor)
    #  writes the data member QColor QCanvasImagePatternPrivate::tintColor
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate9tintColor',
        self._valueOf(value),
    )

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePatternPrivate::x'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QCanvasImagePatternPrivate::x
    self.uglySide.call('ritual_set_26QCanvasImagePatternPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePatternPrivate::y'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QCanvasImagePatternPrivate::y
    self.uglySide.call('ritual_set_26QCanvasImagePatternPrivate1y', value)

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePatternPrivate::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member qreal QCanvasImagePatternPrivate::width
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate5width', value,
    )

  @height.SET
  def _setHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePatternPrivate::height'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('height', value, int, float)
    #  writes the data member qreal QCanvasImagePatternPrivate::height
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate6height', value,
    )

  @angle.SET
  def _setAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePatternPrivate::angle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('angle', value, int, float)
    #  writes the data member qreal QCanvasImagePatternPrivate::angle
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate5angle', value,
    )

  @changed.SET
  def _setChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanvasImagePatternPrivate::changed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('changed', value, bool)
    #  writes the data member bool QCanvasImagePatternPrivate::changed
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate7changed', value,
    )

  @serialNumber.SET
  def _setSerialNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCanvasImagePatternPrivate::serialNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serialNumber', value, int)
    #  writes the data member uint QCanvasImagePatternPrivate::serialNumber
    self.uglySide.call(
        'ritual_set_26QCanvasImagePatternPrivate12serialNumber', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasImagePatternPrivate:
    """
    Gives a new QCanvasImagePatternPrivate made by Qt's copy constructor: a
    C++ QCanvasImagePatternPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QCanvasImagePatternPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasImagePatternPrivate:
    """As '__copy__': C++ copies a QCanvasImagePatternPrivate whole."""
    return QCanvasImagePatternPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QCanvasImagePatternPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImagePatternPrivate::QCanvasImagePatternPrivate(const
    QCanvasImagePatternPrivate &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html

    Parameters
    ----------

    a0 : QCanvasImagePatternPrivate
      Passed on as a value: Qt reads the C++ QCanvasImagePatternPrivate,
      which stays Python's own.
    """
    #  QCanvasImagePatternPrivate::QCanvasImagePatternPrivate(const
    #      QCanvasImagePatternPrivate &a0)
    self._noteCreation(QCanvasImagePatternPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN26QCanvasImagePatternPrivateC1ERKS_',
        self._valueOf(a0),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImagePatternPrivate::QCanvasImagePatternPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html
    """
    #  QCanvasImagePatternPrivate::QCanvasImagePatternPrivate()
    self._noteCreation(QCanvasImagePatternPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN26QCanvasImagePatternPrivateC1Ev',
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
    Calls Qt's 'QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagepatternprivate.html#clone

    Returns
    -------

    Optional[QCanvasBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBrushPrivate *QCanvasImagePatternPrivate::clone()
    ritual = 'ritual_ZN26QCanvasImagePatternPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QCanvasImagePatternPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCanvasBrushPrivate._cuteAt(address)
