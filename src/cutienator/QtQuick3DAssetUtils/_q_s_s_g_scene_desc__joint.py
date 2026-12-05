"""
QSSGSceneDesc::Joint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Joint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSSGSceneDesc


class Joint(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Joint: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Joint.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's QSSGSceneDesc::Joint
  is built on Qt's QSSGSceneDesc::Node, and has everything that class has.

  C++ hands a QSSGSceneDesc::Joint around as a copy, so every C++
  QSSGSceneDesc::Joint behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Joint yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Joint::~Joint()': the destructor: Python removes its
    C++ QSSGSceneDesc::Joint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Joint is created at the first use, not by
    'QSSGSceneDesc::Joint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Joint back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Joint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Joint'

  #  Qt's '~QSSGSceneDesc::Joint()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Joint behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc5JointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Joint:
    """
    Gives a new QSSGSceneDesc::Joint made by Qt's copy constructor: a C++
    QSSGSceneDesc::Joint of its own, which Python owns, holding what this one
    holds.
    """
    return Joint(self)

  def __deepcopy__(self, memo: dict) -> Joint:
    """As '__copy__': C++ copies a QSSGSceneDesc::Joint whole."""
    return Joint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Joint::Joint()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-joint.html#Joint
    """
    #  QSSGSceneDesc::Joint::Joint()
    self._noteCreation(Joint, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc5JointC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Joint) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Joint::Joint(const
    QSSGSceneDesc::Joint &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-joint.html#Joint

    Parameters
    ----------

    other : Joint
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Joint, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Joint::Joint(const QSSGSceneDesc::Joint &other)
    self._noteCreation(Joint, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc5JointC1ERKS0_',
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
