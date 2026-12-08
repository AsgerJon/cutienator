"""
QQuick3DXrInputManagerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrinputmanager_visionos_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DXrInputManagerPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QtQuick3DXr

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QQuaternion, QVector3D
  from . import QQuick3DXrController, QQuick3DXrHandInput
  from . import QQuick3DXrHandModel, QQuick3DXrInputManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']
  QQuick3DXrController = WAIT['QQuick3DXrController']
  QQuick3DXrHandModel = WAIT['QQuick3DXrHandModel']
  QQuick3DXrInputManager = WAIT['QQuick3DXrInputManager']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DXrInputManagerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DXrInputManagerPrivate: a plain Python object
  standing in front of one C++ QQuick3DXrInputManagerPrivate.

  C++ hands a QQuick3DXrInputManagerPrivate around as a copy, so every C++
  QQuick3DXrInputManagerPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuick3DXrInputManagerPrivate that has a ritual and
  that Python can call so far, 11 names in all: 'q_func', 'teardown',
  'isValid', 'get', 'setPosePositionAndRotation', 'registerController',
  'unregisterController', 'isPoseInUse', 'leftHandInput', 'rightHandInput',
  'setupHandModel'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQuick3DXrInputManagerPrivate that Python can read
  are attributes, 6 in all: 'q_ptr', 'm_controllers', 'm_poseUsageDirty',
  'm_handTrackingProvider', 'm_isHandTrackingSupported', 'm_initialized'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuick3DXrInputManager
    *QQuick3DXrInputManagerPrivate::q_func() const': takes in Python what
    'QQuick3DXrInputManager *QQuick3DXrInputManagerPrivate::q_func()' takes.
  - Qt's 'QQuick3DXrInputManagerPrivate::~QQuick3DXrInputManagerPrivate()':
    the destructor: Python removes its C++ QQuick3DXrInputManagerPrivate by
    it, and has no other use for it.
  - Qt's 'writes the data member ar_hand_tracking_provider_t
    QQuick3DXrInputManagerPrivate::m_handTrackingProvider': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 20 functions Qt declares: 5 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuick3DXrInputManagerPrivate is created at the first use, not by
    'QQuick3DXrInputManagerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DXrInputManagerPrivate back gives a copy the
    ritual made for Python, in a new cute QQuick3DXrInputManagerPrivate.
  - Each name of Qt's QQuick3DXrInputManagerPrivate that has no cute function
    yet, 'getPokeJointIndex', 'initHandtracking', 'prepareHandtracking',
    'processSpatialEvents', 'updateHandtracking', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQuick3DXrInputManagerPrivate, each a class
  #  in here as in C++.

  class JointCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DXrInputManagerPrivate::JointCache: a plain
    Python object standing in front of one C++
    QQuick3DXrInputManagerPrivate::JointCache.

    C++ hands a QQuick3DXrInputManagerPrivate::JointCache around as a copy,
    so every C++ QQuick3DXrInputManagerPrivate::JointCache behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DXrInputManagerPrivate::JointCache yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DXrInputManagerPrivate::JointCache that Python can read are
    attributes, 2 in all: 'positions', 'rotations'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DXrInputManagerPrivate::JointCache::~JointCache()': the
      destructor: Python removes its C++
      QQuick3DXrInputManagerPrivate::JointCache by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuick3DXrInputManagerPrivate::JointCache is created at the
      first use, not by 'QQuick3DXrInputManagerPrivate::JointCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DXrInputManagerPrivate::JointCache back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DXrInputManagerPrivate::JointCache.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DXrInputManagerPrivate::JointCache'

    #  Qt's '~QQuick3DXrInputManagerPrivate::JointCache()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuick3DXrInputManagerPrivate::JointCache behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QQuick3DXrInputManagerPrivate10JointCacheD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DXrInputManagerPrivate::JointCache,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    positions = Field()
    rotations = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @positions.GET
    def _getPositions(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QList<QVector3D>
      QQuick3DXrInputManagerPrivate::JointCache::positions' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DXrInputManagerPrivate::JointCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QVector3D>
      #      QQuick3DXrInputManagerPrivate::JointCache::positions
      address = self.uglySide.call(
          'ritual_get_29QQuick3DXrInputManagerPrivate10JointCache9positions',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    @rotations.GET
    def _getRotations(self) -> QList[QQuaternion]:
      """
      Reads Qt's data member 'QList<QQuaternion>
      QQuick3DXrInputManagerPrivate::JointCache::rotations' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DXrInputManagerPrivate::JointCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QQuaternion>
      #      QQuick3DXrInputManagerPrivate::JointCache::rotations
      address = self.uglySide.call(
          'ritual_get_29QQuick3DXrInputManagerPrivate10JointCache9rotations',
      )
      from ..QtGui import QQuaternion
      return QList[QQuaternion]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @positions.SET
    def _setPositions(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QList<QVector3D>
      QQuick3DXrInputManagerPrivate::JointCache::positions'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('positions', value, QList[QVector3D])
      #  writes the data member QList<QVector3D>
      #      QQuick3DXrInputManagerPrivate::JointCache::positions
      self.uglySide.call(
          'ritual_set_29QQuick3DXrInputManagerPrivate10JointCache9positions',
          self._valueOf(value),
      )

    @rotations.SET
    def _setRotations(self, value: QList[QQuaternion]) -> None:
      """
      Writes Qt's data member 'QList<QQuaternion>
      QQuick3DXrInputManagerPrivate::JointCache::rotations'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QQuaternion
      if isinstance(value, (list, tuple)):
        value = QList[QQuaternion](value)
      if not isinstance(value, QList[QQuaternion]):
        raise TypeException('rotations', value, QList[QQuaternion])
      #  writes the data member QList<QQuaternion>
      #      QQuick3DXrInputManagerPrivate::JointCache::rotations
      self.uglySide.call(
          'ritual_set_29QQuick3DXrInputManagerPrivate10JointCache9rotations',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> JointCache:
      """
      Gives a new QQuick3DXrInputManagerPrivate::JointCache made by Qt's copy
      constructor: a C++ QQuick3DXrInputManagerPrivate::JointCache of its
      own, which Python owns, holding what this one holds.
      """
      return QQuick3DXrInputManagerPrivate.JointCache(self)

    def __deepcopy__(self, memo: dict) -> JointCache:
      """As '__copy__': C++ copies a QQuick3DXrInputManagerPrivate::JointCache whole."""
      return QQuick3DXrInputManagerPrivate.JointCache(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DXrInputManagerPrivate::JointCache::JointCache()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate-jointcache.html
      """
      #  QQuick3DXrInputManagerPrivate::JointCache::JointCache()
      self._noteCreation(
          QQuick3DXrInputManagerPrivate.JointCache, lambda: Rituals.callFrom(
              'QtQuick3DXr',
              'ritual_ZN29QQuick3DXrInputManagerPrivate10JointCacheC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DXrInputManagerPrivate.JointCache,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DXrInputManagerPrivate::JointCache::JointCache(const
      QQuick3DXrInputManagerPrivate::JointCache &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate-jointcache.html

      Parameters
      ----------

      other : QQuick3DXrInputManagerPrivate.JointCache
        Passed on as a value: Qt reads the C++
        QQuick3DXrInputManagerPrivate::JointCache, which stays Python's own.
      """
      #  QQuick3DXrInputManagerPrivate::JointCache::JointCache(const
      #      QQuick3DXrInputManagerPrivate::JointCache &other)
      self._noteCreation(
          QQuick3DXrInputManagerPrivate.JointCache, lambda: Rituals.callFrom(
              'QtQuick3DXr',
              'ritual_ZN29QQuick3DXrInputManagerPrivate10JointCacheC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuick3DXrInputManager)
  @overload(NoneType)
  def get(
      inputManager: Optional[QQuick3DXrInputManager],
  ) -> Optional[QQuick3DXrInputManagerPrivate]:
    """
    Calls Qt's 'QQuick3DXrInputManagerPrivate
    *QQuick3DXrInputManagerPrivate::get(QQuick3DXrInputManager
    *inputManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#get

    Parameters
    ----------

    inputManager : Optional[QQuick3DXrInputManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DXrInputManagerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DXrInputManagerPrivate
    #      *QQuick3DXrInputManagerPrivate::get(QQuick3DXrInputManager
    #      *inputManager)
    address = Rituals.callFrom(
        'QtQuick3DXr',
        'ritual_ZN29QQuick3DXrInputManagerPrivate3getEP22QQuick3DXrInputMan'
        'ager',
        CuteMixin._addressOf(inputManager),
    )
    return QQuick3DXrInputManagerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrInputManagerPrivate'

  #  Qt's '~QQuick3DXrInputManagerPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DXrInputManagerPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQuick3DXrInputManagerPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DXrInputManagerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_controllers = Field()
  m_poseUsageDirty = Field()
  m_handTrackingProvider = Field()
  m_isHandTrackingSupported = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QQuick3DXrInputManager]:
    """
    Reads Qt's data member 'QQuick3DXrInputManager *
    QQuick3DXrInputManagerPrivate::q_ptr'.
    """
    #  reads the data member QQuick3DXrInputManager *
    #      QQuick3DXrInputManagerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate5q_ptr',
    )
    from . import QQuick3DXrInputManager
    return QQuick3DXrInputManager._cuteAt(address)

  @m_controllers.GET
  def _getM_controllers(self) -> QSet[QQuick3DXrController]:
    """
    Reads Qt's data member 'QSet<QQuick3DXrController *>
    QQuick3DXrInputManagerPrivate::m_controllers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DXrInputManagerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<QQuick3DXrController *>
    #      QQuick3DXrInputManagerPrivate::m_controllers
    address = self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate13m_controllers',
    )
    from . import QQuick3DXrController
    return QSet[QQuick3DXrController]._cuteInside(address, self)

  @m_poseUsageDirty.GET
  def _getM_poseUsageDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_poseUsageDirty'.
    """
    #  reads the data member bool
    #      QQuick3DXrInputManagerPrivate::m_poseUsageDirty
    return self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate16m_poseUsageDirty',
    )

  @m_handTrackingProvider.GET
  def _getM_handTrackingProvider(self) -> Optional[int]:
    """
    Reads Qt's data member 'ar_hand_tracking_provider_t
    QQuick3DXrInputManagerPrivate::m_handTrackingProvider'.
    """
    #  reads the data member ar_hand_tracking_provider_t
    #      QQuick3DXrInputManagerPrivate::m_handTrackingProvider
    return self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate22m_handTrackingProvider',
    )

  @m_isHandTrackingSupported.GET
  def _getM_isHandTrackingSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_isHandTrackingSupported'.
    """
    #  reads the data member bool
    #      QQuick3DXrInputManagerPrivate::m_isHandTrackingSupported
    return self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate25m_isHandTrackingSuppor'
        'ted',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      QQuick3DXrInputManagerPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_29QQuick3DXrInputManagerPrivate13m_initialized',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrInputManagerPrivate::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#isValid
    """
    #  bool QQuick3DXrInputManagerPrivate::isValid() const
    return self.uglySide.call(
        'ritual_ZNK29QQuick3DXrInputManagerPrivate7isValidEv',
    )

  def leftHandInput(self) -> Optional[QQuick3DXrHandInput]:
    """
    Calls Qt's 'QQuick3DXrHandInput
    *QQuick3DXrInputManagerPrivate::leftHandInput() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#leftHandInput

    Returns
    -------

    Optional[QQuick3DXrHandInput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DXrHandInput *QQuick3DXrInputManagerPrivate::leftHandInput()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK29QQuick3DXrInputManagerPrivate13leftHandInputEv',
    )
    from . import QQuick3DXrHandInput
    return QQuick3DXrHandInput._cuteAt(address)

  def rightHandInput(self) -> Optional[QQuick3DXrHandInput]:
    """
    Calls Qt's 'QQuick3DXrHandInput
    *QQuick3DXrInputManagerPrivate::rightHandInput() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#rightHandInput

    Returns
    -------

    Optional[QQuick3DXrHandInput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DXrHandInput *QQuick3DXrInputManagerPrivate::rightHandInput()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK29QQuick3DXrInputManagerPrivate14rightHandInputEv',
    )
    from . import QQuick3DXrHandInput
    return QQuick3DXrHandInput._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QQuick3DXrInputManager) -> None:
    """
    Writes Qt's data member 'QQuick3DXrInputManager *
    QQuick3DXrInputManagerPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DXrInputManager
    if not isinstance(value, (QQuick3DXrInputManager, NoneType)):
      raise TypeException('q_ptr', value, QQuick3DXrInputManager, NoneType)
    #  writes the data member QQuick3DXrInputManager *
    #      QQuick3DXrInputManagerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_29QQuick3DXrInputManagerPrivate5q_ptr',
        self._addressOf(value),
    )

  @m_controllers.SET
  def _setM_controllers(self, value: QSet[QQuick3DXrController]) -> None:
    """
    Writes Qt's data member 'QSet<QQuick3DXrController *>
    QQuick3DXrInputManagerPrivate::m_controllers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuick3DXrController
    if isinstance(value, (list, tuple)):
      value = QSet[QQuick3DXrController](value)
    if not isinstance(value, QSet[QQuick3DXrController]):
      raise TypeException('m_controllers', value, QSet[QQuick3DXrController])
    #  writes the data member QSet<QQuick3DXrController *>
    #      QQuick3DXrInputManagerPrivate::m_controllers
    self.uglySide.call(
        'ritual_set_29QQuick3DXrInputManagerPrivate13m_controllers',
        self._valueOf(value),
    )

  @m_poseUsageDirty.SET
  def _setM_poseUsageDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_poseUsageDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_poseUsageDirty', value, bool)
    #  writes the data member bool
    #      QQuick3DXrInputManagerPrivate::m_poseUsageDirty
    self.uglySide.call(
        'ritual_set_29QQuick3DXrInputManagerPrivate16m_poseUsageDirty',
        value,
    )

  @m_isHandTrackingSupported.SET
  def _setM_isHandTrackingSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_isHandTrackingSupported'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isHandTrackingSupported', value, bool)
    #  writes the data member bool
    #      QQuick3DXrInputManagerPrivate::m_isHandTrackingSupported
    self.uglySide.call(
        'ritual_set_29QQuick3DXrInputManagerPrivate25m_isHandTrackingSuppor'
        'ted',
        value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DXrInputManagerPrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      QQuick3DXrInputManagerPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_29QQuick3DXrInputManagerPrivate13m_initialized', value,
    )

  @overload(
      QtQuick3DXr.Handedness, QtQuick3DXr.HandPoseSpace, QVector3D,
      QQuaternion,
  )
  def setPosePositionAndRotation(
      self,
      handedness: QtQuick3DXr.Handedness,
      poseSpace: QtQuick3DXr.HandPoseSpace,
      position: QVector3D,
      rotation: QQuaternion,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DXrInputManagerPrivate::setPosePositionAndRotation(Handedness
    handedness, HandPoseSpace poseSpace, const QVector3D &position, const
    QQuaternion &rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html

    Parameters
    ----------

    handedness : QtQuick3DXr.Handedness
      Passed on as its number.

    poseSpace : QtQuick3DXr.HandPoseSpace
      Passed on as its number.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QQuick3DXrInputManagerPrivate::setPosePositionAndRotation(
    #      Handedness handedness, HandPoseSpace poseSpace, const QVector3D
    #      &position, const QQuaternion &rotation)
    self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate26setPosePositionAndRotati'
        'onEN11QtQuick3DXr10HandednessENS0_13HandPoseSpaceERK9QVector3DRK11'
        'QQuaternion',
        handedness.value, poseSpace.value, self._valueOf(position),
        self._valueOf(rotation),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DXrInputManagerPrivate:
    """
    Gives a new QQuick3DXrInputManagerPrivate made by Qt's copy constructor:
    a C++ QQuick3DXrInputManagerPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DXrInputManagerPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DXrInputManagerPrivate:
    """As '__copy__': C++ copies a QQuick3DXrInputManagerPrivate whole."""
    return QQuick3DXrInputManagerPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuick3DXrInputManager)
  def __init__(self, manager: QQuick3DXrInputManager) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DXrInputManagerPrivate::QQuick3DXrInputManagerPrivate(
    QQuick3DXrInputManager &manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html

    Parameters
    ----------

    manager : QQuick3DXrInputManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QQuick3DXrInputManagerPrivate::QQuick3DXrInputManagerPrivate(
    #      QQuick3DXrInputManager &manager)
    self._noteCreation(
        QQuick3DXrInputManagerPrivate, lambda: Rituals.callFrom(
            'QtQuick3DXr',
            'ritual_ZN29QQuick3DXrInputManagerPrivateC1ER22QQuick3DXrInputM'
            'anager',
            self._addressOf(manager),
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DXrInputManagerPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DXrInputManagerPrivate::QQuick3DXrInputManagerPrivate(const
    QQuick3DXrInputManagerPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html

    Parameters
    ----------

    other : QQuick3DXrInputManagerPrivate
      Passed on as a value: Qt reads the C++ QQuick3DXrInputManagerPrivate,
      which stays Python's own.
    """
    #  QQuick3DXrInputManagerPrivate::QQuick3DXrInputManagerPrivate(const
    #      QQuick3DXrInputManagerPrivate &other)
    self._noteCreation(
        QQuick3DXrInputManagerPrivate, lambda: Rituals.callFrom(
            'QtQuick3DXr', 'ritual_ZN29QQuick3DXrInputManagerPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QQuick3DXrInputManager]:
    """
    Calls Qt's 'QQuick3DXrInputManager
    *QQuick3DXrInputManagerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#q_func

    Returns
    -------

    Optional[QQuick3DXrInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DXrInputManager *QQuick3DXrInputManagerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate6q_funcEv',
    )
    from . import QQuick3DXrInputManager
    return QQuick3DXrInputManager._cuteAt(address)

  def teardown(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputManagerPrivate::teardown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#teardown
    """
    #  void QQuick3DXrInputManagerPrivate::teardown()
    self.uglySide.call('ritual_ZN29QQuick3DXrInputManagerPrivate8teardownEv')

  @overload(QQuick3DXrController)
  @overload(NoneType)
  def registerController(
      self,
      controller: Optional[QQuick3DXrController],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DXrInputManagerPrivate::registerController(QQuick3DXrController
    *controller)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html

    Parameters
    ----------

    controller : Optional[QQuick3DXrController]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DXrInputManagerPrivate::registerController(
    #      QQuick3DXrController *controller)
    self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate18registerControllerEP20QQ'
        'uick3DXrController',
        self._addressOf(controller),
    )

  @overload(QQuick3DXrController)
  @overload(NoneType)
  def unregisterController(
      self,
      controller: Optional[QQuick3DXrController],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DXrInputManagerPrivate::unregisterController(QQuick3DXrController
    *controller)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html

    Parameters
    ----------

    controller : Optional[QQuick3DXrController]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DXrInputManagerPrivate::unregisterController(
    #      QQuick3DXrController *controller)
    self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate20unregisterControllerEP20'
        'QQuick3DXrController',
        self._addressOf(controller),
    )

  @overload(QtQuick3DXr.Handedness, QtQuick3DXr.HandPoseSpace)
  def isPoseInUse(
      self,
      handedness: QtQuick3DXr.Handedness,
      poseSpace: QtQuick3DXr.HandPoseSpace,
  ) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrInputManagerPrivate::isPoseInUse(Handedness
    handedness, HandPoseSpace poseSpace)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#isPoseInUse

    Parameters
    ----------

    handedness : QtQuick3DXr.Handedness
      Passed on as its number.

    poseSpace : QtQuick3DXr.HandPoseSpace
      Passed on as its number.
    """
    #  bool QQuick3DXrInputManagerPrivate::isPoseInUse(Handedness handedness,
    #      HandPoseSpace poseSpace)
    return self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate11isPoseInUseEN11QtQuick3D'
        'Xr10HandednessENS0_13HandPoseSpaceE',
        handedness.value, poseSpace.value,
    )

  @overload(QQuick3DXrHandModel)
  @overload(NoneType)
  def setupHandModel(self, model: Optional[QQuick3DXrHandModel]) -> None:
    """
    Calls Qt's 'void
    QQuick3DXrInputManagerPrivate::setupHandModel(QQuick3DXrHandModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputmanagerprivate.html#setupHandModel

    Parameters
    ----------

    model : Optional[QQuick3DXrHandModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DXrInputManagerPrivate::setupHandModel(QQuick3DXrHandModel
    #      *model)
    self.uglySide.call(
        'ritual_ZN29QQuick3DXrInputManagerPrivate14setupHandModelEP19QQuick'
        '3DXrHandModel',
        self._addressOf(model),
    )

  @staticmethod
  def getPokeJointIndex(*__, **_) -> Never:
    """
    Qt's 'qsizetype QQuick3DXrInputManagerPrivate::getPokeJointIndex()
    const': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputManagerPrivate.getPokeJointIndex' has no cute "
        "function yet. Qt's 'qsizetype "
        "QQuick3DXrInputManagerPrivate::getPokeJointIndex() const': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def initHandtracking(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputManagerPrivate::initHandtracking()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputManagerPrivate.initHandtracking' has no cute "
        "function yet. Qt's 'void "
        "QQuick3DXrInputManagerPrivate::initHandtracking()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def prepareHandtracking(*__, **_) -> Never:
    """
    Qt's 'void
    QQuick3DXrInputManagerPrivate::prepareHandtracking(ar_data_providers_t
    dataProviders)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputManagerPrivate.prepareHandtracking' has no cute "
        "function yet. Qt's 'void "
        "QQuick3DXrInputManagerPrivate::prepareHandtracking(ar_data_provider"
        "s_t dataProviders)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def processSpatialEvents(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputManagerPrivate::processSpatialEvents(const
    QQuick3DViewport &vrViewport, const QJsonObject &events)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputManagerPrivate.processSpatialEvents' has no cute "
        "function yet. Qt's 'void "
        "QQuick3DXrInputManagerPrivate::processSpatialEvents(const "
        "QQuick3DViewport &vrViewport, const QJsonObject &events)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def updateHandtracking(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputManagerPrivate::updateHandtracking()': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputManagerPrivate.updateHandtracking' has no cute "
        "function yet. Qt's 'void "
        "QQuick3DXrInputManagerPrivate::updateHandtracking()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
