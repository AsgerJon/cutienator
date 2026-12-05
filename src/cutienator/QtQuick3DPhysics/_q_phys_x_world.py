"""
QPhysXWorld binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysxworld_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPhysXWorld to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QPhysXWorld(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPhysXWorld: a plain Python object standing in front
  of one C++ QPhysXWorld.

  C++ hands a QPhysXWorld around as a copy, so every C++ QPhysXWorld behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPhysXWorld yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QPhysXWorld that Python can read
  are attributes, 4 in all: 'controllerManager', 'callback', 'scene',
  'isRunning'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPhysXWorld::~QPhysXWorld()': the destructor: Python removes its
    C++ QPhysXWorld by it, and has no other use for it.
  - Qt's 'writes the data member physx::PxControllerManager *
    QPhysXWorld::controllerManager': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member SimulationEventCallback *
    QPhysXWorld::callback': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member physx::PxScene * QPhysXWorld::scene': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPhysXWorld is created at the first use, not by
    'QPhysXWorld(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPhysXWorld back gives a copy the ritual made for
    Python, in a new cute QPhysXWorld.
  - Each name of Qt's QPhysXWorld that has no cute function yet,
    'createScene', 'createWorld', 'deleteWorld', holds a function that raises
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
  __qt_class__ = 'QPhysXWorld'

  #  Qt's '~QPhysXWorld()'. Naming it makes this a value class: Python owns
  #  every C++ QPhysXWorld behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPhysXWorldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPhysXWorld, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  controllerManager = Field()
  callback = Field()
  scene = Field()
  isRunning = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @controllerManager.GET
  def _getControllerManager(self) -> Optional[int]:
    """
    Reads Qt's data member 'physx::PxControllerManager *
    QPhysXWorld::controllerManager'.
    """
    #  reads the data member physx::PxControllerManager *
    #      QPhysXWorld::controllerManager
    return self.uglySide.call('ritual_get_11QPhysXWorld17controllerManager')

  @callback.GET
  def _getCallback(self) -> Optional[int]:
    """
    Reads Qt's data member 'SimulationEventCallback * QPhysXWorld::callback'.
    """
    #  reads the data member SimulationEventCallback * QPhysXWorld::callback
    return self.uglySide.call('ritual_get_11QPhysXWorld8callback')

  @scene.GET
  def _getScene(self) -> Optional[int]:
    """
    Reads Qt's data member 'physx::PxScene * QPhysXWorld::scene'.
    """
    #  reads the data member physx::PxScene * QPhysXWorld::scene
    return self.uglySide.call('ritual_get_11QPhysXWorld5scene')

  @isRunning.GET
  def _getIsRunning(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysXWorld::isRunning'.
    """
    #  reads the data member bool QPhysXWorld::isRunning
    return self.uglySide.call('ritual_get_11QPhysXWorld9isRunning')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isRunning.SET
  def _setIsRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysXWorld::isRunning'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isRunning', value, bool)
    #  writes the data member bool QPhysXWorld::isRunning
    self.uglySide.call('ritual_set_11QPhysXWorld9isRunning', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPhysXWorld:
    """
    Gives a new QPhysXWorld made by Qt's copy constructor: a C++ QPhysXWorld
    of its own, which Python owns, holding what this one holds.
    """
    return QPhysXWorld(self)

  def __deepcopy__(self, memo: dict) -> QPhysXWorld:
    """As '__copy__': C++ copies a QPhysXWorld whole."""
    return QPhysXWorld(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPhysXWorld::QPhysXWorld()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qphysxworld.html#QPhysXWorld
    """
    #  QPhysXWorld::QPhysXWorld()
    self._noteCreation(QPhysXWorld, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN11QPhysXWorldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPhysXWorld) -> None:
    """
    Notes what was given, for Qt's 'QPhysXWorld::QPhysXWorld(const
    QPhysXWorld &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qphysxworld.html#QPhysXWorld

    Parameters
    ----------

    other : QPhysXWorld
      Passed on as a value: Qt reads the C++ QPhysXWorld, which stays
      Python's own.
    """
    #  QPhysXWorld::QPhysXWorld(const QPhysXWorld &other)
    self._noteCreation(QPhysXWorld, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN11QPhysXWorldC1ERKS_',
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

  @staticmethod
  def createScene(*__, **_) -> Never:
    """
    Qt's 'void QPhysXWorld::createScene(float typicalLength, float
    typicalSpeed, const QVector3D &gravity, bool enableCCD, QPhysicsWorld
    *physicsWorld, unsigned int numThreads)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'scale'; did you mean 'scalb'?.
    """
    raise NotImplementedError(
        "'QPhysXWorld.createScene' has no cute function yet. Qt's 'void "
        "QPhysXWorld::createScene(float typicalLength, float typicalSpeed, "
        "const QVector3D &gravity, bool enableCCD, QPhysicsWorld "
        "*physicsWorld, unsigned int numThreads)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'scale'; did you mean "
        "'scalb'?.")

  @staticmethod
  def createWorld(*__, **_) -> Never:
    """
    Qt's 'void QPhysXWorld::createWorld()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'StaticPhysXObjects'.
    """
    raise NotImplementedError(
        "'QPhysXWorld.createWorld' has no cute function yet. Qt's 'void "
        "QPhysXWorld::createWorld()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'StaticPhysXObjects'.")

  @staticmethod
  def deleteWorld(*__, **_) -> Never:
    """
    Qt's 'void QPhysXWorld::deleteWorld()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'StaticPhysXObjects'.
    """
    raise NotImplementedError(
        "'QPhysXWorld.deleteWorld' has no cute function yet. Qt's 'void "
        "QPhysXWorld::deleteWorld()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'StaticPhysXObjects'.")
