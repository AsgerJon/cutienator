"""
QSSGRuntimeObjectNameKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRuntimeObjectNameKey to be private: it declares the class in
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


class QSSGRuntimeObjectNameKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRuntimeObjectNameKey: a plain Python object
  standing in front of one C++ QSSGRuntimeObjectNameKey.

  C++ hands a QSSGRuntimeObjectNameKey around as a copy, so every C++
  QSSGRuntimeObjectNameKey behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRuntimeObjectNameKey that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRuntimeObjectNameKey that Python can read are attributes, 2 in all:
  'name', 'path'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRuntimeObjectNameKey::~QSSGRuntimeObjectNameKey()': the
    destructor: Python removes its C++ QSSGRuntimeObjectNameKey by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRuntimeObjectNameKey is created at the first use, not by
    'QSSGRuntimeObjectNameKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRuntimeObjectNameKey back gives a copy the ritual
    made for Python, in a new cute QSSGRuntimeObjectNameKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRuntimeObjectNameKey'

  #  Qt's '~QSSGRuntimeObjectNameKey()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRuntimeObjectNameKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGRuntimeObjectNameKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRuntimeObjectNameKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  path = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRuntimeObjectNameKey::name'.
    """
    #  reads the data member QString QSSGRuntimeObjectNameKey::name
    return self.uglySide.call('ritual_get_24QSSGRuntimeObjectNameKey4name')

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRuntimeObjectNameKey::path'.
    """
    #  reads the data member QString QSSGRuntimeObjectNameKey::path
    return self.uglySide.call('ritual_get_24QSSGRuntimeObjectNameKey4path')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRuntimeObjectNameKey::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSSGRuntimeObjectNameKey::name
    self.uglySide.call('ritual_set_24QSSGRuntimeObjectNameKey4name', value)

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRuntimeObjectNameKey::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString QSSGRuntimeObjectNameKey::path
    self.uglySide.call('ritual_set_24QSSGRuntimeObjectNameKey4path', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRuntimeObjectNameKey:
    """
    Gives a new QSSGRuntimeObjectNameKey made by Qt's copy constructor: a C++
    QSSGRuntimeObjectNameKey of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRuntimeObjectNameKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGRuntimeObjectNameKey:
    """As '__copy__': C++ copies a QSSGRuntimeObjectNameKey whole."""
    return QSSGRuntimeObjectNameKey(self)

  @overload(THIS)
  def __eq__(self, rhs: QSSGRuntimeObjectNameKey) -> bool:
    """
    Calls Qt's 'bool operator==(const QSSGRuntimeObjectNameKey &lhs, const
    QSSGRuntimeObjectNameKey &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgruntimeobjectnamekey.html#operator==

    Parameters
    ----------

    rhs : QSSGRuntimeObjectNameKey
      Passed on as a value: Qt reads the C++ QSSGRuntimeObjectNameKey, which
      stays Python's own.
    """
    #  bool operator==(const QSSGRuntimeObjectNameKey &lhs, const
    #      QSSGRuntimeObjectNameKey &rhs)
    return Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZeqRK24QSSGRuntimeObjectNameKeyS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgruntimeobjectnamekey.html
    """
    #  QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey()
    self._noteCreation(QSSGRuntimeObjectNameKey, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN24QSSGRuntimeObjectNameKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRuntimeObjectNameKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey(const
    QSSGRuntimeObjectNameKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgruntimeobjectnamekey.html

    Parameters
    ----------

    other : QSSGRuntimeObjectNameKey
      Passed on as a value: Qt reads the C++ QSSGRuntimeObjectNameKey, which
      stays Python's own.
    """
    #  QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey(const
    #      QSSGRuntimeObjectNameKey &other)
    self._noteCreation(QSSGRuntimeObjectNameKey, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN24QSSGRuntimeObjectNameKeyC1ERKS_',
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
