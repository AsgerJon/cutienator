"""
QPhysicsWorld binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPhysicsWorld to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D
  from ..QtQuick3D import QQuick3DNode
  from . import QAbstractPhysicsNode, QPhysicsJoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractPhysicsNode = WAIT['QAbstractPhysicsNode']
  QPhysicsJoint = WAIT['QPhysicsJoint']
  QQuick3DNode = WAIT['QQuick3DNode']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPhysicsWorld(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QPhysicsWorld: a plain Python object standing in
  front of one C++ QPhysicsWorld.

  It is built on the cute 'QObject', as Qt's QPhysicsWorld is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QPhysicsWorld is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPhysicsWorld that has a ritual and that Python can
  call so far, 72 names in all: 'metaObject', 'tr', 'classBegin',
  'componentComplete', 'gravity', 'running', 'forceDebugDraw', 'enableCCD',
  'typicalLength', 'typicalSpeed', 'defaultDensity', 'minimumTimestep',
  'maximumTimestep', 'isNodeRemoved', 'getWorld', 'registerNode',
  'deregisterNode', 'registerJoint', 'deregisterJoint', 'registerContact',
  'viewport', 'setHasIndividualDebugDraw', 'controllerManager', 'scene',
  'numThreads', 'reportKinematicKinematicCollisions',
  'setReportKinematicKinematicCollisions', 'reportStaticKinematicCollisions',
  'setReportStaticKinematicCollisions', 'cleanupRemovedJoints', 'setGravity',
  'setRunning', 'setForceDebugDraw', 'setEnableCCD', 'setTypicalLength',
  'setTypicalSpeed', 'setDefaultDensity', 'setViewport',
  'setMinimumTimestep', 'setMaximumTimestep', 'setScene', 'setNumThreads',
  'gravityChanged', 'runningChanged', 'enableCCDChanged',
  'forceDebugDrawChanged', 'typicalLengthChanged', 'typicalSpeedChanged',
  'defaultDensityChanged', 'viewportChanged', 'minimumTimestepChanged',
  'maximumTimestepChanged', 'frameDone', 'sceneChanged', 'numThreadsChanged',
  'reportKinematicKinematicCollisionsChanged',
  'reportStaticKinematicCollisionsChanged', 'simulateFrame', 'frameFinished',
  'frameFinishedDesignStudio', 'initPhysics', 'cleanupRemovedNodes',
  'updateDebugDraw', 'updateDebugDrawDesignStudio', 'setupDebugMaterials',
  'disableDebugDraw', 'matchOrphanNodes', 'matchOrphanJoints',
  'findPhysicsNodes', 'emitContactCallbacks', 'getPhysics', 'getCooking'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPhysicsWorld that Python can read are attributes, 28 in all: 'm_joints',
  'm_newPhysicsNodes', 'm_removedPhysicsNodes', 'm_registeredContacts',
  'm_gravity', 'm_typicalLength', 'm_typicalSpeed', 'm_defaultDensity',
  'm_minTimestep', 'm_maxTimestep', 'm_running', 'm_forceDebugDraw',
  'm_hasIndividualDebugDraw', 'm_physicsInitialized', 'm_enableCCD',
  'm_physx', 'm_viewport', 'm_debugMaterials', 'm_frameAnimator', 'm_scene',
  'm_inDesignStudio', 'm_numThreads', 'm_reportKinematicKinematicCollisions',
  'm_reportStaticKinematicCollisions', 'm_timer', 'm_currTimeStep',
  'm_frameTimings', 'm_frameFetched'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPhysicsWorld::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QPhysicsWorld::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QPhysicsWorld::~QPhysicsWorld()': the destructor: Python never
    removes a C++ QPhysicsWorld.
  - Qt's 'writes the data member FrameAnimator *
    QPhysicsWorld::m_frameAnimator': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 79 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPhysicsWorld is created at the first use, not by
    'QPhysicsWorld(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPhysicsWorld.
  - Qt tells when it has removed the C++ QPhysicsWorld. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QPhysicsWorld, each a class in here as in
  #  C++.

  class BodyContact(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPhysicsWorld::BodyContact: a plain Python object
    standing in front of one C++ QPhysicsWorld::BodyContact.

    C++ hands a QPhysicsWorld::BodyContact around as a copy, so every C++
    QPhysicsWorld::BodyContact behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QPhysicsWorld::BodyContact yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPhysicsWorld::BodyContact that Python can read are attributes, 5 in all:
    'sender', 'receiver', 'positions', 'impulses', 'normals'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPhysicsWorld::BodyContact::~BodyContact()': the destructor:
      Python removes its C++ QPhysicsWorld::BodyContact by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QPhysicsWorld::BodyContact is created at the first use, not by
      'QPhysicsWorld::BodyContact(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPhysicsWorld::BodyContact back gives a copy the
      ritual made for Python, in a new cute QPhysicsWorld::BodyContact.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPhysicsWorld::BodyContact'

    #  Qt's '~QPhysicsWorld::BodyContact()'. Naming it makes this a value
    #  class: Python owns every C++ QPhysicsWorld::BodyContact behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QPhysicsWorld11BodyContactD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPhysicsWorld::BodyContact, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    sender = Field()
    receiver = Field()
    positions = Field()
    impulses = Field()
    normals = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sender.GET
    def _getSender(self) -> Optional[QAbstractPhysicsNode]:
      """
      Reads Qt's data member 'QAbstractPhysicsNode *
      QPhysicsWorld::BodyContact::sender'.
      """
      #  reads the data member QAbstractPhysicsNode *
      #      QPhysicsWorld::BodyContact::sender
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld11BodyContact6sender',
      )
      from . import QAbstractPhysicsNode
      return QAbstractPhysicsNode._cuteAt(address)

    @receiver.GET
    def _getReceiver(self) -> Optional[QAbstractPhysicsNode]:
      """
      Reads Qt's data member 'QAbstractPhysicsNode *
      QPhysicsWorld::BodyContact::receiver'.
      """
      #  reads the data member QAbstractPhysicsNode *
      #      QPhysicsWorld::BodyContact::receiver
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld11BodyContact8receiver',
      )
      from . import QAbstractPhysicsNode
      return QAbstractPhysicsNode._cuteAt(address)

    @positions.GET
    def _getPositions(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::positions' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QPhysicsWorld::BodyContact. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::positions
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld11BodyContact9positions',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    @impulses.GET
    def _getImpulses(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::impulses' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QPhysicsWorld::BodyContact. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::impulses
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld11BodyContact8impulses',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    @normals.GET
    def _getNormals(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::normals' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QPhysicsWorld::BodyContact. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::normals
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld11BodyContact7normals',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sender.SET
    def _setSender(self, value: QAbstractPhysicsNode) -> None:
      """
      Writes Qt's data member 'QAbstractPhysicsNode *
      QPhysicsWorld::BodyContact::sender'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QAbstractPhysicsNode
      if not isinstance(value, (QAbstractPhysicsNode, NoneType)):
        raise TypeException('sender', value, QAbstractPhysicsNode, NoneType)
      #  writes the data member QAbstractPhysicsNode *
      #      QPhysicsWorld::BodyContact::sender
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld11BodyContact6sender',
          self._addressOf(value),
      )

    @receiver.SET
    def _setReceiver(self, value: QAbstractPhysicsNode) -> None:
      """
      Writes Qt's data member 'QAbstractPhysicsNode *
      QPhysicsWorld::BodyContact::receiver'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QAbstractPhysicsNode
      if not isinstance(value, (QAbstractPhysicsNode, NoneType)):
        raise TypeException(
            'receiver', value, QAbstractPhysicsNode, NoneType)
      #  writes the data member QAbstractPhysicsNode *
      #      QPhysicsWorld::BodyContact::receiver
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld11BodyContact8receiver',
          self._addressOf(value),
      )

    @positions.SET
    def _setPositions(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::positions'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('positions', value, QList[QVector3D])
      #  writes the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::positions
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld11BodyContact9positions',
          self._valueOf(value),
      )

    @impulses.SET
    def _setImpulses(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::impulses'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('impulses', value, QList[QVector3D])
      #  writes the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::impulses
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld11BodyContact8impulses',
          self._valueOf(value),
      )

    @normals.SET
    def _setNormals(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QVector<QVector3D>
      QPhysicsWorld::BodyContact::normals'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('normals', value, QList[QVector3D])
      #  writes the data member QVector<QVector3D>
      #      QPhysicsWorld::BodyContact::normals
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld11BodyContact7normals',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BodyContact:
      """
      Gives a new QPhysicsWorld::BodyContact made by Qt's copy constructor: a
      C++ QPhysicsWorld::BodyContact of its own, which Python owns, holding
      what this one holds.
      """
      return QPhysicsWorld.BodyContact(self)

    def __deepcopy__(self, memo: dict) -> BodyContact:
      """As '__copy__': C++ copies a QPhysicsWorld::BodyContact whole."""
      return QPhysicsWorld.BodyContact(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPhysicsWorld::BodyContact::BodyContact()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-bodycontact.html#BodyContact
      """
      #  QPhysicsWorld::BodyContact::BodyContact()
      self._noteCreation(QPhysicsWorld.BodyContact, lambda: Rituals.callFrom(
          'QtQuick3DPhysics', 'ritual_ZN13QPhysicsWorld11BodyContactC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPhysicsWorld.BodyContact) -> None:
      """
      Notes what was given, for Qt's
      'QPhysicsWorld::BodyContact::BodyContact(const
      QPhysicsWorld::BodyContact &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-bodycontact.html#BodyContact

      Parameters
      ----------

      other : QPhysicsWorld.BodyContact
        Passed on as a value: Qt reads the C++ QPhysicsWorld::BodyContact,
        which stays Python's own.
      """
      #  QPhysicsWorld::BodyContact::BodyContact(const
      #      QPhysicsWorld::BodyContact &other)
      self._noteCreation(QPhysicsWorld.BodyContact, lambda: Rituals.callFrom(
          'QtQuick3DPhysics',
          'ritual_ZN13QPhysicsWorld11BodyContactC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QPhysicsWorld::BodyContact>': the list of
  #  QPhysicsWorld::BodyContact, which 'QList[BodyContact]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QPhysicsWorld::BodyContact.
  QList.createSpecialization(
      BodyContact, 'value',
      make='ritual_list_make_QPhysicsWorld__BodyContact',
      add='ritual_list_add_QPhysicsWorld__BodyContact',
      size='ritual_list_size_QPhysicsWorld__BodyContact',
      at='ritual_list_at_QPhysicsWorld__BodyContact',
      drop='ritual_list_drop_QPhysicsWorld__BodyContact',
  )

  class DebugModelHolder(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPhysicsWorld::DebugModelHolder: a plain Python
    object standing in front of one C++ QPhysicsWorld::DebugModelHolder.

    C++ hands a QPhysicsWorld::DebugModelHolder around as a copy, so every
    C++ QPhysicsWorld::DebugModelHolder behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QPhysicsWorld::DebugModelHolder that has a ritual
    and that Python can call so far, 18 names in all: 'halfExtents',
    'setHalfExtents', 'radius', 'setRadius', 'heightScale', 'setHeightScale',
    'halfHeight', 'setHalfHeight', 'rowScale', 'setRowScale', 'columnScale',
    'setColumnScale', 'getConvexMesh', 'setConvexMesh', 'getTriangleMesh',
    'setTriangleMesh', 'getHeightField', 'setHeightField'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QPhysicsWorld::DebugModelHolder that Python can read are attributes, 4 in
    all: 'model', 'geometry', 'data', 'ptr'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPhysicsWorld::DebugModelHolder::~DebugModelHolder()': the
      destructor: Python removes its C++ QPhysicsWorld::DebugModelHolder by
      it, and has no other use for it.
    - Qt's 'writes the data member void *
      QPhysicsWorld::DebugModelHolder::ptr': a data member of a type Python
      has no way to hand over yet.

    What has no ritual
    ------------------

    1 of the 22 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QPhysicsWorld::DebugModelHolder is created at the first use,
      not by 'QPhysicsWorld::DebugModelHolder(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPhysicsWorld::DebugModelHolder back gives a copy
      the ritual made for Python, in a new cute
      QPhysicsWorld::DebugModelHolder.
    - Each name of Qt's QPhysicsWorld::DebugModelHolder that has no cute
      function yet, 'releaseMeshPointer', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVector3D = WAIT['QVector3D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPhysicsWorld::DebugModelHolder'

    #  Qt's '~QPhysicsWorld::DebugModelHolder()'. Naming it makes this a
    #  value class: Python owns every C++ QPhysicsWorld::DebugModelHolder
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QPhysicsWorld16DebugModelHolderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPhysicsWorld::DebugModelHolder, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    model = Field()
    geometry = Field()
    data = Field()
    ptr = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.GET
    def _getModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QPhysicsWorld::DebugModelHolder::model'.
      """
      #  reads the data member QQuick3DModel *
      #      QPhysicsWorld::DebugModelHolder::model
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld16DebugModelHolder5model',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @geometry.GET
    def _getGeometry(self) -> Optional[QQuick3DGeometry]:
      """
      Reads Qt's data member 'QQuick3DGeometry *
      QPhysicsWorld::DebugModelHolder::geometry'.
      """
      #  reads the data member QQuick3DGeometry *
      #      QPhysicsWorld::DebugModelHolder::geometry
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld16DebugModelHolder8geometry',
      )
      from ..QtQuick3D import QQuick3DGeometry
      return QQuick3DGeometry._cuteAt(address)

    @data.GET
    def _getData(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QPhysicsWorld::DebugModelHolder::data' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QPhysicsWorld::DebugModelHolder. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QPhysicsWorld::DebugModelHolder::data
      address = self.uglySide.call(
          'ritual_get_13QPhysicsWorld16DebugModelHolder4data',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @ptr.GET
    def _getPtr(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QPhysicsWorld::DebugModelHolder::ptr'.
      """
      #  reads the data member void * QPhysicsWorld::DebugModelHolder::ptr
      return self.uglySide.call(
          'ritual_get_13QPhysicsWorld16DebugModelHolder3ptr',
      )

    def halfExtents(self) -> QVector3D:
      """
      Calls Qt's 'const QVector3D
      &QPhysicsWorld::DebugModelHolder::halfExtents() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#halfExtents

      Returns
      -------

      QVector3D
        A new cute QVector3D around the copy Qt gave back. Python owns it.
      """
      #  const QVector3D &QPhysicsWorld::DebugModelHolder::halfExtents()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder11halfExtentsEv',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    def radius(self) -> float:
      """
      Calls Qt's 'float QPhysicsWorld::DebugModelHolder::radius() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#radius
      """
      #  float QPhysicsWorld::DebugModelHolder::radius() const
      return self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder6radiusEv',
      )

    def heightScale(self) -> float:
      """
      Calls Qt's 'float QPhysicsWorld::DebugModelHolder::heightScale()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#heightScale
      """
      #  float QPhysicsWorld::DebugModelHolder::heightScale() const
      return self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder11heightScaleEv',
      )

    def halfHeight(self) -> float:
      """
      Calls Qt's 'float QPhysicsWorld::DebugModelHolder::halfHeight() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#halfHeight
      """
      #  float QPhysicsWorld::DebugModelHolder::halfHeight() const
      return self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder10halfHeightEv',
      )

    def rowScale(self) -> float:
      """
      Calls Qt's 'float QPhysicsWorld::DebugModelHolder::rowScale() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#rowScale
      """
      #  float QPhysicsWorld::DebugModelHolder::rowScale() const
      return self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder8rowScaleEv',
      )

    def columnScale(self) -> float:
      """
      Calls Qt's 'float QPhysicsWorld::DebugModelHolder::columnScale()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#columnScale
      """
      #  float QPhysicsWorld::DebugModelHolder::columnScale() const
      return self.uglySide.call(
          'ritual_ZNK13QPhysicsWorld16DebugModelHolder11columnScaleEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.SET
    def _setModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QPhysicsWorld::DebugModelHolder::model'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('model', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QPhysicsWorld::DebugModelHolder::model
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld16DebugModelHolder5model',
          self._addressOf(value),
      )

    @geometry.SET
    def _setGeometry(self, value: QQuick3DGeometry) -> None:
      """
      Writes Qt's data member 'QQuick3DGeometry *
      QPhysicsWorld::DebugModelHolder::geometry'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DGeometry
      if not isinstance(value, (QQuick3DGeometry, NoneType)):
        raise TypeException('geometry', value, QQuick3DGeometry, NoneType)
      #  writes the data member QQuick3DGeometry *
      #      QPhysicsWorld::DebugModelHolder::geometry
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld16DebugModelHolder8geometry',
          self._addressOf(value),
      )

    @data.SET
    def _setData(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QPhysicsWorld::DebugModelHolder::data'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('data', value, QVector3D)
      #  writes the data member QVector3D
      #      QPhysicsWorld::DebugModelHolder::data
      self.uglySide.call(
          'ritual_set_13QPhysicsWorld16DebugModelHolder4data',
          self._valueOf(value),
      )

    @overload(QVector3D)
    def setHalfExtents(self, halfExtents: QVector3D) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setHalfExtents(const
      QVector3D &halfExtents)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      halfExtents : QVector3D
        Passed on as a value: Qt reads the C++ QVector3D, which stays
        Python's own.
      """
      #  void QPhysicsWorld::DebugModelHolder::setHalfExtents(const QVector3D
      #      &halfExtents)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder14setHalfExtentsERK9QV'
          'ector3D',
          self._valueOf(halfExtents),
      )

    @overload(float)
    def setRadius(self, radius: float) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setRadius(float
      radius)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#setRadius

      Parameters
      ----------

      radius : float
        Passed on as it is.
      """
      #  void QPhysicsWorld::DebugModelHolder::setRadius(float radius)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder9setRadiusEf', radius,
      )

    @overload(float)
    def setHeightScale(self, heightScale: float) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setHeightScale(float
      heightScale)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      heightScale : float
        Passed on as it is.
      """
      #  void QPhysicsWorld::DebugModelHolder::setHeightScale(float
      #      heightScale)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder14setHeightScaleEf',
          heightScale,
      )

    @overload(float)
    def setHalfHeight(self, halfHeight: float) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setHalfHeight(float
      halfHeight)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      halfHeight : float
        Passed on as it is.
      """
      #  void QPhysicsWorld::DebugModelHolder::setHalfHeight(float
      #      halfHeight)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder13setHalfHeightEf',
          halfHeight,
      )

    @overload(float)
    def setRowScale(self, rowScale: float) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setRowScale(float
      rowScale)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html#setRowScale

      Parameters
      ----------

      rowScale : float
        Passed on as it is.
      """
      #  void QPhysicsWorld::DebugModelHolder::setRowScale(float rowScale)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder11setRowScaleEf',
          rowScale,
      )

    @overload(float)
    def setColumnScale(self, columnScale: float) -> None:
      """
      Calls Qt's 'void QPhysicsWorld::DebugModelHolder::setColumnScale(float
      columnScale)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      columnScale : float
        Passed on as it is.
      """
      #  void QPhysicsWorld::DebugModelHolder::setColumnScale(float
      #      columnScale)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder14setColumnScaleEf',
          columnScale,
      )

    @overload(int)
    @overload(NoneType)
    def setConvexMesh(self, mesh: Optional[int]) -> None:
      """
      Calls Qt's 'void
      QPhysicsWorld::DebugModelHolder::setConvexMesh(physx::PxConvexMesh
      *mesh)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      mesh : Optional[int]
        The address of a 'physx::PxConvexMesh', which no cute class stands
        for, as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  void QPhysicsWorld::DebugModelHolder::setConvexMesh(physx::
      #      PxConvexMesh *mesh)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder13setConvexMeshEPN5phy'
          'sx12PxConvexMeshE',
          mesh,
      )

    @overload(int)
    @overload(NoneType)
    def setTriangleMesh(self, mesh: Optional[int]) -> None:
      """
      Calls Qt's 'void
      QPhysicsWorld::DebugModelHolder::setTriangleMesh(physx::PxTriangleMesh
      *mesh)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      mesh : Optional[int]
        The address of a 'physx::PxTriangleMesh', which no cute class stands
        for, as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  void QPhysicsWorld::DebugModelHolder::setTriangleMesh(physx::
      #      PxTriangleMesh *mesh)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder15setTriangleMeshEPN5p'
          'hysx14PxTriangleMeshE',
          mesh,
      )

    @overload(int)
    @overload(NoneType)
    def setHeightField(self, hf: Optional[int]) -> None:
      """
      Calls Qt's 'void
      QPhysicsWorld::DebugModelHolder::setHeightField(physx::PxHeightField
      *hf)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      hf : Optional[int]
        The address of a 'physx::PxHeightField', which no cute class stands
        for, as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  void QPhysicsWorld::DebugModelHolder::setHeightField(physx::
      #      PxHeightField *hf)
      self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder14setHeightFieldEPN5ph'
          'ysx13PxHeightFieldE',
          hf,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DebugModelHolder:
      """
      Gives a new QPhysicsWorld::DebugModelHolder made by Qt's copy
      constructor: a C++ QPhysicsWorld::DebugModelHolder of its own, which
      Python owns, holding what this one holds.
      """
      return QPhysicsWorld.DebugModelHolder(self)

    def __deepcopy__(self, memo: dict) -> DebugModelHolder:
      """As '__copy__': C++ copies a QPhysicsWorld::DebugModelHolder whole."""
      return QPhysicsWorld.DebugModelHolder(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPhysicsWorld::DebugModelHolder::DebugModelHolder()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html
      """
      #  QPhysicsWorld::DebugModelHolder::DebugModelHolder()
      self._noteCreation(
          QPhysicsWorld.DebugModelHolder, lambda: Rituals.callFrom(
              'QtQuick3DPhysics',
              'ritual_ZN13QPhysicsWorld16DebugModelHolderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPhysicsWorld.DebugModelHolder) -> None:
      """
      Notes what was given, for Qt's
      'QPhysicsWorld::DebugModelHolder::DebugModelHolder(const
      QPhysicsWorld::DebugModelHolder &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Parameters
      ----------

      other : QPhysicsWorld.DebugModelHolder
        Passed on as a value: Qt reads the C++
        QPhysicsWorld::DebugModelHolder, which stays Python's own.
      """
      #  QPhysicsWorld::DebugModelHolder::DebugModelHolder(const
      #      QPhysicsWorld::DebugModelHolder &other)
      self._noteCreation(
          QPhysicsWorld.DebugModelHolder, lambda: Rituals.callFrom(
              'QtQuick3DPhysics',
              'ritual_ZN13QPhysicsWorld16DebugModelHolderC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def getConvexMesh(self) -> Optional[int]:
      """
      Calls Qt's 'physx::PxConvexMesh
      *QPhysicsWorld::DebugModelHolder::getConvexMesh()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'physx::PxConvexMesh *', as a number;
        None when Qt gave back no address.
      """
      #  physx::PxConvexMesh
      #      *QPhysicsWorld::DebugModelHolder::getConvexMesh()
      return self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder13getConvexMeshEv',
      )

    def getTriangleMesh(self) -> Optional[int]:
      """
      Calls Qt's 'physx::PxTriangleMesh
      *QPhysicsWorld::DebugModelHolder::getTriangleMesh()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'physx::PxTriangleMesh *', as a number;
        None when Qt gave back no address.
      """
      #  physx::PxTriangleMesh
      #      *QPhysicsWorld::DebugModelHolder::getTriangleMesh()
      return self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder15getTriangleMeshEv',
      )

    def getHeightField(self) -> Optional[int]:
      """
      Calls Qt's 'physx::PxHeightField
      *QPhysicsWorld::DebugModelHolder::getHeightField()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qphysicsworld-debugmodelholder.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'physx::PxHeightField *', as a number;
        None when Qt gave back no address.
      """
      #  physx::PxHeightField
      #      *QPhysicsWorld::DebugModelHolder::getHeightField()
      return self.uglySide.call(
          'ritual_ZN13QPhysicsWorld16DebugModelHolder14getHeightFieldEv',
      )

    @staticmethod
    def releaseMeshPointer(*__, **_) -> Never:
      """
      Qt's 'void QPhysicsWorld::DebugModelHolder::releaseMeshPointer()': Qt's
      library has no name for it, and its code in Qt's source does not
      compile apart from its file: no type named 'PxBase' in namespace
      'physx'.
      """
      raise NotImplementedError(
          "'QPhysicsWorld.DebugModelHolder.releaseMeshPointer' has no cute "
          "function yet. Qt's 'void "
          "QPhysicsWorld::DebugModelHolder::releaseMeshPointer()': Qt's "
          "library has no name for it, and its code in Qt's source does not "
          "compile apart from its file: no type named 'PxBase' in namespace "
          "'physx'.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QPhysicsWorld::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPhysicsWorld::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QPhysicsWorld2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QQuick3DNode)
  @overload(NoneType)
  def getWorld(node: Optional[QQuick3DNode]) -> Optional[QPhysicsWorld]:
    """
    Calls Qt's 'QPhysicsWorld *QPhysicsWorld::getWorld(QQuick3DNode *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#getWorld

    Parameters
    ----------

    node : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPhysicsWorld]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPhysicsWorld *QPhysicsWorld::getWorld(QQuick3DNode *node)
    address = Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld8getWorldEP12QQuick3DNode',
        CuteMixin._addressOf(node),
    )
    return QPhysicsWorld._cuteAt(address)

  @staticmethod
  @overload(QPhysicsJoint)
  def getWorld(joint: Optional[QPhysicsJoint]) -> Optional[QPhysicsWorld]:
    """
    Calls Qt's 'QPhysicsWorld *QPhysicsWorld::getWorld(QPhysicsJoint
    *joint)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#getWorld

    Parameters
    ----------

    joint : Optional[QPhysicsJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPhysicsWorld]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPhysicsWorld *QPhysicsWorld::getWorld(QPhysicsJoint *joint)
    address = Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld8getWorldEP13QPhysicsJoint',
        CuteMixin._addressOf(joint),
    )
    return QPhysicsWorld._cuteAt(address)

  @staticmethod
  @overload(QAbstractPhysicsNode)
  @overload(NoneType)
  def registerNode(physicsNode: Optional[QAbstractPhysicsNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::registerNode(QAbstractPhysicsNode
    *physicsNode)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#registerNode

    Parameters
    ----------

    physicsNode : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::registerNode(QAbstractPhysicsNode *physicsNode)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld12registerNodeEP20QAbstractPhysicsNode',
        CuteMixin._addressOf(physicsNode),
    )

  @staticmethod
  @overload(QAbstractPhysicsNode)
  @overload(NoneType)
  def deregisterNode(physicsNode: Optional[QAbstractPhysicsNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::deregisterNode(QAbstractPhysicsNode
    *physicsNode)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#deregisterNode

    Parameters
    ----------

    physicsNode : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::deregisterNode(QAbstractPhysicsNode *physicsNode)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld14deregisterNodeEP20QAbstractPhysicsNode',
        CuteMixin._addressOf(physicsNode),
    )

  @staticmethod
  @overload(QPhysicsJoint)
  @overload(NoneType)
  def registerJoint(joint: Optional[QPhysicsJoint]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::registerJoint(QPhysicsJoint *joint)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#registerJoint

    Parameters
    ----------

    joint : Optional[QPhysicsJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::registerJoint(QPhysicsJoint *joint)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld13registerJointEP13QPhysicsJoint',
        CuteMixin._addressOf(joint),
    )

  @staticmethod
  @overload(QPhysicsJoint)
  @overload(NoneType)
  def deregisterJoint(joint: Optional[QPhysicsJoint]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::deregisterJoint(QPhysicsJoint *joint)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#deregisterJoint

    Parameters
    ----------

    joint : Optional[QPhysicsJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::deregisterJoint(QPhysicsJoint *joint)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN13QPhysicsWorld15deregisterJointEP13QPhysicsJoint',
        CuteMixin._addressOf(joint),
    )

  @staticmethod
  def getPhysics() -> Optional[int]:
    """
    Calls Qt's 'physx::PxPhysics *QPhysicsWorld::getPhysics()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#getPhysics

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'physx::PxPhysics *', as a number; None
      when Qt gave back no address.
    """
    #  physx::PxPhysics *QPhysicsWorld::getPhysics()
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QPhysicsWorld10getPhysicsEv',
    )

  @staticmethod
  def getCooking() -> Optional[int]:
    """
    Calls Qt's 'physx::PxCooking *QPhysicsWorld::getCooking()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#getCooking

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'physx::PxCooking *', as a number; None
      when Qt gave back no address.
    """
    #  physx::PxCooking *QPhysicsWorld::getCooking()
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QPhysicsWorld10getCookingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPhysicsWorld'
  #  The signals Qt declares in QPhysicsWorld, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'gravityChanged', 'runningChanged', 'enableCCDChanged',
      'forceDebugDrawChanged', 'typicalLengthChanged', 'typicalSpeedChanged',
      'defaultDensityChanged', 'viewportChanged', 'minimumTimestepChanged',
      'maximumTimestepChanged', 'frameDone', 'sceneChanged',
      'numThreadsChanged', 'reportKinematicKinematicCollisionsChanged',
      'reportStaticKinematicCollisionsChanged',
  )

  #  Qt's QPhysicsWorld is built on more than one class. The part of a C++
  #  QPhysicsWorld that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QPhysicsWorld_QQmlParserStatus',
  }

  #  A C++ QPhysicsWorld Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPhysicsWorld'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPhysicsWorld, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_joints = Field()
  m_newPhysicsNodes = Field()
  m_removedPhysicsNodes = Field()
  m_registeredContacts = Field()
  m_gravity = Field()
  m_typicalLength = Field()
  m_typicalSpeed = Field()
  m_defaultDensity = Field()
  m_minTimestep = Field()
  m_maxTimestep = Field()
  m_running = Field()
  m_forceDebugDraw = Field()
  m_hasIndividualDebugDraw = Field()
  m_physicsInitialized = Field()
  m_enableCCD = Field()
  m_physx = Field()
  m_viewport = Field()
  m_debugMaterials = Field()
  m_frameAnimator = Field()
  m_scene = Field()
  m_inDesignStudio = Field()
  m_numThreads = Field()
  m_reportKinematicKinematicCollisions = Field()
  m_reportStaticKinematicCollisions = Field()
  m_timer = Field()
  m_currTimeStep = Field()
  m_frameTimings = Field()
  m_frameFetched = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_joints.GET
  def _getM_joints(self) -> QList[QPhysicsJoint]:
    """
    Reads Qt's data member 'QList<QPhysicsJoint *> QPhysicsWorld::m_joints'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsWorld. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPhysicsJoint *> QPhysicsWorld::m_joints
    address = self.uglySide.call('ritual_get_13QPhysicsWorld8m_joints')
    from . import QPhysicsJoint
    return QList[QPhysicsJoint]._cuteInside(address, self)

  @m_newPhysicsNodes.GET
  def _getM_newPhysicsNodes(self) -> QList[QAbstractPhysicsNode]:
    """
    Reads Qt's data member 'QList<QAbstractPhysicsNode *>
    QPhysicsWorld::m_newPhysicsNodes' in place: what it gives stands for the
    member itself, and a change made through it changes this QPhysicsWorld.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractPhysicsNode *>
    #      QPhysicsWorld::m_newPhysicsNodes
    address = self.uglySide.call(
        'ritual_get_13QPhysicsWorld17m_newPhysicsNodes',
    )
    from . import QAbstractPhysicsNode
    return QList[QAbstractPhysicsNode]._cuteInside(address, self)

  @m_removedPhysicsNodes.GET
  def _getM_removedPhysicsNodes(self) -> QSet[QAbstractPhysicsNode]:
    """
    Reads Qt's data member 'QSet<QAbstractPhysicsNode *>
    QPhysicsWorld::m_removedPhysicsNodes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPhysicsWorld. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QAbstractPhysicsNode *>
    #      QPhysicsWorld::m_removedPhysicsNodes
    address = self.uglySide.call(
        'ritual_get_13QPhysicsWorld21m_removedPhysicsNodes',
    )
    from . import QAbstractPhysicsNode
    return QSet[QAbstractPhysicsNode]._cuteInside(address, self)

  @m_registeredContacts.GET
  def _getM_registeredContacts(self) -> QList[BodyContact]:
    """
    Reads Qt's data member 'QList<QPhysicsWorld::BodyContact>
    QPhysicsWorld::m_registeredContacts' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPhysicsWorld. It keeps this object alive while it is held.
    """
    #  reads the data member QList<BodyContact>
    #      QPhysicsWorld::m_registeredContacts
    address = self.uglySide.call(
        'ritual_get_13QPhysicsWorld20m_registeredContacts',
    )
    return QList[QPhysicsWorld.BodyContact]._cuteInside(address, self)

  @m_gravity.GET
  def _getM_gravity(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QPhysicsWorld::m_gravity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPhysicsWorld. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D QPhysicsWorld::m_gravity
    address = self.uglySide.call('ritual_get_13QPhysicsWorld9m_gravity')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_typicalLength.GET
  def _getM_typicalLength(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_typicalLength'.
    """
    #  reads the data member float QPhysicsWorld::m_typicalLength
    return self.uglySide.call('ritual_get_13QPhysicsWorld15m_typicalLength')

  @m_typicalSpeed.GET
  def _getM_typicalSpeed(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_typicalSpeed'.
    """
    #  reads the data member float QPhysicsWorld::m_typicalSpeed
    return self.uglySide.call('ritual_get_13QPhysicsWorld14m_typicalSpeed')

  @m_defaultDensity.GET
  def _getM_defaultDensity(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_defaultDensity'.
    """
    #  reads the data member float QPhysicsWorld::m_defaultDensity
    return self.uglySide.call('ritual_get_13QPhysicsWorld16m_defaultDensity')

  @m_minTimestep.GET
  def _getM_minTimestep(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_minTimestep'.
    """
    #  reads the data member float QPhysicsWorld::m_minTimestep
    return self.uglySide.call('ritual_get_13QPhysicsWorld13m_minTimestep')

  @m_maxTimestep.GET
  def _getM_maxTimestep(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_maxTimestep'.
    """
    #  reads the data member float QPhysicsWorld::m_maxTimestep
    return self.uglySide.call('ritual_get_13QPhysicsWorld13m_maxTimestep')

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_running'.
    """
    #  reads the data member bool QPhysicsWorld::m_running
    return self.uglySide.call('ritual_get_13QPhysicsWorld9m_running')

  @m_forceDebugDraw.GET
  def _getM_forceDebugDraw(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_forceDebugDraw'.
    """
    #  reads the data member bool QPhysicsWorld::m_forceDebugDraw
    return self.uglySide.call('ritual_get_13QPhysicsWorld16m_forceDebugDraw')

  @m_hasIndividualDebugDraw.GET
  def _getM_hasIndividualDebugDraw(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_hasIndividualDebugDraw'.
    """
    #  reads the data member bool QPhysicsWorld::m_hasIndividualDebugDraw
    return self.uglySide.call(
        'ritual_get_13QPhysicsWorld24m_hasIndividualDebugDraw',
    )

  @m_physicsInitialized.GET
  def _getM_physicsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_physicsInitialized'.
    """
    #  reads the data member bool QPhysicsWorld::m_physicsInitialized
    return self.uglySide.call(
        'ritual_get_13QPhysicsWorld20m_physicsInitialized',
    )

  @m_enableCCD.GET
  def _getM_enableCCD(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_enableCCD'.
    """
    #  reads the data member bool QPhysicsWorld::m_enableCCD
    return self.uglySide.call('ritual_get_13QPhysicsWorld11m_enableCCD')

  @m_physx.GET
  def _getM_physx(self) -> Optional[QPhysXWorld]:
    """
    Reads Qt's data member 'QPhysXWorld * QPhysicsWorld::m_physx'.
    """
    #  reads the data member QPhysXWorld * QPhysicsWorld::m_physx
    address = self.uglySide.call('ritual_get_13QPhysicsWorld7m_physx')
    from . import QPhysXWorld
    return QPhysXWorld._cuteAt(address)

  @m_viewport.GET
  def _getM_viewport(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QPhysicsWorld::m_viewport'.
    """
    #  reads the data member QQuick3DNode * QPhysicsWorld::m_viewport
    address = self.uglySide.call('ritual_get_13QPhysicsWorld10m_viewport')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_debugMaterials.GET
  def _getM_debugMaterials(self) -> QList[QQuick3DPrincipledMaterial]:
    """
    Reads Qt's data member 'QVector<QQuick3DPrincipledMaterial *>
    QPhysicsWorld::m_debugMaterials' in place: what it gives stands for the
    member itself, and a change made through it changes this QPhysicsWorld.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QQuick3DPrincipledMaterial *>
    #      QPhysicsWorld::m_debugMaterials
    address = self.uglySide.call(
        'ritual_get_13QPhysicsWorld16m_debugMaterials',
    )
    from ..QtQuick3D import QQuick3DPrincipledMaterial
    return QList[QQuick3DPrincipledMaterial]._cuteInside(address, self)

  @m_frameAnimator.GET
  def _getM_frameAnimator(self) -> Optional[int]:
    """
    Reads Qt's data member 'FrameAnimator * QPhysicsWorld::m_frameAnimator'.
    """
    #  reads the data member FrameAnimator * QPhysicsWorld::m_frameAnimator
    return self.uglySide.call('ritual_get_13QPhysicsWorld15m_frameAnimator')

  @m_scene.GET
  def _getM_scene(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QPhysicsWorld::m_scene'.
    """
    #  reads the data member QQuick3DNode * QPhysicsWorld::m_scene
    address = self.uglySide.call('ritual_get_13QPhysicsWorld7m_scene')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_inDesignStudio.GET
  def _getM_inDesignStudio(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_inDesignStudio'.
    """
    #  reads the data member bool QPhysicsWorld::m_inDesignStudio
    return self.uglySide.call('ritual_get_13QPhysicsWorld16m_inDesignStudio')

  @m_numThreads.GET
  def _getM_numThreads(self) -> int:
    """
    Reads Qt's data member 'int QPhysicsWorld::m_numThreads'.
    """
    #  reads the data member int QPhysicsWorld::m_numThreads
    return self.uglySide.call('ritual_get_13QPhysicsWorld12m_numThreads')

  @m_reportKinematicKinematicCollisions.GET
  def _getM_reportKinematicKinematicCollisions(self) -> bool:
    """
    Reads Qt's data member 'bool
    QPhysicsWorld::m_reportKinematicKinematicCollisions'.
    """
    #  reads the data member bool
    #      QPhysicsWorld::m_reportKinematicKinematicCollisions
    return self.uglySide.call(
        'ritual_get_13QPhysicsWorld36m_reportKinematicKinematicCollisions',
    )

  @m_reportStaticKinematicCollisions.GET
  def _getM_reportStaticKinematicCollisions(self) -> bool:
    """
    Reads Qt's data member 'bool
    QPhysicsWorld::m_reportStaticKinematicCollisions'.
    """
    #  reads the data member bool
    #      QPhysicsWorld::m_reportStaticKinematicCollisions
    return self.uglySide.call(
        'ritual_get_13QPhysicsWorld33m_reportStaticKinematicCollisions',
    )

  @m_timer.GET
  def _getM_timer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QPhysicsWorld::m_timer' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPhysicsWorld. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer QPhysicsWorld::m_timer
    address = self.uglySide.call('ritual_get_13QPhysicsWorld7m_timer')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_currTimeStep.GET
  def _getM_currTimeStep(self) -> float:
    """
    Reads Qt's data member 'float QPhysicsWorld::m_currTimeStep'.
    """
    #  reads the data member float QPhysicsWorld::m_currTimeStep
    return self.uglySide.call('ritual_get_13QPhysicsWorld14m_currTimeStep')

  @m_frameTimings.GET
  def _getM_frameTimings(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float> QPhysicsWorld::m_frameTimings' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPhysicsWorld. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<float> QPhysicsWorld::m_frameTimings
    address = self.uglySide.call(
        'ritual_get_13QPhysicsWorld14m_frameTimings',
    )
    return QList['float']._cuteInside(address, self)

  @m_frameFetched.GET
  def _getM_frameFetched(self) -> bool:
    """
    Reads Qt's data member 'bool QPhysicsWorld::m_frameFetched'.
    """
    #  reads the data member bool QPhysicsWorld::m_frameFetched
    return self.uglySide.call('ritual_get_13QPhysicsWorld14m_frameFetched')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPhysicsWorld::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPhysicsWorld::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QPhysicsWorld10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def gravity(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QPhysicsWorld::gravity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#gravity

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QPhysicsWorld::gravity() const
    address = self.uglySide.call('ritual_ZNK13QPhysicsWorld7gravityEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def running(self) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::running() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#running
    """
    #  bool QPhysicsWorld::running() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld7runningEv')

  def forceDebugDraw(self) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::forceDebugDraw() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#forceDebugDraw
    """
    #  bool QPhysicsWorld::forceDebugDraw() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld14forceDebugDrawEv')

  def enableCCD(self) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::enableCCD() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#enableCCD
    """
    #  bool QPhysicsWorld::enableCCD() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld9enableCCDEv')

  def typicalLength(self) -> float:
    """
    Calls Qt's 'float QPhysicsWorld::typicalLength() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#typicalLength
    """
    #  float QPhysicsWorld::typicalLength() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld13typicalLengthEv')

  def typicalSpeed(self) -> float:
    """
    Calls Qt's 'float QPhysicsWorld::typicalSpeed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#typicalSpeed
    """
    #  float QPhysicsWorld::typicalSpeed() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld12typicalSpeedEv')

  def defaultDensity(self) -> float:
    """
    Calls Qt's 'float QPhysicsWorld::defaultDensity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#defaultDensity
    """
    #  float QPhysicsWorld::defaultDensity() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld14defaultDensityEv')

  def minimumTimestep(self) -> float:
    """
    Calls Qt's 'float QPhysicsWorld::minimumTimestep() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#minimumTimestep
    """
    #  float QPhysicsWorld::minimumTimestep() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld15minimumTimestepEv')

  def maximumTimestep(self) -> float:
    """
    Calls Qt's 'float QPhysicsWorld::maximumTimestep() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#maximumTimestep
    """
    #  float QPhysicsWorld::maximumTimestep() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld15maximumTimestepEv')

  def viewport(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QPhysicsWorld::viewport() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#viewport

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QPhysicsWorld::viewport() const
    address = self.uglySide.call('ritual_ZNK13QPhysicsWorld8viewportEv')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def scene(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QPhysicsWorld::scene() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#scene

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QPhysicsWorld::scene() const
    address = self.uglySide.call('ritual_ZNK13QPhysicsWorld5sceneEv')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def numThreads(self) -> int:
    """
    Calls Qt's 'int QPhysicsWorld::numThreads() const'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#numThreads
    """
    #  int QPhysicsWorld::numThreads() const
    return self.uglySide.call('ritual_ZNK13QPhysicsWorld10numThreadsEv')

  def reportKinematicKinematicCollisions(self) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::reportKinematicKinematicCollisions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html
    """
    #  bool QPhysicsWorld::reportKinematicKinematicCollisions() const
    return self.uglySide.call(
        'ritual_ZNK13QPhysicsWorld34reportKinematicKinematicCollisionsEv',
    )

  def reportStaticKinematicCollisions(self) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::reportStaticKinematicCollisions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#reportStaticKinematicCollisions
    """
    #  bool QPhysicsWorld::reportStaticKinematicCollisions() const
    return self.uglySide.call(
        'ritual_ZNK13QPhysicsWorld31reportStaticKinematicCollisionsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_joints.SET
  def _setM_joints(self, value: QList[QPhysicsJoint]) -> None:
    """
    Writes Qt's data member 'QList<QPhysicsJoint *> QPhysicsWorld::m_joints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPhysicsJoint
    if isinstance(value, (list, tuple)):
      value = QList[QPhysicsJoint](value)
    if not isinstance(value, QList[QPhysicsJoint]):
      raise TypeException('m_joints', value, QList[QPhysicsJoint])
    #  writes the data member QList<QPhysicsJoint *> QPhysicsWorld::m_joints
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld8m_joints', self._valueOf(value),
    )

  @m_newPhysicsNodes.SET
  def _setM_newPhysicsNodes(
      self,
      value: QList[QAbstractPhysicsNode],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractPhysicsNode *>
    QPhysicsWorld::m_newPhysicsNodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractPhysicsNode
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractPhysicsNode](value)
    if not isinstance(value, QList[QAbstractPhysicsNode]):
      raise TypeException(
          'm_newPhysicsNodes', value, QList[QAbstractPhysicsNode])
    #  writes the data member QList<QAbstractPhysicsNode *>
    #      QPhysicsWorld::m_newPhysicsNodes
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld17m_newPhysicsNodes',
        self._valueOf(value),
    )

  @m_removedPhysicsNodes.SET
  def _setM_removedPhysicsNodes(
      self,
      value: QSet[QAbstractPhysicsNode],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QAbstractPhysicsNode *>
    QPhysicsWorld::m_removedPhysicsNodes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstractPhysicsNode
    if isinstance(value, (list, tuple)):
      value = QSet[QAbstractPhysicsNode](value)
    if not isinstance(value, QSet[QAbstractPhysicsNode]):
      raise TypeException(
          'm_removedPhysicsNodes', value, QSet[QAbstractPhysicsNode])
    #  writes the data member QSet<QAbstractPhysicsNode *>
    #      QPhysicsWorld::m_removedPhysicsNodes
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld21m_removedPhysicsNodes',
        self._valueOf(value),
    )

  @m_registeredContacts.SET
  def _setM_registeredContacts(self, value: QList[BodyContact]) -> None:
    """
    Writes Qt's data member 'QList<QPhysicsWorld::BodyContact>
    QPhysicsWorld::m_registeredContacts'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPhysicsWorld.BodyContact](value)
    if not isinstance(value, QList[QPhysicsWorld.BodyContact]):
      raise TypeException(
          'm_registeredContacts', value, QList[QPhysicsWorld.BodyContact])
    #  writes the data member QList<BodyContact>
    #      QPhysicsWorld::m_registeredContacts
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld20m_registeredContacts',
        self._valueOf(value),
    )

  @m_gravity.SET
  def _setM_gravity(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QPhysicsWorld::m_gravity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_gravity', value, QVector3D)
    #  writes the data member QVector3D QPhysicsWorld::m_gravity
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld9m_gravity', self._valueOf(value),
    )

  @m_typicalLength.SET
  def _setM_typicalLength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_typicalLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_typicalLength', value, int, float)
    #  writes the data member float QPhysicsWorld::m_typicalLength
    self.uglySide.call('ritual_set_13QPhysicsWorld15m_typicalLength', value)

  @m_typicalSpeed.SET
  def _setM_typicalSpeed(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_typicalSpeed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_typicalSpeed', value, int, float)
    #  writes the data member float QPhysicsWorld::m_typicalSpeed
    self.uglySide.call('ritual_set_13QPhysicsWorld14m_typicalSpeed', value)

  @m_defaultDensity.SET
  def _setM_defaultDensity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_defaultDensity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_defaultDensity', value, int, float)
    #  writes the data member float QPhysicsWorld::m_defaultDensity
    self.uglySide.call('ritual_set_13QPhysicsWorld16m_defaultDensity', value)

  @m_minTimestep.SET
  def _setM_minTimestep(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_minTimestep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minTimestep', value, int, float)
    #  writes the data member float QPhysicsWorld::m_minTimestep
    self.uglySide.call('ritual_set_13QPhysicsWorld13m_minTimestep', value)

  @m_maxTimestep.SET
  def _setM_maxTimestep(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_maxTimestep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxTimestep', value, int, float)
    #  writes the data member float QPhysicsWorld::m_maxTimestep
    self.uglySide.call('ritual_set_13QPhysicsWorld13m_maxTimestep', value)

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_running'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool QPhysicsWorld::m_running
    self.uglySide.call('ritual_set_13QPhysicsWorld9m_running', value)

  @m_forceDebugDraw.SET
  def _setM_forceDebugDraw(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_forceDebugDraw'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_forceDebugDraw', value, bool)
    #  writes the data member bool QPhysicsWorld::m_forceDebugDraw
    self.uglySide.call('ritual_set_13QPhysicsWorld16m_forceDebugDraw', value)

  @m_hasIndividualDebugDraw.SET
  def _setM_hasIndividualDebugDraw(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_hasIndividualDebugDraw'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasIndividualDebugDraw', value, bool)
    #  writes the data member bool QPhysicsWorld::m_hasIndividualDebugDraw
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld24m_hasIndividualDebugDraw', value,
    )

  @m_physicsInitialized.SET
  def _setM_physicsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_physicsInitialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_physicsInitialized', value, bool)
    #  writes the data member bool QPhysicsWorld::m_physicsInitialized
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld20m_physicsInitialized', value,
    )

  @m_enableCCD.SET
  def _setM_enableCCD(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_enableCCD'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableCCD', value, bool)
    #  writes the data member bool QPhysicsWorld::m_enableCCD
    self.uglySide.call('ritual_set_13QPhysicsWorld11m_enableCCD', value)

  @m_physx.SET
  def _setM_physx(self, value: QPhysXWorld) -> None:
    """
    Writes Qt's data member 'QPhysXWorld * QPhysicsWorld::m_physx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPhysXWorld
    if not isinstance(value, (QPhysXWorld, NoneType)):
      raise TypeException('m_physx', value, QPhysXWorld, NoneType)
    #  writes the data member QPhysXWorld * QPhysicsWorld::m_physx
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld7m_physx', self._addressOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QPhysicsWorld::m_viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_viewport', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QPhysicsWorld::m_viewport
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld10m_viewport', self._addressOf(value),
    )

  @m_debugMaterials.SET
  def _setM_debugMaterials(
      self,
      value: QList[QQuick3DPrincipledMaterial],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DPrincipledMaterial *>
    QPhysicsWorld::m_debugMaterials'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DPrincipledMaterial
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DPrincipledMaterial](value)
    if not isinstance(value, QList[QQuick3DPrincipledMaterial]):
      raise TypeException(
          'm_debugMaterials', value, QList[QQuick3DPrincipledMaterial])
    #  writes the data member QVector<QQuick3DPrincipledMaterial *>
    #      QPhysicsWorld::m_debugMaterials
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld16m_debugMaterials', self._valueOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QPhysicsWorld::m_scene'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_scene', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QPhysicsWorld::m_scene
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld7m_scene', self._addressOf(value),
    )

  @m_inDesignStudio.SET
  def _setM_inDesignStudio(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_inDesignStudio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inDesignStudio', value, bool)
    #  writes the data member bool QPhysicsWorld::m_inDesignStudio
    self.uglySide.call('ritual_set_13QPhysicsWorld16m_inDesignStudio', value)

  @m_numThreads.SET
  def _setM_numThreads(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPhysicsWorld::m_numThreads'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numThreads', value, int)
    #  writes the data member int QPhysicsWorld::m_numThreads
    self.uglySide.call('ritual_set_13QPhysicsWorld12m_numThreads', value)

  @m_reportKinematicKinematicCollisions.SET
  def _setM_reportKinematicKinematicCollisions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QPhysicsWorld::m_reportKinematicKinematicCollisions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'm_reportKinematicKinematicCollisions', value, bool)
    #  writes the data member bool
    #      QPhysicsWorld::m_reportKinematicKinematicCollisions
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld36m_reportKinematicKinematicCollisions',
        value,
    )

  @m_reportStaticKinematicCollisions.SET
  def _setM_reportStaticKinematicCollisions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QPhysicsWorld::m_reportStaticKinematicCollisions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reportStaticKinematicCollisions', value, bool)
    #  writes the data member bool
    #      QPhysicsWorld::m_reportStaticKinematicCollisions
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld33m_reportStaticKinematicCollisions',
        value,
    )

  @m_timer.SET
  def _setM_timer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QPhysicsWorld::m_timer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_timer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QPhysicsWorld::m_timer
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld7m_timer', self._valueOf(value),
    )

  @m_currTimeStep.SET
  def _setM_currTimeStep(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPhysicsWorld::m_currTimeStep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_currTimeStep', value, int, float)
    #  writes the data member float QPhysicsWorld::m_currTimeStep
    self.uglySide.call('ritual_set_13QPhysicsWorld14m_currTimeStep', value)

  @m_frameTimings.SET
  def _setM_frameTimings(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float> QPhysicsWorld::m_frameTimings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_frameTimings', value, QList['float'])
    #  writes the data member QList<float> QPhysicsWorld::m_frameTimings
    self.uglySide.call(
        'ritual_set_13QPhysicsWorld14m_frameTimings', self._valueOf(value),
    )

  @m_frameFetched.SET
  def _setM_frameFetched(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPhysicsWorld::m_frameFetched'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_frameFetched', value, bool)
    #  writes the data member bool QPhysicsWorld::m_frameFetched
    self.uglySide.call('ritual_set_13QPhysicsWorld14m_frameFetched', value)

  def setHasIndividualDebugDraw(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setHasIndividualDebugDraw()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setHasIndividualDebugDraw
    """
    #  void QPhysicsWorld::setHasIndividualDebugDraw()
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld25setHasIndividualDebugDrawEv',
    )

  @overload(bool)
  def setReportKinematicKinematicCollisions(
      self,
      newReportKinematicKinematicCollisions: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QPhysicsWorld::setReportKinematicKinematicCollisions(bool
    newReportKinematicKinematicCollisions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html

    Parameters
    ----------

    newReportKinematicKinematicCollisions : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::setReportKinematicKinematicCollisions(bool
    #      newReportKinematicKinematicCollisions)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld37setReportKinematicKinematicCollisionsEb',
        newReportKinematicKinematicCollisions,
    )

  @overload(bool)
  def setReportStaticKinematicCollisions(
      self,
      newReportStaticKinematicCollisions: bool,
  ) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setReportStaticKinematicCollisions(bool
    newReportStaticKinematicCollisions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html

    Parameters
    ----------

    newReportStaticKinematicCollisions : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::setReportStaticKinematicCollisions(bool
    #      newReportStaticKinematicCollisions)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld34setReportStaticKinematicCollisionsEb',
        newReportStaticKinematicCollisions,
    )

  @overload(QVector3D)
  def setGravity(self, gravity: QVector3D) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setGravity(QVector3D gravity)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setGravity

    Parameters
    ----------

    gravity : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QPhysicsWorld::setGravity(QVector3D gravity)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld10setGravityE9QVector3D',
        self._valueOf(gravity),
    )

  @overload(bool)
  def setRunning(self, running: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setRunning(bool running)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setRunning

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::setRunning(bool running)
    self.uglySide.call('ritual_ZN13QPhysicsWorld10setRunningEb', running)

  @overload(bool)
  def setForceDebugDraw(self, forceDebugDraw: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setForceDebugDraw(bool forceDebugDraw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setForceDebugDraw

    Parameters
    ----------

    forceDebugDraw : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::setForceDebugDraw(bool forceDebugDraw)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld17setForceDebugDrawEb', forceDebugDraw,
    )

  @overload(bool)
  def setEnableCCD(self, enableCCD: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setEnableCCD(bool enableCCD)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setEnableCCD

    Parameters
    ----------

    enableCCD : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::setEnableCCD(bool enableCCD)
    self.uglySide.call('ritual_ZN13QPhysicsWorld12setEnableCCDEb', enableCCD)

  @overload(float)
  def setTypicalLength(self, typicalLength: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setTypicalLength(float typicalLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setTypicalLength

    Parameters
    ----------

    typicalLength : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::setTypicalLength(float typicalLength)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld16setTypicalLengthEf', typicalLength,
    )

  @overload(float)
  def setTypicalSpeed(self, typicalSpeed: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setTypicalSpeed(float typicalSpeed)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setTypicalSpeed

    Parameters
    ----------

    typicalSpeed : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::setTypicalSpeed(float typicalSpeed)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld15setTypicalSpeedEf', typicalSpeed,
    )

  @overload(float)
  def setDefaultDensity(self, defaultDensity: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setDefaultDensity(float defaultDensity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setDefaultDensity

    Parameters
    ----------

    defaultDensity : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::setDefaultDensity(float defaultDensity)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld17setDefaultDensityEf', defaultDensity,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setViewport(self, viewport: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setViewport(QQuick3DNode *viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setViewport

    Parameters
    ----------

    viewport : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::setViewport(QQuick3DNode *viewport)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld11setViewportEP12QQuick3DNode',
        self._addressOf(viewport),
    )

  @overload(float)
  def setMinimumTimestep(self, minTimestep: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setMinimumTimestep(float minTimestep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setMinimumTimestep

    Parameters
    ----------

    minTimestep : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::setMinimumTimestep(float minTimestep)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld18setMinimumTimestepEf', minTimestep,
    )

  @overload(float)
  def setMaximumTimestep(self, maxTimestep: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setMaximumTimestep(float maxTimestep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setMaximumTimestep

    Parameters
    ----------

    maxTimestep : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::setMaximumTimestep(float maxTimestep)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld18setMaximumTimestepEf', maxTimestep,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setScene(self, newScene: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setScene(QQuick3DNode *newScene)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setScene

    Parameters
    ----------

    newScene : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::setScene(QQuick3DNode *newScene)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld8setSceneEP12QQuick3DNode',
        self._addressOf(newScene),
    )

  @overload(int)
  def setNumThreads(self, newNumThreads: int) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setNumThreads(int newNumThreads)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#setNumThreads

    Parameters
    ----------

    newNumThreads : int
      Passed on as it is.
    """
    #  void QPhysicsWorld::setNumThreads(int newNumThreads)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld13setNumThreadsEi', newNumThreads,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QPhysicsWorld::QPhysicsWorld(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#QPhysicsWorld

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPhysicsWorld::QPhysicsWorld(QObject *parent)
    self._noteCreation(QPhysicsWorld, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN13QPhysicsWorldC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#classBegin
    """
    #  void QPhysicsWorld::classBegin()
    ritual = 'ritual_ZN13QPhysicsWorld10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QPhysicsWorld10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#componentComplete
    """
    #  void QPhysicsWorld::componentComplete()
    ritual = 'ritual_ZN13QPhysicsWorld17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QPhysicsWorld17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QAbstractPhysicsNode)
  @overload(NoneType)
  def isNodeRemoved(self, object: Optional[QAbstractPhysicsNode]) -> bool:
    """
    Calls Qt's 'bool QPhysicsWorld::isNodeRemoved(QAbstractPhysicsNode
    *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#isNodeRemoved

    Parameters
    ----------

    object : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPhysicsWorld::isNodeRemoved(QAbstractPhysicsNode *object)
    return self.uglySide.call(
        'ritual_ZN13QPhysicsWorld13isNodeRemovedEP20QAbstractPhysicsNode',
        self._addressOf(object),
    )

  @overload(
      QAbstractPhysicsNode, QAbstractPhysicsNode, QList[QVector3D],
      QList[QVector3D], QList[QVector3D],
  )
  @overload(
      QAbstractPhysicsNode, NoneType, QList[QVector3D], QList[QVector3D],
      QList[QVector3D],
  )
  @overload(
      NoneType, QAbstractPhysicsNode, QList[QVector3D], QList[QVector3D],
      QList[QVector3D],
  )
  @overload(
      NoneType, NoneType, QList[QVector3D], QList[QVector3D],
      QList[QVector3D],
  )
  def registerContact(
      self,
      sender: Optional[QAbstractPhysicsNode],
      receiver: Optional[QAbstractPhysicsNode],
      positions: QList[QVector3D],
      impulses: QList[QVector3D],
      normals: QList[QVector3D],
  ) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::registerContact(QAbstractPhysicsNode
    *sender, QAbstractPhysicsNode *receiver, const QVector<QVector3D>
    &positions, const QVector<QVector3D> &impulses, const QVector<QVector3D>
    &normals)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#registerContact

    Parameters
    ----------

    sender : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    receiver : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    positions : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    impulses : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    normals : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPhysicsWorld::registerContact(QAbstractPhysicsNode *sender,
    #      QAbstractPhysicsNode *receiver, const QVector<QVector3D>
    #      &positions, const QVector<QVector3D> &impulses, const
    #      QVector<QVector3D> &normals)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld15registerContactEP20QAbstractPhysicsNodeS'
        '1_RK5QListI9QVector3DES6_S6_',
        self._addressOf(sender), self._addressOf(receiver),
        self._valueOf(positions), self._valueOf(impulses),
        self._valueOf(normals),
    )

  def controllerManager(self) -> Optional[int]:
    """
    Calls Qt's 'physx::PxControllerManager
    *QPhysicsWorld::controllerManager()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#controllerManager

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'physx::PxControllerManager *', as a
      number; None when Qt gave back no address.
    """
    #  physx::PxControllerManager *QPhysicsWorld::controllerManager()
    return self.uglySide.call(
        'ritual_ZN13QPhysicsWorld17controllerManagerEv',
    )

  def cleanupRemovedJoints(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::cleanupRemovedJoints()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#cleanupRemovedJoints
    """
    #  void QPhysicsWorld::cleanupRemovedJoints()
    self.uglySide.call('ritual_ZN13QPhysicsWorld20cleanupRemovedJointsEv')

  @overload(QVector3D)
  def gravityChanged(self, gravity: QVector3D) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::gravityChanged(QVector3D gravity)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#gravityChanged

    Parameters
    ----------

    gravity : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QPhysicsWorld::gravityChanged(QVector3D gravity)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld14gravityChangedE9QVector3D',
        self._valueOf(gravity),
    )

  @overload(bool)
  def runningChanged(self, running: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::runningChanged(bool running)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#runningChanged

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::runningChanged(bool running)
    self.uglySide.call('ritual_ZN13QPhysicsWorld14runningChangedEb', running)

  @overload(bool)
  def enableCCDChanged(self, enableCCD: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::enableCCDChanged(bool enableCCD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#enableCCDChanged

    Parameters
    ----------

    enableCCD : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::enableCCDChanged(bool enableCCD)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld16enableCCDChangedEb', enableCCD,
    )

  @overload(bool)
  def forceDebugDrawChanged(self, forceDebugDraw: bool) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::forceDebugDrawChanged(bool
    forceDebugDraw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#forceDebugDrawChanged

    Parameters
    ----------

    forceDebugDraw : bool
      Passed on as it is.
    """
    #  void QPhysicsWorld::forceDebugDrawChanged(bool forceDebugDraw)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld21forceDebugDrawChangedEb', forceDebugDraw,
    )

  @overload(float)
  def typicalLengthChanged(self, typicalLength: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::typicalLengthChanged(float
    typicalLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#typicalLengthChanged

    Parameters
    ----------

    typicalLength : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::typicalLengthChanged(float typicalLength)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld20typicalLengthChangedEf', typicalLength,
    )

  @overload(float)
  def typicalSpeedChanged(self, typicalSpeed: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::typicalSpeedChanged(float typicalSpeed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#typicalSpeedChanged

    Parameters
    ----------

    typicalSpeed : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::typicalSpeedChanged(float typicalSpeed)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld19typicalSpeedChangedEf', typicalSpeed,
    )

  @overload(float)
  def defaultDensityChanged(self, defaultDensity: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::defaultDensityChanged(float
    defaultDensity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#defaultDensityChanged

    Parameters
    ----------

    defaultDensity : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::defaultDensityChanged(float defaultDensity)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld21defaultDensityChangedEf', defaultDensity,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def viewportChanged(self, viewport: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::viewportChanged(QQuick3DNode *viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#viewportChanged

    Parameters
    ----------

    viewport : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::viewportChanged(QQuick3DNode *viewport)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld15viewportChangedEP12QQuick3DNode',
        self._addressOf(viewport),
    )

  @overload(float)
  def minimumTimestepChanged(self, minimumTimestep: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::minimumTimestepChanged(float
    minimumTimestep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#minimumTimestepChanged

    Parameters
    ----------

    minimumTimestep : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::minimumTimestepChanged(float minimumTimestep)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld22minimumTimestepChangedEf',
        minimumTimestep,
    )

  @overload(float)
  def maximumTimestepChanged(self, maxTimestep: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::maximumTimestepChanged(float
    maxTimestep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#maximumTimestepChanged

    Parameters
    ----------

    maxTimestep : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::maximumTimestepChanged(float maxTimestep)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld22maximumTimestepChangedEf', maxTimestep,
    )

  @overload(float)
  def frameDone(self, timestep: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::frameDone(float timestep)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#frameDone

    Parameters
    ----------

    timestep : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::frameDone(float timestep)
    self.uglySide.call('ritual_ZN13QPhysicsWorld9frameDoneEf', timestep)

  def sceneChanged(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::sceneChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#sceneChanged
    """
    #  void QPhysicsWorld::sceneChanged()
    self.uglySide.call('ritual_ZN13QPhysicsWorld12sceneChangedEv')

  def numThreadsChanged(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::numThreadsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#numThreadsChanged
    """
    #  void QPhysicsWorld::numThreadsChanged()
    self.uglySide.call('ritual_ZN13QPhysicsWorld17numThreadsChangedEv')

  def reportKinematicKinematicCollisionsChanged(self) -> None:
    """
    Calls Qt's 'void
    QPhysicsWorld::reportKinematicKinematicCollisionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html
    """
    #  void QPhysicsWorld::reportKinematicKinematicCollisionsChanged()
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld41reportKinematicKinematicCollisionsChange'
        'dEv',
    )

  def reportStaticKinematicCollisionsChanged(self) -> None:
    """
    Calls Qt's 'void
    QPhysicsWorld::reportStaticKinematicCollisionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html
    """
    #  void QPhysicsWorld::reportStaticKinematicCollisionsChanged()
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld38reportStaticKinematicCollisionsChangedEv',
    )

  def simulateFrame(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::simulateFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#simulateFrame
    """
    #  void QPhysicsWorld::simulateFrame()
    self.uglySide.call('ritual_ZN13QPhysicsWorld13simulateFrameEv')

  @overload(float)
  def frameFinished(self, deltaTime: float) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::frameFinished(float deltaTime)'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#frameFinished

    Parameters
    ----------

    deltaTime : float
      Passed on as it is.
    """
    #  void QPhysicsWorld::frameFinished(float deltaTime)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld13frameFinishedEf', deltaTime,
    )

  def frameFinishedDesignStudio(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::frameFinishedDesignStudio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#frameFinishedDesignStudio
    """
    #  void QPhysicsWorld::frameFinishedDesignStudio()
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld25frameFinishedDesignStudioEv',
    )

  def initPhysics(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::initPhysics()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#initPhysics
    """
    #  void QPhysicsWorld::initPhysics()
    self.uglySide.call('ritual_ZN13QPhysicsWorld11initPhysicsEv')

  def cleanupRemovedNodes(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::cleanupRemovedNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#cleanupRemovedNodes
    """
    #  void QPhysicsWorld::cleanupRemovedNodes()
    self.uglySide.call('ritual_ZN13QPhysicsWorld19cleanupRemovedNodesEv')

  def updateDebugDraw(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::updateDebugDraw()'.

    Qt's own words: https://doc.qt.io/qt-6/qphysicsworld.html#updateDebugDraw
    """
    #  void QPhysicsWorld::updateDebugDraw()
    self.uglySide.call('ritual_ZN13QPhysicsWorld15updateDebugDrawEv')

  def updateDebugDrawDesignStudio(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::updateDebugDrawDesignStudio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#updateDebugDrawDesignStudio
    """
    #  void QPhysicsWorld::updateDebugDrawDesignStudio()
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld27updateDebugDrawDesignStudioEv',
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setupDebugMaterials(self, sceneNode: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::setupDebugMaterials(QQuick3DNode
    *sceneNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#setupDebugMaterials

    Parameters
    ----------

    sceneNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPhysicsWorld::setupDebugMaterials(QQuick3DNode *sceneNode)
    self.uglySide.call(
        'ritual_ZN13QPhysicsWorld19setupDebugMaterialsEP12QQuick3DNode',
        self._addressOf(sceneNode),
    )

  def disableDebugDraw(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::disableDebugDraw()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#disableDebugDraw
    """
    #  void QPhysicsWorld::disableDebugDraw()
    self.uglySide.call('ritual_ZN13QPhysicsWorld16disableDebugDrawEv')

  def matchOrphanNodes(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::matchOrphanNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#matchOrphanNodes
    """
    #  void QPhysicsWorld::matchOrphanNodes()
    self.uglySide.call('ritual_ZN13QPhysicsWorld16matchOrphanNodesEv')

  def matchOrphanJoints(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::matchOrphanJoints()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#matchOrphanJoints
    """
    #  void QPhysicsWorld::matchOrphanJoints()
    self.uglySide.call('ritual_ZN13QPhysicsWorld17matchOrphanJointsEv')

  def findPhysicsNodes(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::findPhysicsNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#findPhysicsNodes
    """
    #  void QPhysicsWorld::findPhysicsNodes()
    self.uglySide.call('ritual_ZN13QPhysicsWorld16findPhysicsNodesEv')

  def emitContactCallbacks(self) -> None:
    """
    Calls Qt's 'void QPhysicsWorld::emitContactCallbacks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qphysicsworld.html#emitContactCallbacks
    """
    #  void QPhysicsWorld::emitContactCallbacks()
    self.uglySide.call('ritual_ZN13QPhysicsWorld20emitContactCallbacksEv')
