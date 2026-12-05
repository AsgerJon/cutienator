"""
QQuick3DTextureInternalChange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DTextureInternalChange to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQuick3DTextureInternalChange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DTextureInternalChange: a plain Python object
  standing in front of one C++ QQuick3DTextureInternalChange.

  C++ hands a QQuick3DTextureInternalChange around as a copy, so every C++
  QQuick3DTextureInternalChange behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuick3DTextureInternalChange yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuick3DTextureInternalChange that Python can read are attributes, 1 in
  all: 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DTextureInternalChange::~QQuick3DTextureInternalChange()':
    the destructor: Python removes its C++ QQuick3DTextureInternalChange by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DTextureInternalChange is created at the first use, not by
    'QQuick3DTextureInternalChange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DTextureInternalChange back gives a copy the
    ritual made for Python, in a new cute QQuick3DTextureInternalChange.
  """

  #  The enums Qt writes inside QQuick3DTextureInternalChange, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QQuick3DTextureInternalChange::Type' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    BackendNode = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DTextureInternalChange'

  #  Qt's '~QQuick3DTextureInternalChange()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DTextureInternalChange behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQuick3DTextureInternalChangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DTextureInternalChange, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QQuick3DTextureInternalChange::Type
    QQuick3DTextureInternalChange::type'.
    """
    #  reads the data member Type QQuick3DTextureInternalChange::type
    return QQuick3DTextureInternalChange.Type(self.uglySide.call(
        'ritual_get_29QQuick3DTextureInternalChange4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQuick3DTextureInternalChange::Type
    QQuick3DTextureInternalChange::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTextureInternalChange.Type):
      raise TypeException('type', value, QQuick3DTextureInternalChange.Type)
    #  writes the data member Type QQuick3DTextureInternalChange::type
    self.uglySide.call(
        'ritual_set_29QQuick3DTextureInternalChange4type', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DTextureInternalChange:
    """
    Gives a new QQuick3DTextureInternalChange made by Qt's copy constructor:
    a C++ QQuick3DTextureInternalChange of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DTextureInternalChange(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DTextureInternalChange:
    """As '__copy__': C++ copies a QQuick3DTextureInternalChange whole."""
    return QQuick3DTextureInternalChange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DTextureInternalChange::QQuick3DTextureInternalChange()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtextureinternalchange.html
    """
    #  QQuick3DTextureInternalChange::QQuick3DTextureInternalChange()
    self._noteCreation(
        QQuick3DTextureInternalChange, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DTextureInternalChangeC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DTextureInternalChange) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DTextureInternalChange::QQuick3DTextureInternalChange(const
    QQuick3DTextureInternalChange &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtextureinternalchange.html

    Parameters
    ----------

    other : QQuick3DTextureInternalChange
      Passed on as a value: Qt reads the C++ QQuick3DTextureInternalChange,
      which stays Python's own.
    """
    #  QQuick3DTextureInternalChange::QQuick3DTextureInternalChange(const
    #      QQuick3DTextureInternalChange &other)
    self._noteCreation(
        QQuick3DTextureInternalChange, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DTextureInternalChangeC1ERKS_',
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
