"""
QPhysicsCommandSetLinearVelocity binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicscommands_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPhysicsCommandSetLinearVelocity to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QPhysicsCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QPhysicsCommandSetLinearVelocity(QPhysicsCommand):
  """
  The cute side of Qt's QPhysicsCommandSetLinearVelocity: a plain Python
  object standing in front of one C++ QPhysicsCommandSetLinearVelocity.

  It is built on the cute 'QPhysicsCommand', as Qt's
  QPhysicsCommandSetLinearVelocity is built on Qt's QPhysicsCommand, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QPhysicsCommandSetLinearVelocity yet. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QPhysicsCommandSetLinearVelocity that Python
  can read are attributes, 1 in all: 'linearVelocity'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QPhysicsCommandSetLinearVelocity::~QPhysicsCommandSetLinearVelocity()':
    the destructor: Python never removes a C++
    QPhysicsCommandSetLinearVelocity.
  - Qt's 'void QPhysicsCommandSetLinearVelocity::execute(const
    QDynamicRigidBody &rigidBody, physx::PxRigidBody &body)': names
    'physx::PxRigidBody', which has no cute class yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 leans on
  'QPhysicsCommandSetLinearVelocity.

  What to expect
  --------------

  - The C++ QPhysicsCommandSetLinearVelocity is created at the first use, not
    by 'QPhysicsCommandSetLinearVelocity(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPhysicsCommandSetLinearVelocity.
  - Each name of Qt's QPhysicsCommandSetLinearVelocity that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPhysicsCommandSetLinearVelocity'

  #  A C++ QPhysicsCommandSetLinearVelocity Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPhysicsCommandSetLinearVelocity'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPhysicsCommandSetLinearVelocity, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  linearVelocity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @linearVelocity.GET
  def _getLinearVelocity(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QPhysicsCommandSetLinearVelocity::linearVelocity' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPhysicsCommandSetLinearVelocity. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QPhysicsCommandSetLinearVelocity::linearVelocity
    address = self.uglySide.call(
        'ritual_get_32QPhysicsCommandSetLinearVelocity14linearVelocity',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @linearVelocity.SET
  def _setLinearVelocity(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QPhysicsCommandSetLinearVelocity::linearVelocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('linearVelocity', value, QVector3D)
    #  writes the data member QVector3D
    #      QPhysicsCommandSetLinearVelocity::linearVelocity
    self.uglySide.call(
        'ritual_set_32QPhysicsCommandSetLinearVelocity14linearVelocity',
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
    Qt's
    'QPhysicsCommandSetLinearVelocity::QPhysicsCommandSetLinearVelocity(const
    QVector3D &inLinearVelocity)': leans on
    'QPhysicsCommandSetLinearVelocity::execute(QDynamicRigidBody const&,
    physx::PxRigidBody&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPhysicsCommandSetLinearVelocity.__init__' has no cute function "
        "yet. Qt's "
        "'QPhysicsCommandSetLinearVelocity::QPhysicsCommandSetLinearVelocity"
        "(const QVector3D &inLinearVelocity)': leans on "
        "'QPhysicsCommandSetLinearVelocity::execute(QDynamicRigidBody "
        "const&, physx::PxRigidBody&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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
