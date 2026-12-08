"""
QQuickShapeStrokeFillParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShapeStrokeFillParams to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickShapePath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeStrokeFillParams(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeStrokeFillParams: a plain Python object
  standing in front of one C++ QQuickShapeStrokeFillParams.

  C++ hands a QQuickShapeStrokeFillParams around as a copy, so every C++
  QQuickShapeStrokeFillParams behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuickShapeStrokeFillParams yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickShapeStrokeFillParams that Python can read are attributes, 16 in all:
  'strokeColor', 'strokeWidth', 'fillColor', 'fillRule', 'joinStyle',
  'miterLimit', 'capStyle', 'strokeStyle', 'cosmeticStroke', 'dashOffset',
  'dashPattern', 'fillGradient', 'strokeGradient', 'fillTransform',
  'fillItem', 'trim'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapeStrokeFillParams::~QQuickShapeStrokeFillParams()': the
    destructor: Python removes its C++ QQuickShapeStrokeFillParams by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickShapeStrokeFillParams is created at the first use, not by
    'QQuickShapeStrokeFillParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapeStrokeFillParams back gives a copy the
    ritual made for Python, in a new cute QQuickShapeStrokeFillParams.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeStrokeFillParams'

  #  Qt's '~QQuickShapeStrokeFillParams()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickShapeStrokeFillParams behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQuickShapeStrokeFillParamsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeStrokeFillParams, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  strokeColor = Field()
  strokeWidth = Field()
  fillColor = Field()
  fillRule = Field()
  joinStyle = Field()
  miterLimit = Field()
  capStyle = Field()
  strokeStyle = Field()
  cosmeticStroke = Field()
  dashOffset = Field()
  dashPattern = Field()
  fillGradient = Field()
  strokeGradient = Field()
  fillTransform = Field()
  fillItem = Field()
  trim = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @strokeColor.GET
  def _getStrokeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickShapeStrokeFillParams::strokeColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapeStrokeFillParams. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickShapeStrokeFillParams::strokeColor
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams11strokeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @strokeWidth.GET
  def _getStrokeWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapeStrokeFillParams::strokeWidth'.
    """
    #  reads the data member qreal QQuickShapeStrokeFillParams::strokeWidth
    return self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams11strokeWidth',
    )

  @fillColor.GET
  def _getFillColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickShapeStrokeFillParams::fillColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapeStrokeFillParams. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickShapeStrokeFillParams::fillColor
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams9fillColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @fillRule.GET
  def _getFillRule(self) -> QQuickShapePath.FillRule:
    """
    Reads Qt's data member 'QQuickShapePath::FillRule
    QQuickShapeStrokeFillParams::fillRule'.
    """
    #  reads the data member QQuickShapePath::FillRule
    #      QQuickShapeStrokeFillParams::fillRule
    return QQuickShapePath.FillRule(self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams8fillRule',
    ))

  @joinStyle.GET
  def _getJoinStyle(self) -> QQuickShapePath.JoinStyle:
    """
    Reads Qt's data member 'QQuickShapePath::JoinStyle
    QQuickShapeStrokeFillParams::joinStyle'.
    """
    #  reads the data member QQuickShapePath::JoinStyle
    #      QQuickShapeStrokeFillParams::joinStyle
    return QQuickShapePath.JoinStyle(self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams9joinStyle',
    ))

  @miterLimit.GET
  def _getMiterLimit(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapeStrokeFillParams::miterLimit'.
    """
    #  reads the data member int QQuickShapeStrokeFillParams::miterLimit
    return self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams10miterLimit',
    )

  @capStyle.GET
  def _getCapStyle(self) -> QQuickShapePath.CapStyle:
    """
    Reads Qt's data member 'QQuickShapePath::CapStyle
    QQuickShapeStrokeFillParams::capStyle'.
    """
    #  reads the data member QQuickShapePath::CapStyle
    #      QQuickShapeStrokeFillParams::capStyle
    return QQuickShapePath.CapStyle(self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams8capStyle',
    ))

  @strokeStyle.GET
  def _getStrokeStyle(self) -> QQuickShapePath.StrokeStyle:
    """
    Reads Qt's data member 'QQuickShapePath::StrokeStyle
    QQuickShapeStrokeFillParams::strokeStyle'.
    """
    #  reads the data member QQuickShapePath::StrokeStyle
    #      QQuickShapeStrokeFillParams::strokeStyle
    return QQuickShapePath.StrokeStyle(self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams11strokeStyle',
    ))

  @cosmeticStroke.GET
  def _getCosmeticStroke(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShapeStrokeFillParams::cosmeticStroke'.
    """
    #  reads the data member bool QQuickShapeStrokeFillParams::cosmeticStroke
    return self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams14cosmeticStroke',
    )

  @dashOffset.GET
  def _getDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapeStrokeFillParams::dashOffset'.
    """
    #  reads the data member qreal QQuickShapeStrokeFillParams::dashOffset
    return self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams10dashOffset',
    )

  @dashPattern.GET
  def _getDashPattern(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal>
    QQuickShapeStrokeFillParams::dashPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickShapeStrokeFillParams. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qreal>
    #      QQuickShapeStrokeFillParams::dashPattern
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams11dashPattern',
    )
    return QList[float]._cuteInside(address, self)

  @fillGradient.GET
  def _getFillGradient(self) -> Optional[QQuickShapeGradient]:
    """
    Reads Qt's data member 'QQuickShapeGradient *
    QQuickShapeStrokeFillParams::fillGradient'.
    """
    #  reads the data member QQuickShapeGradient *
    #      QQuickShapeStrokeFillParams::fillGradient
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams12fillGradient',
    )
    from . import QQuickShapeGradient
    return QQuickShapeGradient._cuteAt(address)

  @strokeGradient.GET
  def _getStrokeGradient(self) -> Optional[QQuickShapeGradient]:
    """
    Reads Qt's data member 'QQuickShapeGradient *
    QQuickShapeStrokeFillParams::strokeGradient'.
    """
    #  reads the data member QQuickShapeGradient *
    #      QQuickShapeStrokeFillParams::strokeGradient
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams14strokeGradient',
    )
    from . import QQuickShapeGradient
    return QQuickShapeGradient._cuteAt(address)

  @fillTransform.GET
  def _getFillTransform(self) -> QSGTransform:
    """
    Reads Qt's data member 'QSGTransform
    QQuickShapeStrokeFillParams::fillTransform' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShapeStrokeFillParams. It keeps this object alive while it is held.
    """
    #  reads the data member QSGTransform
    #      QQuickShapeStrokeFillParams::fillTransform
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams13fillTransform',
    )
    from ..QtQuick import QSGTransform
    return QSGTransform._cuteInside(address, self)

  @fillItem.GET
  def _getFillItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickShapeStrokeFillParams::fillItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickShapeStrokeFillParams::fillItem
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams8fillItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @trim.GET
  def _getTrim(self) -> Optional[QQuickShapeTrim]:
    """
    Reads Qt's data member 'QQuickShapeTrim *
    QQuickShapeStrokeFillParams::trim'.
    """
    #  reads the data member QQuickShapeTrim *
    #      QQuickShapeStrokeFillParams::trim
    address = self.uglySide.call(
        'ritual_get_27QQuickShapeStrokeFillParams4trim',
    )
    from . import QQuickShapeTrim
    return QQuickShapeTrim._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @strokeColor.SET
  def _setStrokeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickShapeStrokeFillParams::strokeColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('strokeColor', value, QColor)
    #  writes the data member QColor QQuickShapeStrokeFillParams::strokeColor
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams11strokeColor',
        self._valueOf(value),
    )

  @strokeWidth.SET
  def _setStrokeWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapeStrokeFillParams::strokeWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeWidth', value, int, float)
    #  writes the data member qreal QQuickShapeStrokeFillParams::strokeWidth
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams11strokeWidth', value,
    )

  @fillColor.SET
  def _setFillColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickShapeStrokeFillParams::fillColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('fillColor', value, QColor)
    #  writes the data member QColor QQuickShapeStrokeFillParams::fillColor
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams9fillColor',
        self._valueOf(value),
    )

  @fillRule.SET
  def _setFillRule(self, value: QQuickShapePath.FillRule) -> None:
    """
    Writes Qt's data member 'QQuickShapePath::FillRule
    QQuickShapeStrokeFillParams::fillRule'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapePath.FillRule):
      raise TypeException('fillRule', value, QQuickShapePath.FillRule)
    #  writes the data member QQuickShapePath::FillRule
    #      QQuickShapeStrokeFillParams::fillRule
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams8fillRule', value.value,
    )

  @joinStyle.SET
  def _setJoinStyle(self, value: QQuickShapePath.JoinStyle) -> None:
    """
    Writes Qt's data member 'QQuickShapePath::JoinStyle
    QQuickShapeStrokeFillParams::joinStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapePath.JoinStyle):
      raise TypeException('joinStyle', value, QQuickShapePath.JoinStyle)
    #  writes the data member QQuickShapePath::JoinStyle
    #      QQuickShapeStrokeFillParams::joinStyle
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams9joinStyle', value.value,
    )

  @miterLimit.SET
  def _setMiterLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapeStrokeFillParams::miterLimit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('miterLimit', value, int)
    #  writes the data member int QQuickShapeStrokeFillParams::miterLimit
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams10miterLimit', value,
    )

  @capStyle.SET
  def _setCapStyle(self, value: QQuickShapePath.CapStyle) -> None:
    """
    Writes Qt's data member 'QQuickShapePath::CapStyle
    QQuickShapeStrokeFillParams::capStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapePath.CapStyle):
      raise TypeException('capStyle', value, QQuickShapePath.CapStyle)
    #  writes the data member QQuickShapePath::CapStyle
    #      QQuickShapeStrokeFillParams::capStyle
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams8capStyle', value.value,
    )

  @strokeStyle.SET
  def _setStrokeStyle(self, value: QQuickShapePath.StrokeStyle) -> None:
    """
    Writes Qt's data member 'QQuickShapePath::StrokeStyle
    QQuickShapeStrokeFillParams::strokeStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShapePath.StrokeStyle):
      raise TypeException('strokeStyle', value, QQuickShapePath.StrokeStyle)
    #  writes the data member QQuickShapePath::StrokeStyle
    #      QQuickShapeStrokeFillParams::strokeStyle
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams11strokeStyle', value.value,
    )

  @cosmeticStroke.SET
  def _setCosmeticStroke(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShapeStrokeFillParams::cosmeticStroke'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cosmeticStroke', value, bool)
    #  writes the data member bool
    #      QQuickShapeStrokeFillParams::cosmeticStroke
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams14cosmeticStroke', value,
    )

  @dashOffset.SET
  def _setDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapeStrokeFillParams::dashOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dashOffset', value, int, float)
    #  writes the data member qreal QQuickShapeStrokeFillParams::dashOffset
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams10dashOffset', value,
    )

  @dashPattern.SET
  def _setDashPattern(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QQuickShapeStrokeFillParams::dashPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('dashPattern', value, QList[float])
    #  writes the data member QList<qreal>
    #      QQuickShapeStrokeFillParams::dashPattern
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams11dashPattern',
        self._valueOf(value),
    )

  @fillGradient.SET
  def _setFillGradient(self, value: QQuickShapeGradient) -> None:
    """
    Writes Qt's data member 'QQuickShapeGradient *
    QQuickShapeStrokeFillParams::fillGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickShapeGradient
    if not isinstance(value, (QQuickShapeGradient, NoneType)):
      raise TypeException(
          'fillGradient', value, QQuickShapeGradient, NoneType)
    #  writes the data member QQuickShapeGradient *
    #      QQuickShapeStrokeFillParams::fillGradient
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams12fillGradient',
        self._addressOf(value),
    )

  @strokeGradient.SET
  def _setStrokeGradient(self, value: QQuickShapeGradient) -> None:
    """
    Writes Qt's data member 'QQuickShapeGradient *
    QQuickShapeStrokeFillParams::strokeGradient'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickShapeGradient
    if not isinstance(value, (QQuickShapeGradient, NoneType)):
      raise TypeException(
          'strokeGradient', value, QQuickShapeGradient, NoneType)
    #  writes the data member QQuickShapeGradient *
    #      QQuickShapeStrokeFillParams::strokeGradient
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams14strokeGradient',
        self._addressOf(value),
    )

  @fillTransform.SET
  def _setFillTransform(self, value: QSGTransform) -> None:
    """
    Writes Qt's data member 'QSGTransform
    QQuickShapeStrokeFillParams::fillTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGTransform
    if not isinstance(value, QSGTransform):
      raise TypeException('fillTransform', value, QSGTransform)
    #  writes the data member QSGTransform
    #      QQuickShapeStrokeFillParams::fillTransform
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams13fillTransform',
        self._valueOf(value),
    )

  @fillItem.SET
  def _setFillItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickShapeStrokeFillParams::fillItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('fillItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickShapeStrokeFillParams::fillItem
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams8fillItem',
        self._addressOf(value),
    )

  @trim.SET
  def _setTrim(self, value: QQuickShapeTrim) -> None:
    """
    Writes Qt's data member 'QQuickShapeTrim *
    QQuickShapeStrokeFillParams::trim'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickShapeTrim
    if not isinstance(value, (QQuickShapeTrim, NoneType)):
      raise TypeException('trim', value, QQuickShapeTrim, NoneType)
    #  writes the data member QQuickShapeTrim *
    #      QQuickShapeStrokeFillParams::trim
    self.uglySide.call(
        'ritual_set_27QQuickShapeStrokeFillParams4trim',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickShapeStrokeFillParams:
    """
    Gives a new QQuickShapeStrokeFillParams made by Qt's copy constructor: a
    C++ QQuickShapeStrokeFillParams of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickShapeStrokeFillParams(self)

  def __deepcopy__(self, memo: dict) -> QQuickShapeStrokeFillParams:
    """As '__copy__': C++ copies a QQuickShapeStrokeFillParams whole."""
    return QQuickShapeStrokeFillParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapestrokefillparams.html
    """
    #  QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams()
    self._noteCreation(QQuickShapeStrokeFillParams, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN27QQuickShapeStrokeFillParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickShapeStrokeFillParams) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams(const
    QQuickShapeStrokeFillParams &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapestrokefillparams.html

    Parameters
    ----------

    other : QQuickShapeStrokeFillParams
      Passed on as a value: Qt reads the C++ QQuickShapeStrokeFillParams,
      which stays Python's own.
    """
    #  QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams(const
    #      QQuickShapeStrokeFillParams &other)
    self._noteCreation(QQuickShapeStrokeFillParams, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN27QQuickShapeStrokeFillParamsC1ERKS_',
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
