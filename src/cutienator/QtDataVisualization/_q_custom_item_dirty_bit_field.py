"""
QCustomItemDirtyBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3ditem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCustomItemDirtyBitField to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCustomItemDirtyBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCustomItemDirtyBitField: a plain Python object
  standing in front of one C++ QCustomItemDirtyBitField.

  C++ hands a QCustomItemDirtyBitField around as a copy, so every C++
  QCustomItemDirtyBitField behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCustomItemDirtyBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCustomItemDirtyBitField that Python can read are attributes, 7 in all:
  'textureDirty', 'meshDirty', 'positionDirty', 'scalingDirty',
  'rotationDirty', 'visibleDirty', 'shadowCastingDirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCustomItemDirtyBitField::~QCustomItemDirtyBitField()': the
    destructor: Python removes its C++ QCustomItemDirtyBitField by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCustomItemDirtyBitField is created at the first use, not by
    'QCustomItemDirtyBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCustomItemDirtyBitField back gives a copy the ritual
    made for Python, in a new cute QCustomItemDirtyBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustomItemDirtyBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~QCustomItemDirtyBitField()'. Naming it makes this a value class:
  #  Python owns every C++ QCustomItemDirtyBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QCustomItemDirtyBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCustomItemDirtyBitField, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  textureDirty = Field()
  meshDirty = Field()
  positionDirty = Field()
  scalingDirty = Field()
  rotationDirty = Field()
  visibleDirty = Field()
  shadowCastingDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureDirty.GET
  def _getTextureDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::textureDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::textureDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField12textureDirty',
    )

  @meshDirty.GET
  def _getMeshDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::meshDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::meshDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField9meshDirty',
    )

  @positionDirty.GET
  def _getPositionDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::positionDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::positionDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField13positionDirty',
    )

  @scalingDirty.GET
  def _getScalingDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::scalingDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::scalingDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField12scalingDirty',
    )

  @rotationDirty.GET
  def _getRotationDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::rotationDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::rotationDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField13rotationDirty',
    )

  @visibleDirty.GET
  def _getVisibleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomItemDirtyBitField::visibleDirty'.
    """
    #  reads the data member bool QCustomItemDirtyBitField::visibleDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField12visibleDirty',
    )

  @shadowCastingDirty.GET
  def _getShadowCastingDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCustomItemDirtyBitField::shadowCastingDirty'.
    """
    #  reads the data member bool
    #      QCustomItemDirtyBitField::shadowCastingDirty
    return self.uglySide.call(
        'ritual_get_24QCustomItemDirtyBitField18shadowCastingDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureDirty.SET
  def _setTextureDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::textureDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::textureDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField12textureDirty', value,
    )

  @meshDirty.SET
  def _setMeshDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::meshDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('meshDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::meshDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField9meshDirty', value,
    )

  @positionDirty.SET
  def _setPositionDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::positionDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('positionDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::positionDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField13positionDirty', value,
    )

  @scalingDirty.SET
  def _setScalingDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::scalingDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scalingDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::scalingDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField12scalingDirty', value,
    )

  @rotationDirty.SET
  def _setRotationDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::rotationDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rotationDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::rotationDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField13rotationDirty', value,
    )

  @visibleDirty.SET
  def _setVisibleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomItemDirtyBitField::visibleDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visibleDirty', value, bool)
    #  writes the data member bool QCustomItemDirtyBitField::visibleDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField12visibleDirty', value,
    )

  @shadowCastingDirty.SET
  def _setShadowCastingDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustomItemDirtyBitField::shadowCastingDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shadowCastingDirty', value, bool)
    #  writes the data member bool
    #      QCustomItemDirtyBitField::shadowCastingDirty
    self.uglySide.call(
        'ritual_set_24QCustomItemDirtyBitField18shadowCastingDirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCustomItemDirtyBitField:
    """
    Gives a new QCustomItemDirtyBitField made by Qt's copy constructor: a C++
    QCustomItemDirtyBitField of its own, which Python owns, holding what this
    one holds.
    """
    return QCustomItemDirtyBitField(self)

  def __deepcopy__(self, memo: dict) -> QCustomItemDirtyBitField:
    """As '__copy__': C++ copies a QCustomItemDirtyBitField whole."""
    return QCustomItemDirtyBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCustomItemDirtyBitField::QCustomItemDirtyBitField()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustomitemdirtybitfield.html
    """
    #  QCustomItemDirtyBitField::QCustomItemDirtyBitField()
    self._noteCreation(QCustomItemDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN24QCustomItemDirtyBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCustomItemDirtyBitField) -> None:
    """
    Notes what was given, for Qt's
    'QCustomItemDirtyBitField::QCustomItemDirtyBitField(const
    QCustomItemDirtyBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustomitemdirtybitfield.html

    Parameters
    ----------

    other : QCustomItemDirtyBitField
      Passed on as a value: Qt reads the C++ QCustomItemDirtyBitField, which
      stays Python's own.
    """
    #  QCustomItemDirtyBitField::QCustomItemDirtyBitField(const
    #      QCustomItemDirtyBitField &other)
    self._noteCreation(QCustomItemDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN24QCustomItemDirtyBitFieldC1ERKS_',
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
