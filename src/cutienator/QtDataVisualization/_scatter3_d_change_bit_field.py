"""
Scatter3DChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatter3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Scatter3DChangeBitField to be private: it declares the class in a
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


class Scatter3DChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Scatter3DChangeBitField: a plain Python object
  standing in front of one C++ Scatter3DChangeBitField.

  C++ hands a Scatter3DChangeBitField around as a copy, so every C++
  Scatter3DChangeBitField behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Scatter3DChangeBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Scatter3DChangeBitField that Python can read are attributes, 2 in all:
  'selectedItemChanged', 'itemChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Scatter3DChangeBitField::~Scatter3DChangeBitField()': the
    destructor: Python removes its C++ Scatter3DChangeBitField by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ Scatter3DChangeBitField is created at the first use, not by
    'Scatter3DChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Scatter3DChangeBitField back gives a copy the ritual
    made for Python, in a new cute Scatter3DChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Scatter3DChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~Scatter3DChangeBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Scatter3DChangeBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23Scatter3DChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Scatter3DChangeBitField, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  selectedItemChanged = Field()
  itemChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectedItemChanged.GET
  def _getSelectedItemChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Scatter3DChangeBitField::selectedItemChanged'.
    """
    #  reads the data member bool
    #      Scatter3DChangeBitField::selectedItemChanged
    return self.uglySide.call(
        'ritual_get_23Scatter3DChangeBitField19selectedItemChanged',
    )

  @itemChanged.GET
  def _getItemChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Scatter3DChangeBitField::itemChanged'.
    """
    #  reads the data member bool Scatter3DChangeBitField::itemChanged
    return self.uglySide.call(
        'ritual_get_23Scatter3DChangeBitField11itemChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @selectedItemChanged.SET
  def _setSelectedItemChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Scatter3DChangeBitField::selectedItemChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectedItemChanged', value, bool)
    #  writes the data member bool
    #      Scatter3DChangeBitField::selectedItemChanged
    self.uglySide.call(
        'ritual_set_23Scatter3DChangeBitField19selectedItemChanged', value,
    )

  @itemChanged.SET
  def _setItemChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Scatter3DChangeBitField::itemChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemChanged', value, bool)
    #  writes the data member bool Scatter3DChangeBitField::itemChanged
    self.uglySide.call(
        'ritual_set_23Scatter3DChangeBitField11itemChanged', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Scatter3DChangeBitField:
    """
    Gives a new Scatter3DChangeBitField made by Qt's copy constructor: a C++
    Scatter3DChangeBitField of its own, which Python owns, holding what this
    one holds.
    """
    return Scatter3DChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> Scatter3DChangeBitField:
    """As '__copy__': C++ copies a Scatter3DChangeBitField whole."""
    return Scatter3DChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Scatter3DChangeBitField::Scatter3DChangeBitField()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dchangebitfield.html
    """
    #  Scatter3DChangeBitField::Scatter3DChangeBitField()
    self._noteCreation(Scatter3DChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23Scatter3DChangeBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Scatter3DChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'Scatter3DChangeBitField::Scatter3DChangeBitField(const
    Scatter3DChangeBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3dchangebitfield.html

    Parameters
    ----------

    other : Scatter3DChangeBitField
      Passed on as a value: Qt reads the C++ Scatter3DChangeBitField, which
      stays Python's own.
    """
    #  Scatter3DChangeBitField::Scatter3DChangeBitField(const
    #      Scatter3DChangeBitField &other)
    self._noteCreation(Scatter3DChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23Scatter3DChangeBitFieldC1ERKS_',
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
