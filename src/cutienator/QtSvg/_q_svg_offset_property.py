"""
QSvgOffsetProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgOffsetProperty to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class QSvgOffsetProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgOffsetProperty: a plain Python object standing in
  front of one C++ QSvgOffsetProperty.

  C++ hands a QSvgOffsetProperty around as a copy, so every C++
  QSvgOffsetProperty behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSvgOffsetProperty yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSvgOffsetProperty that
  Python can read are attributes, 4 in all: 'path', 'distance', 'angle',
  'rotateType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgOffsetProperty::~QSvgOffsetProperty()': the destructor: Python
    removes its C++ QSvgOffsetProperty by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<QPainterPath>
    QSvgOffsetProperty::path': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QSvgOffsetProperty is created at the first use, not by
    'QSvgOffsetProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgOffsetProperty back gives a copy the ritual made
    for Python, in a new cute QSvgOffsetProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgOffsetProperty'

  #  Qt's '~QSvgOffsetProperty()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgOffsetProperty behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSvgOffsetPropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgOffsetProperty, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  path = Field()
  distance = Field()
  angle = Field()
  rotateType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> Optional[QPainterPath]:
    """
    Reads Qt's data member 'std::optional<QPainterPath>
    QSvgOffsetProperty::path'.
    """
    #  reads the data member std::optional<QPainterPath>
    #      QSvgOffsetProperty::path
    address = self.uglySide.call('ritual_get_18QSvgOffsetProperty4path')
    if address is None:
      return None
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  @distance.GET
  def _getDistance(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOffsetProperty::distance'.
    """
    #  reads the data member qreal QSvgOffsetProperty::distance
    return self.uglySide.call('ritual_get_18QSvgOffsetProperty8distance')

  @angle.GET
  def _getAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOffsetProperty::angle'.
    """
    #  reads the data member qreal QSvgOffsetProperty::angle
    return self.uglySide.call('ritual_get_18QSvgOffsetProperty5angle')

  @rotateType.GET
  def _getRotateType(self) -> QtSvg.OffsetRotateType:
    """
    Reads Qt's data member 'QtSvg::OffsetRotateType
    QSvgOffsetProperty::rotateType'.
    """
    #  reads the data member QtSvg::OffsetRotateType
    #      QSvgOffsetProperty::rotateType
    return QtSvg.OffsetRotateType(self.uglySide.call(
        'ritual_get_18QSvgOffsetProperty10rotateType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @distance.SET
  def _setDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOffsetProperty::distance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('distance', value, int, float)
    #  writes the data member qreal QSvgOffsetProperty::distance
    self.uglySide.call('ritual_set_18QSvgOffsetProperty8distance', value)

  @angle.SET
  def _setAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOffsetProperty::angle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('angle', value, int, float)
    #  writes the data member qreal QSvgOffsetProperty::angle
    self.uglySide.call('ritual_set_18QSvgOffsetProperty5angle', value)

  @rotateType.SET
  def _setRotateType(self, value: QtSvg.OffsetRotateType) -> None:
    """
    Writes Qt's data member 'QtSvg::OffsetRotateType
    QSvgOffsetProperty::rotateType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtSvg.OffsetRotateType):
      raise TypeException('rotateType', value, QtSvg.OffsetRotateType)
    #  writes the data member QtSvg::OffsetRotateType
    #      QSvgOffsetProperty::rotateType
    self.uglySide.call(
        'ritual_set_18QSvgOffsetProperty10rotateType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgOffsetProperty:
    """
    Gives a new QSvgOffsetProperty made by Qt's copy constructor: a C++
    QSvgOffsetProperty of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgOffsetProperty(self)

  def __deepcopy__(self, memo: dict) -> QSvgOffsetProperty:
    """As '__copy__': C++ copies a QSvgOffsetProperty whole."""
    return QSvgOffsetProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSvgOffsetProperty::QSvgOffsetProperty()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgoffsetproperty.html#QSvgOffsetProperty
    """
    #  QSvgOffsetProperty::QSvgOffsetProperty()
    self._noteCreation(QSvgOffsetProperty, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN18QSvgOffsetPropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgOffsetProperty) -> None:
    """
    Notes what was given, for Qt's
    'QSvgOffsetProperty::QSvgOffsetProperty(const QSvgOffsetProperty
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgoffsetproperty.html#QSvgOffsetProperty

    Parameters
    ----------

    other : QSvgOffsetProperty
      Passed on as a value: Qt reads the C++ QSvgOffsetProperty, which stays
      Python's own.
    """
    #  QSvgOffsetProperty::QSvgOffsetProperty(const QSvgOffsetProperty
    #      &other)
    self._noteCreation(QSvgOffsetProperty, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN18QSvgOffsetPropertyC1ERKS_',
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
