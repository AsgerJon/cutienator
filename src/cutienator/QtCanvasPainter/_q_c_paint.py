"""
QCPaint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpaint_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCPaint to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QCanvasBrushType


class QCPaint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCPaint: a plain Python object standing in front of
  one C++ QCPaint.

  C++ hands a QCPaint around as a copy, so every C++ QCPaint behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCPaint yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCPaint that Python can read are
  attributes, 8 in all: 'transform', 'innerColor', 'outerColor', 'brushType',
  'imageId', 'radius', 'feather', 'alpha'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCPaint::~QCPaint()': the destructor: Python removes its C++
    QCPaint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCPaint is created at the first use, not by 'QCPaint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCPaint back gives a copy the ritual made for Python,
    in a new cute QCPaint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCPaint'

  #  Qt's '~QCPaint()'. Naming it makes this a value class: Python owns every
  #  C++ QCPaint behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QCPaintD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCPaint, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  transform = Field()
  innerColor = Field()
  outerColor = Field()
  brushType = Field()
  imageId = Field()
  radius = Field()
  feather = Field()
  alpha = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QCPaint::transform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCPaint. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QCPaint::transform
    address = self.uglySide.call('ritual_get_7QCPaint9transform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @innerColor.GET
  def _getInnerColor(self) -> QCColor:
    """
    Reads Qt's data member 'QCColor QCPaint::innerColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCPaint. It keeps this object alive while it is held.
    """
    #  reads the data member QCColor QCPaint::innerColor
    address = self.uglySide.call('ritual_get_7QCPaint10innerColor')
    from . import QCColor
    return QCColor._cuteInside(address, self)

  @outerColor.GET
  def _getOuterColor(self) -> QCColor:
    """
    Reads Qt's data member 'QCColor QCPaint::outerColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCPaint. It keeps this object alive while it is held.
    """
    #  reads the data member QCColor QCPaint::outerColor
    address = self.uglySide.call('ritual_get_7QCPaint10outerColor')
    from . import QCColor
    return QCColor._cuteInside(address, self)

  @brushType.GET
  def _getBrushType(self) -> QCanvasBrushType:
    """
    Reads Qt's data member 'QCanvasBrushType QCPaint::brushType'.
    """
    #  reads the data member QCanvasBrushType QCPaint::brushType
    return QCanvasBrushType(self.uglySide.call(
        'ritual_get_7QCPaint9brushType',
    ))

  @imageId.GET
  def _getImageId(self) -> int:
    """
    Reads Qt's data member 'int QCPaint::imageId'.
    """
    #  reads the data member int QCPaint::imageId
    return self.uglySide.call('ritual_get_7QCPaint7imageId')

  @radius.GET
  def _getRadius(self) -> float:
    """
    Reads Qt's data member 'float QCPaint::radius'.
    """
    #  reads the data member float QCPaint::radius
    return self.uglySide.call('ritual_get_7QCPaint6radius')

  @feather.GET
  def _getFeather(self) -> float:
    """
    Reads Qt's data member 'float QCPaint::feather'.
    """
    #  reads the data member float QCPaint::feather
    return self.uglySide.call('ritual_get_7QCPaint7feather')

  @alpha.GET
  def _getAlpha(self) -> float:
    """
    Reads Qt's data member 'float QCPaint::alpha'.
    """
    #  reads the data member float QCPaint::alpha
    return self.uglySide.call('ritual_get_7QCPaint5alpha')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QCPaint::transform'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QCPaint::transform
    self.uglySide.call('ritual_set_7QCPaint9transform', self._valueOf(value))

  @innerColor.SET
  def _setInnerColor(self, value: QCColor) -> None:
    """
    Writes Qt's data member 'QCColor QCPaint::innerColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QCColor
    if not isinstance(value, QCColor):
      raise TypeException('innerColor', value, QCColor)
    #  writes the data member QCColor QCPaint::innerColor
    self.uglySide.call(
        'ritual_set_7QCPaint10innerColor', self._valueOf(value),
    )

  @outerColor.SET
  def _setOuterColor(self, value: QCColor) -> None:
    """
    Writes Qt's data member 'QCColor QCPaint::outerColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QCColor
    if not isinstance(value, QCColor):
      raise TypeException('outerColor', value, QCColor)
    #  writes the data member QCColor QCPaint::outerColor
    self.uglySide.call(
        'ritual_set_7QCPaint10outerColor', self._valueOf(value),
    )

  @brushType.SET
  def _setBrushType(self, value: QCanvasBrushType) -> None:
    """
    Writes Qt's data member 'QCanvasBrushType QCPaint::brushType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasBrushType):
      raise TypeException('brushType', value, QCanvasBrushType)
    #  writes the data member QCanvasBrushType QCPaint::brushType
    self.uglySide.call('ritual_set_7QCPaint9brushType', value.value)

  @imageId.SET
  def _setImageId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPaint::imageId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageId', value, int)
    #  writes the data member int QCPaint::imageId
    self.uglySide.call('ritual_set_7QCPaint7imageId', value)

  @radius.SET
  def _setRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPaint::radius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('radius', value, int, float)
    #  writes the data member float QCPaint::radius
    self.uglySide.call('ritual_set_7QCPaint6radius', value)

  @feather.SET
  def _setFeather(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPaint::feather'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('feather', value, int, float)
    #  writes the data member float QCPaint::feather
    self.uglySide.call('ritual_set_7QCPaint7feather', value)

  @alpha.SET
  def _setAlpha(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPaint::alpha'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('alpha', value, int, float)
    #  writes the data member float QCPaint::alpha
    self.uglySide.call('ritual_set_7QCPaint5alpha', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCPaint:
    """
    Gives a new QCPaint made by Qt's copy constructor: a C++ QCPaint of its
    own, which Python owns, holding what this one holds.
    """
    return QCPaint(self)

  def __deepcopy__(self, memo: dict) -> QCPaint:
    """As '__copy__': C++ copies a QCPaint whole."""
    return QCPaint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCPaint::QCPaint()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpaint.html#QCPaint
    """
    #  QCPaint::QCPaint()
    self._noteCreation(QCPaint, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCPaintC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCPaint) -> None:
    """
    Notes what was given, for Qt's 'QCPaint::QCPaint(const QCPaint &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpaint.html#QCPaint

    Parameters
    ----------

    other : QCPaint
      Passed on as a value: Qt reads the C++ QCPaint, which stays Python's
      own.
    """
    #  QCPaint::QCPaint(const QCPaint &other)
    self._noteCreation(QCPaint, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCPaintC1ERKS_', self._valueOf(other),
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
