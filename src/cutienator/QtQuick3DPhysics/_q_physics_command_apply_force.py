"""
QPhysicsCommandApplyForce binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPhysicsCommandApplyForce to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QPhysicsCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QPhysicsCommandApplyForce(QPhysicsCommand):
  """
  The cute side of Qt's QPhysicsCommandApplyForce: a plain Python object
  standing in front of one C++ QPhysicsCommandApplyForce.

  It is built on the cute 'QPhysicsCommand', as Qt's
  QPhysicsCommandApplyForce is built on Qt's QPhysicsCommand, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QPhysicsCommandApplyForce yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QPhysicsCommandApplyForce that Python can read are
  attributes, 2 in all: 'force', 'position'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPhysicsCommandApplyForce::~QPhysicsCommandApplyForce()': the
    destructor: Python never removes a C++ QPhysicsCommandApplyForce.
  - Qt's 'void QPhysicsCommandApplyForce::execute(const QDynamicRigidBody
    &rigidBody, physx::PxRigidBody &body)': names 'physx::PxRigidBody', which
    has no cute class yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 leans on 'QPhysicsCommandApplyForce.

  What to expect
  --------------

  - The C++ QPhysicsCommandApplyForce is created at the first use, not by
    'QPhysicsCommandApplyForce(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPhysicsCommandApplyForce.
  - Each name of Qt's QPhysicsCommandApplyForce that has no cute function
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
  __qt_class__ = 'QPhysicsCommandApplyForce'

  #  A C++ QPhysicsCommandApplyForce Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPhysicsCommandApplyForce'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPhysicsCommandApplyForce, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  force = Field()
  position = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @force.GET
  def _getForce(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QPhysicsCommandApplyForce::force' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsCommandApplyForce. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QPhysicsCommandApplyForce::force
    address = self.uglySide.call(
        'ritual_get_25QPhysicsCommandApplyForce5force',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QPhysicsCommandApplyForce::position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsCommandApplyForce. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QPhysicsCommandApplyForce::position
    address = self.uglySide.call(
        'ritual_get_25QPhysicsCommandApplyForce8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @force.SET
  def _setForce(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QPhysicsCommandApplyForce::force'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('force', value, QVector3D)
    #  writes the data member QVector3D QPhysicsCommandApplyForce::force
    self.uglySide.call(
        'ritual_set_25QPhysicsCommandApplyForce5force', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QPhysicsCommandApplyForce::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QPhysicsCommandApplyForce::position
    self.uglySide.call(
        'ritual_set_25QPhysicsCommandApplyForce8position',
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
    Qt's 'QPhysicsCommandApplyForce::QPhysicsCommandApplyForce(const
    QVector3D &inForce, const QVector3D &inPosition)': leans on
    'QPhysicsCommandApplyForce::execute(QDynamicRigidBody const&,
    physx::PxRigidBody&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPhysicsCommandApplyForce.__init__' has no cute function yet. "
        "Qt's 'QPhysicsCommandApplyForce::QPhysicsCommandApplyForce(const "
        "QVector3D &inForce, const QVector3D &inPosition)': leans on "
        "'QPhysicsCommandApplyForce::execute(QDynamicRigidBody const&, "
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
