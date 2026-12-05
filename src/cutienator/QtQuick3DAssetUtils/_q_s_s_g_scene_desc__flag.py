"""
QSSGSceneDesc::Flag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Flag to be private: it declares the class in a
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


class Flag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::Flag: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Flag.

  C++ hands a QSSGSceneDesc::Flag around as a copy, so every C++
  QSSGSceneDesc::Flag behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Flag yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGSceneDesc::Flag that
  Python can read are attributes, 2 in all: 'me', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Flag::~Flag()': the destructor: Python removes its
    C++ QSSGSceneDesc::Flag by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Flag is created at the first use, not by
    'QSSGSceneDesc::Flag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Flag back gives a copy the ritual made
    for Python, in a new cute QSSGSceneDesc::Flag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Flag'

  #  Qt's '~QSSGSceneDesc::Flag()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Flag behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc4FlagD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Flag, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  me = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @me.GET
  def _getMe(self) -> QMetaEnum:
    """
    Reads Qt's data member 'QMetaEnum QSSGSceneDesc::Flag::me' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGSceneDesc::Flag. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaEnum QSSGSceneDesc::Flag::me
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc4Flag2me')
    from ..QtCore import QMetaEnum
    return QMetaEnum._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int QSSGSceneDesc::Flag::value'.
    """
    #  reads the data member int QSSGSceneDesc::Flag::value
    return self.uglySide.call('ritual_get_13QSSGSceneDesc4Flag5value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @me.SET
  def _setMe(self, value: QMetaEnum) -> None:
    """
    Writes Qt's data member 'QMetaEnum QSSGSceneDesc::Flag::me'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaEnum
    if not isinstance(value, QMetaEnum):
      raise TypeException('me', value, QMetaEnum)
    #  writes the data member QMetaEnum QSSGSceneDesc::Flag::me
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Flag2me', self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGSceneDesc::Flag::value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int QSSGSceneDesc::Flag::value
    self.uglySide.call('ritual_set_13QSSGSceneDesc4Flag5value', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Flag:
    """
    Gives a new QSSGSceneDesc::Flag made by Qt's copy constructor: a C++
    QSSGSceneDesc::Flag of its own, which Python owns, holding what this one
    holds.
    """
    return Flag(self)

  def __deepcopy__(self, memo: dict) -> Flag:
    """As '__copy__': C++ copies a QSSGSceneDesc::Flag whole."""
    return Flag(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Flag::Flag()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-flag.html#Flag
    """
    #  QSSGSceneDesc::Flag::Flag()
    self._noteCreation(Flag, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc4FlagC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Flag) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Flag::Flag(const
    QSSGSceneDesc::Flag &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-flag.html#Flag

    Parameters
    ----------

    other : Flag
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Flag, which stays
      Python's own.
    """
    #  QSSGSceneDesc::Flag::Flag(const QSSGSceneDesc::Flag &other)
    self._noteCreation(Flag, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc4FlagC1ERKS0_',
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
