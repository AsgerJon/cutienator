"""
QPhysicsCommandApplyImpulse binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPhysicsCommandApplyImpulse to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QPhysicsCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QPhysicsCommandApplyImpulse(QPhysicsCommand):
  """
  The cute side of Qt's QPhysicsCommandApplyImpulse: a plain Python object
  standing in front of one C++ QPhysicsCommandApplyImpulse.

  It is built on the cute 'QPhysicsCommand', as Qt's
  QPhysicsCommandApplyImpulse is built on Qt's QPhysicsCommand, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QPhysicsCommandApplyImpulse yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QPhysicsCommandApplyImpulse that Python can read
  are attributes, 2 in all: 'impulse', 'position'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPhysicsCommandApplyImpulse::~QPhysicsCommandApplyImpulse()': the
    destructor: Python never removes a C++ QPhysicsCommandApplyImpulse.
  - Qt's 'void QPhysicsCommandApplyImpulse::execute(const QDynamicRigidBody
    &rigidBody, physx::PxRigidBody &body)': names 'physx::PxRigidBody', which
    has no cute class yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 leans on 'QPhysicsCommandApplyImpulse.

  What to expect
  --------------

  - The C++ QPhysicsCommandApplyImpulse is created at the first use, not by
    'QPhysicsCommandApplyImpulse(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPhysicsCommandApplyImpulse.
  - Each name of Qt's QPhysicsCommandApplyImpulse that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPhysicsCommandApplyImpulse'

  #  A C++ QPhysicsCommandApplyImpulse Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPhysicsCommandApplyImpulse'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPhysicsCommandApplyImpulse, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  impulse = Field()
  position = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @impulse.GET
  def _getImpulse(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QPhysicsCommandApplyImpulse::impulse'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsCommandApplyImpulse. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QPhysicsCommandApplyImpulse::impulse
    address = self.uglySide.call(
        'ritual_get_27QPhysicsCommandApplyImpulse7impulse',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QPhysicsCommandApplyImpulse::position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsCommandApplyImpulse. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QPhysicsCommandApplyImpulse::position
    address = self.uglySide.call(
        'ritual_get_27QPhysicsCommandApplyImpulse8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @impulse.SET
  def _setImpulse(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QPhysicsCommandApplyImpulse::impulse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('impulse', value, QVector3D)
    #  writes the data member QVector3D QPhysicsCommandApplyImpulse::impulse
    self.uglySide.call(
        'ritual_set_27QPhysicsCommandApplyImpulse7impulse',
        self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QPhysicsCommandApplyImpulse::position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QPhysicsCommandApplyImpulse::position
    self.uglySide.call(
        'ritual_set_27QPhysicsCommandApplyImpulse8position',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QPhysicsCommandApplyImpulse::QPhysicsCommandApplyImpulse(const
    QVector3D &inImpulse, const QVector3D &inPosition)': leans on
    'QPhysicsCommandApplyImpulse::execute(QDynamicRigidBody const&,
    physx::PxRigidBody&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPhysicsCommandApplyImpulse.__init__' has no cute function yet. "
        "Qt's "
        "'QPhysicsCommandApplyImpulse::QPhysicsCommandApplyImpulse(const "
        "QVector3D &inImpulse, const QVector3D &inPosition)': leans on "
        "'QPhysicsCommandApplyImpulse::execute(QDynamicRigidBody const&, "
        "physx::PxRigidBody&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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
