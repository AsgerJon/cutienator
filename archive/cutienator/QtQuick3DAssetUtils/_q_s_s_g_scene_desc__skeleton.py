"""
QSSGSceneDesc::Skeleton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Skeleton to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSSGSceneDesc


class Skeleton(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Skeleton: a plain Python object
  standing in front of one C++ QSSGSceneDesc::Skeleton.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's
  QSSGSceneDesc::Skeleton is built on Qt's QSSGSceneDesc::Node, and has
  everything that class has.

  C++ hands a QSSGSceneDesc::Skeleton around as a copy, so every C++
  QSSGSceneDesc::Skeleton behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Skeleton yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::Skeleton that Python can read are attributes, 1 in all:
  'maxIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Skeleton::~Skeleton()': the destructor: Python
    removes its C++ QSSGSceneDesc::Skeleton by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Skeleton is created at the first use, not by
    'QSSGSceneDesc::Skeleton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Skeleton back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Skeleton.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Skeleton'

  #  Qt's '~QSSGSceneDesc::Skeleton()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Skeleton behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc8SkeletonD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Skeleton, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  maxIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxIndex.GET
  def _getMaxIndex(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGSceneDesc::Skeleton::maxIndex'.
    """
    #  reads the data member size_t QSSGSceneDesc::Skeleton::maxIndex
    return self.uglySide.call('ritual_get_13QSSGSceneDesc8Skeleton8maxIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxIndex.SET
  def _setMaxIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGSceneDesc::Skeleton::maxIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxIndex', value, int)
    #  writes the data member size_t QSSGSceneDesc::Skeleton::maxIndex
    self.uglySide.call('ritual_set_13QSSGSceneDesc8Skeleton8maxIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Skeleton:
    """
    Gives a new QSSGSceneDesc::Skeleton made by Qt's copy constructor: a C++
    QSSGSceneDesc::Skeleton of its own, which Python owns, holding what this
    one holds.
    """
    return Skeleton(self)

  def __deepcopy__(self, memo: dict) -> Skeleton:
    """As '__copy__': C++ copies a QSSGSceneDesc::Skeleton whole."""
    return Skeleton(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Skeleton::Skeleton()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-skeleton.html#Skeleton
    """
    #  QSSGSceneDesc::Skeleton::Skeleton()
    self._noteCreation(Skeleton, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8SkeletonC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Skeleton) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Skeleton::Skeleton(const
    QSSGSceneDesc::Skeleton &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-skeleton.html#Skeleton

    Parameters
    ----------

    other : Skeleton
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Skeleton, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Skeleton::Skeleton(const QSSGSceneDesc::Skeleton
    #      &other)
    self._noteCreation(Skeleton, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8SkeletonC1ERKS0_',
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
