"""
Surface3DChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/surface3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Surface3DChangeBitField to be private: it declares the class in a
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


class Surface3DChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Surface3DChangeBitField: a plain Python object
  standing in front of one C++ Surface3DChangeBitField.

  C++ hands a Surface3DChangeBitField around as a copy, so every C++
  Surface3DChangeBitField behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Surface3DChangeBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Surface3DChangeBitField that Python can read are attributes, 5 in all:
  'selectedPointChanged', 'rowsChanged', 'itemChanged',
  'flipHorizontalGridChanged', 'surfaceTextureChanged'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Surface3DChangeBitField::~Surface3DChangeBitField()': the
    destructor: Python removes its C++ Surface3DChangeBitField by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ Surface3DChangeBitField is created at the first use, not by
    'Surface3DChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Surface3DChangeBitField back gives a copy the ritual
    made for Python, in a new cute Surface3DChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Surface3DChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~Surface3DChangeBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Surface3DChangeBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23Surface3DChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Surface3DChangeBitField, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  selectedPointChanged = Field()
  rowsChanged = Field()
  itemChanged = Field()
  flipHorizontalGridChanged = Field()
  surfaceTextureChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectedPointChanged.GET
  def _getSelectedPointChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Surface3DChangeBitField::selectedPointChanged'.
    """
    #  reads the data member bool
    #      Surface3DChangeBitField::selectedPointChanged
    return self.uglySide.call(
        'ritual_get_23Surface3DChangeBitField20selectedPointChanged',
    )

  @rowsChanged.GET
  def _getRowsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Surface3DChangeBitField::rowsChanged'.
    """
    #  reads the data member bool Surface3DChangeBitField::rowsChanged
    return self.uglySide.call(
        'ritual_get_23Surface3DChangeBitField11rowsChanged',
    )

  @itemChanged.GET
  def _getItemChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Surface3DChangeBitField::itemChanged'.
    """
    #  reads the data member bool Surface3DChangeBitField::itemChanged
    return self.uglySide.call(
        'ritual_get_23Surface3DChangeBitField11itemChanged',
    )

  @flipHorizontalGridChanged.GET
  def _getFlipHorizontalGridChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Surface3DChangeBitField::flipHorizontalGridChanged'.
    """
    #  reads the data member bool
    #      Surface3DChangeBitField::flipHorizontalGridChanged
    return self.uglySide.call(
        'ritual_get_23Surface3DChangeBitField25flipHorizontalGridChanged',
    )

  @surfaceTextureChanged.GET
  def _getSurfaceTextureChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Surface3DChangeBitField::surfaceTextureChanged'.
    """
    #  reads the data member bool
    #      Surface3DChangeBitField::surfaceTextureChanged
    return self.uglySide.call(
        'ritual_get_23Surface3DChangeBitField21surfaceTextureChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectedPointChanged.SET
  def _setSelectedPointChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Surface3DChangeBitField::selectedPointChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectedPointChanged', value, bool)
    #  writes the data member bool
    #      Surface3DChangeBitField::selectedPointChanged
    self.uglySide.call(
        'ritual_set_23Surface3DChangeBitField20selectedPointChanged', value,
    )

  @rowsChanged.SET
  def _setRowsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Surface3DChangeBitField::rowsChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rowsChanged', value, bool)
    #  writes the data member bool Surface3DChangeBitField::rowsChanged
    self.uglySide.call(
        'ritual_set_23Surface3DChangeBitField11rowsChanged', value,
    )

  @itemChanged.SET
  def _setItemChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Surface3DChangeBitField::itemChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemChanged', value, bool)
    #  writes the data member bool Surface3DChangeBitField::itemChanged
    self.uglySide.call(
        'ritual_set_23Surface3DChangeBitField11itemChanged', value,
    )

  @flipHorizontalGridChanged.SET
  def _setFlipHorizontalGridChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Surface3DChangeBitField::flipHorizontalGridChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flipHorizontalGridChanged', value, bool)
    #  writes the data member bool
    #      Surface3DChangeBitField::flipHorizontalGridChanged
    self.uglySide.call(
        'ritual_set_23Surface3DChangeBitField25flipHorizontalGridChanged',
        value,
    )

  @surfaceTextureChanged.SET
  def _setSurfaceTextureChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Surface3DChangeBitField::surfaceTextureChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('surfaceTextureChanged', value, bool)
    #  writes the data member bool
    #      Surface3DChangeBitField::surfaceTextureChanged
    self.uglySide.call(
        'ritual_set_23Surface3DChangeBitField21surfaceTextureChanged', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Surface3DChangeBitField:
    """
    Gives a new Surface3DChangeBitField made by Qt's copy constructor: a C++
    Surface3DChangeBitField of its own, which Python owns, holding what this
    one holds.
    """
    return Surface3DChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> Surface3DChangeBitField:
    """As '__copy__': C++ copies a Surface3DChangeBitField whole."""
    return Surface3DChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Surface3DChangeBitField::Surface3DChangeBitField()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dchangebitfield.html
    """
    #  Surface3DChangeBitField::Surface3DChangeBitField()
    self._noteCreation(Surface3DChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23Surface3DChangeBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Surface3DChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'Surface3DChangeBitField::Surface3DChangeBitField(const
    Surface3DChangeBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/surface3dchangebitfield.html

    Parameters
    ----------

    other : Surface3DChangeBitField
      Passed on as a value: Qt reads the C++ Surface3DChangeBitField, which
      stays Python's own.
    """
    #  Surface3DChangeBitField::Surface3DChangeBitField(const
    #      Surface3DChangeBitField &other)
    self._noteCreation(Surface3DChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23Surface3DChangeBitFieldC1ERKS_',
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
