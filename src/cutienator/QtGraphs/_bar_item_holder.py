"""
BarItemHolder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/barinstancing_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means BarItemHolder to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class BarItemHolder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's BarItemHolder: a plain Python object standing in
  front of one C++ BarItemHolder.

  C++ hands a BarItemHolder around as a copy, so every C++ BarItemHolder
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's BarItemHolder yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's BarItemHolder that Python
  can read are attributes, 7 in all: 'position', 'rotation', 'scale',
  'coord', 'heightValue', 'selectedBar', 'color'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BarItemHolder::~BarItemHolder()': the destructor: Python removes
    its C++ BarItemHolder by it, and has no other use for it.

  What to expect
  --------------

  - The C++ BarItemHolder is created at the first use, not by
    'BarItemHolder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BarItemHolder back gives a copy the ritual made for
    Python, in a new cute BarItemHolder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BarItemHolder'

  #  Qt's '~BarItemHolder()'. Naming it makes this a value class: Python owns
  #  every C++ BarItemHolder behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13BarItemHolderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BarItemHolder, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  position = Field()
  rotation = Field()
  scale = Field()
  coord = Field()
  heightValue = Field()
  selectedBar = Field()
  color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D BarItemHolder::position' in place: what
    it gives stands for the member itself, and a change made through it
    changes this BarItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D BarItemHolder::position
    address = self.uglySide.call('ritual_get_13BarItemHolder8position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @rotation.GET
  def _getRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion BarItemHolder::rotation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this BarItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion BarItemHolder::rotation
    address = self.uglySide.call('ritual_get_13BarItemHolder8rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D BarItemHolder::scale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BarItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D BarItemHolder::scale
    address = self.uglySide.call('ritual_get_13BarItemHolder5scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @coord.GET
  def _getCoord(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint BarItemHolder::coord' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BarItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint BarItemHolder::coord
    address = self.uglySide.call('ritual_get_13BarItemHolder5coord')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @heightValue.GET
  def _getHeightValue(self) -> float:
    """
    Reads Qt's data member 'float BarItemHolder::heightValue'.
    """
    #  reads the data member float BarItemHolder::heightValue
    return self.uglySide.call('ritual_get_13BarItemHolder11heightValue')

  @selectedBar.GET
  def _getSelectedBar(self) -> bool:
    """
    Reads Qt's data member 'bool BarItemHolder::selectedBar'.
    """
    #  reads the data member bool BarItemHolder::selectedBar
    return self.uglySide.call('ritual_get_13BarItemHolder11selectedBar')

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor BarItemHolder::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this BarItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QColor BarItemHolder::color
    address = self.uglySide.call('ritual_get_13BarItemHolder5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D BarItemHolder::position'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D BarItemHolder::position
    self.uglySide.call(
        'ritual_set_13BarItemHolder8position', self._valueOf(value),
    )

  @rotation.SET
  def _setRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion BarItemHolder::rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('rotation', value, QQuaternion)
    #  writes the data member QQuaternion BarItemHolder::rotation
    self.uglySide.call(
        'ritual_set_13BarItemHolder8rotation', self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D BarItemHolder::scale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D BarItemHolder::scale
    self.uglySide.call(
        'ritual_set_13BarItemHolder5scale', self._valueOf(value),
    )

  @coord.SET
  def _setCoord(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint BarItemHolder::coord'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('coord', value, QPoint)
    #  writes the data member QPoint BarItemHolder::coord
    self.uglySide.call(
        'ritual_set_13BarItemHolder5coord', self._valueOf(value),
    )

  @heightValue.SET
  def _setHeightValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float BarItemHolder::heightValue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('heightValue', value, int, float)
    #  writes the data member float BarItemHolder::heightValue
    self.uglySide.call('ritual_set_13BarItemHolder11heightValue', value)

  @selectedBar.SET
  def _setSelectedBar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BarItemHolder::selectedBar'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectedBar', value, bool)
    #  writes the data member bool BarItemHolder::selectedBar
    self.uglySide.call('ritual_set_13BarItemHolder11selectedBar', value)

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor BarItemHolder::color'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor BarItemHolder::color
    self.uglySide.call(
        'ritual_set_13BarItemHolder5color', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BarItemHolder:
    """
    Gives a new BarItemHolder made by Qt's copy constructor: a C++
    BarItemHolder of its own, which Python owns, holding what this one holds.
    """
    return BarItemHolder(self)

  def __deepcopy__(self, memo: dict) -> BarItemHolder:
    """As '__copy__': C++ copies a BarItemHolder whole."""
    return BarItemHolder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'BarItemHolder::BarItemHolder()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/baritemholder.html#BarItemHolder
    """
    #  BarItemHolder::BarItemHolder()
    self._noteCreation(BarItemHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN13BarItemHolderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BarItemHolder) -> None:
    """
    Notes what was given, for Qt's 'BarItemHolder::BarItemHolder(const
    BarItemHolder &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/baritemholder.html#BarItemHolder

    Parameters
    ----------

    other : BarItemHolder
      Passed on as a value: Qt reads the C++ BarItemHolder, which stays
      Python's own.
    """
    #  BarItemHolder::BarItemHolder(const BarItemHolder &other)
    self._noteCreation(BarItemHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN13BarItemHolderC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<BarItemHolder *>': the list of BarItemHolder, which
#  'QList[BarItemHolder]' gives. It is made here, so that there is one as
#  soon as there can be a BarItemHolder.
QList.createSpecialization(
    BarItemHolder, 'address',
    make='ritual_list_make_BarItemHolder_ptr',
    add='ritual_list_add_BarItemHolder_ptr',
    size='ritual_list_size_BarItemHolder_ptr',
    at='ritual_list_at_BarItemHolder_ptr',
    drop='ritual_list_drop_BarItemHolder_ptr',
)
