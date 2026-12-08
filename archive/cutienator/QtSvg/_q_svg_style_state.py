"""
QSvgStyleState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgStyleState to be private: it declares the class in a header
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
from . import QtSvg

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSvgStyleState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgStyleState: a plain Python object standing in
  front of one C++ QSvgStyleState.

  C++ hands a QSvgStyleState around as a copy, so every C++ QSvgStyleState
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSvgStyleState yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSvgStyleState that Python
  can read are attributes, 10 in all: 'fill', 'stroke', 'fillOpacity',
  'strokeOpacity', 'opacity', 'transform', 'offsetPath', 'offsetDistance',
  'offsetRotate', 'offsetRotateType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgStyleState::~QSvgStyleState()': the destructor: Python removes
    its C++ QSvgStyleState by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<QPainterPath>
    QSvgStyleState::offsetPath': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QSvgStyleState is created at the first use, not by
    'QSvgStyleState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgStyleState back gives a copy the ritual made for
    Python, in a new cute QSvgStyleState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgStyleState'

  #  Qt's '~QSvgStyleState()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgStyleState behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSvgStyleStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgStyleState, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fill = Field()
  stroke = Field()
  fillOpacity = Field()
  strokeOpacity = Field()
  opacity = Field()
  transform = Field()
  offsetPath = Field()
  offsetDistance = Field()
  offsetRotate = Field()
  offsetRotateType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fill.GET
  def _getFill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgStyleState::fill' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgStyleState. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QSvgStyleState::fill
    address = self.uglySide.call('ritual_get_14QSvgStyleState4fill')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @stroke.GET
  def _getStroke(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSvgStyleState::stroke' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgStyleState. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QSvgStyleState::stroke
    address = self.uglySide.call('ritual_get_14QSvgStyleState6stroke')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @fillOpacity.GET
  def _getFillOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStyleState::fillOpacity'.
    """
    #  reads the data member qreal QSvgStyleState::fillOpacity
    return self.uglySide.call('ritual_get_14QSvgStyleState11fillOpacity')

  @strokeOpacity.GET
  def _getStrokeOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStyleState::strokeOpacity'.
    """
    #  reads the data member qreal QSvgStyleState::strokeOpacity
    return self.uglySide.call('ritual_get_14QSvgStyleState13strokeOpacity')

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStyleState::opacity'.
    """
    #  reads the data member qreal QSvgStyleState::opacity
    return self.uglySide.call('ritual_get_14QSvgStyleState7opacity')

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgStyleState::transform' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgStyleState. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QSvgStyleState::transform
    address = self.uglySide.call('ritual_get_14QSvgStyleState9transform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @offsetPath.GET
  def _getOffsetPath(self) -> Optional[QPainterPath]:
    """
    Reads Qt's data member 'std::optional<QPainterPath>
    QSvgStyleState::offsetPath'.
    """
    #  reads the data member std::optional<QPainterPath>
    #      QSvgStyleState::offsetPath
    address = self.uglySide.call('ritual_get_14QSvgStyleState10offsetPath')
    if address is None:
      return None
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  @offsetDistance.GET
  def _getOffsetDistance(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStyleState::offsetDistance'.
    """
    #  reads the data member qreal QSvgStyleState::offsetDistance
    return self.uglySide.call('ritual_get_14QSvgStyleState14offsetDistance')

  @offsetRotate.GET
  def _getOffsetRotate(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgStyleState::offsetRotate'.
    """
    #  reads the data member qreal QSvgStyleState::offsetRotate
    return self.uglySide.call('ritual_get_14QSvgStyleState12offsetRotate')

  @offsetRotateType.GET
  def _getOffsetRotateType(self) -> QtSvg.OffsetRotateType:
    """
    Reads Qt's data member 'QtSvg::OffsetRotateType
    QSvgStyleState::offsetRotateType'.
    """
    #  reads the data member QtSvg::OffsetRotateType
    #      QSvgStyleState::offsetRotateType
    return QtSvg.OffsetRotateType(self.uglySide.call(
        'ritual_get_14QSvgStyleState16offsetRotateType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fill.SET
  def _setFill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgStyleState::fill'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('fill', value, QBrush)
    #  writes the data member QBrush QSvgStyleState::fill
    self.uglySide.call(
        'ritual_set_14QSvgStyleState4fill', self._valueOf(value),
    )

  @stroke.SET
  def _setStroke(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSvgStyleState::stroke'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('stroke', value, QPen)
    #  writes the data member QPen QSvgStyleState::stroke
    self.uglySide.call(
        'ritual_set_14QSvgStyleState6stroke', self._valueOf(value),
    )

  @fillOpacity.SET
  def _setFillOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStyleState::fillOpacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fillOpacity', value, int, float)
    #  writes the data member qreal QSvgStyleState::fillOpacity
    self.uglySide.call('ritual_set_14QSvgStyleState11fillOpacity', value)

  @strokeOpacity.SET
  def _setStrokeOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStyleState::strokeOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeOpacity', value, int, float)
    #  writes the data member qreal QSvgStyleState::strokeOpacity
    self.uglySide.call('ritual_set_14QSvgStyleState13strokeOpacity', value)

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStyleState::opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QSvgStyleState::opacity
    self.uglySide.call('ritual_set_14QSvgStyleState7opacity', value)

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgStyleState::transform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QSvgStyleState::transform
    self.uglySide.call(
        'ritual_set_14QSvgStyleState9transform', self._valueOf(value),
    )

  @offsetDistance.SET
  def _setOffsetDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStyleState::offsetDistance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offsetDistance', value, int, float)
    #  writes the data member qreal QSvgStyleState::offsetDistance
    self.uglySide.call('ritual_set_14QSvgStyleState14offsetDistance', value)

  @offsetRotate.SET
  def _setOffsetRotate(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgStyleState::offsetRotate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offsetRotate', value, int, float)
    #  writes the data member qreal QSvgStyleState::offsetRotate
    self.uglySide.call('ritual_set_14QSvgStyleState12offsetRotate', value)

  @offsetRotateType.SET
  def _setOffsetRotateType(self, value: QtSvg.OffsetRotateType) -> None:
    """
    Writes Qt's data member 'QtSvg::OffsetRotateType
    QSvgStyleState::offsetRotateType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtSvg.OffsetRotateType):
      raise TypeException('offsetRotateType', value, QtSvg.OffsetRotateType)
    #  writes the data member QtSvg::OffsetRotateType
    #      QSvgStyleState::offsetRotateType
    self.uglySide.call(
        'ritual_set_14QSvgStyleState16offsetRotateType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgStyleState:
    """
    Gives a new QSvgStyleState made by Qt's copy constructor: a C++
    QSvgStyleState of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgStyleState(self)

  def __deepcopy__(self, memo: dict) -> QSvgStyleState:
    """As '__copy__': C++ copies a QSvgStyleState whole."""
    return QSvgStyleState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgStyleState::QSvgStyleState()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstylestate.html#QSvgStyleState
    """
    #  QSvgStyleState::QSvgStyleState()
    self._noteCreation(QSvgStyleState, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN14QSvgStyleStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgStyleState) -> None:
    """
    Notes what was given, for Qt's 'QSvgStyleState::QSvgStyleState(const
    QSvgStyleState &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstylestate.html#QSvgStyleState

    Parameters
    ----------

    other : QSvgStyleState
      Passed on as a value: Qt reads the C++ QSvgStyleState, which stays
      Python's own.
    """
    #  QSvgStyleState::QSvgStyleState(const QSvgStyleState &other)
    self._noteCreation(QSvgStyleState, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN14QSvgStyleStateC1ERKS_', self._valueOf(other),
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
