"""
QGestureManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesturemanager_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGestureManager to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QGesture, QGestureRecognizer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGesture = WAIT['QGesture']
  QGestureRecognizer = WAIT['QGestureRecognizer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGestureManager(QObject):
  """
  The cute side of Qt's QGestureManager: a plain Python object standing in
  front of one C++ QGestureManager.

  It is built on the cute 'QObject', as Qt's QGestureManager is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGestureManager that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'registerGestureRecognizer',
  'unregisterGestureRecognizer', 'cleanupCachedGestures', 'recycle',
  'cleanupGesturesForRemovedRecognizer', 'getGestureTargets'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QGestureManager that Python can read are
  attributes, 7 in all: 'm_activeGestures', 'm_maybeGestures',
  'm_gestureToRecognizer', 'm_gestureOwners', 'm_lastCustomGestureId',
  'm_deletedRecognizers', 'm_gesturesToDelete'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGestureManager::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QGestureManager::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QGestureManager::~QGestureManager()': the destructor: Python never
    removes a C++ QGestureManager.

  What has no ritual
  ------------------

  13 of the 23 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 5 leans on
  'QGestureManager; 2 not a gap; 1 leans on 'QWidgetWindow.

  What to expect
  --------------

  - The C++ QGestureManager is created at the first use, not by
    'QGestureManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGestureManager.
  - Qt tells when it has removed the C++ QGestureManager. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QGestureManager that has no cute function yet,
    '__init__', 'cancelGesturesForChildren', 'deliverEvents', 'filterEvent',
    'filterEventThroughContexts', 'gesturePending', 'getState', 'instance',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QGestureManager, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class InstanceCreation(CuteNum):
    """
    The enum 'QGestureManager::InstanceCreation' of Qt, with the 2 names Qt
    gives in it.
    """

    ForceCreation = Kee[int](0)
    DontForceCreation = Kee[int](1)

  #  The classes Qt writes inside QGestureManager, each a class in here as in
  #  C++.

  class ObjectGesture(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGestureManager::ObjectGesture: a plain Python
    object standing in front of one C++ QGestureManager::ObjectGesture.

    C++ hands a QGestureManager::ObjectGesture around as a copy, so every C++
    QGestureManager::ObjectGesture behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QGestureManager::ObjectGesture that has a ritual
    and that Python can call so far, 1 name in all: '__lt__'. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QGestureManager::ObjectGesture that Python can read are attributes, 2 in
    all: 'object', 'gesture'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGestureManager::ObjectGesture::ObjectGesture(QObject *o, const
      Qt::GestureType &g)': names 'Qt::GestureType', which has no cute class
      yet.
    - Qt's 'QGestureManager::ObjectGesture::~ObjectGesture()': the
      destructor: Python removes its C++ QGestureManager::ObjectGesture by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QGestureManager::ObjectGesture is created at the first use, not
      by 'QGestureManager::ObjectGesture(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGestureManager::ObjectGesture back gives a copy
      the ritual made for Python, in a new cute
      QGestureManager::ObjectGesture.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGestureManager::ObjectGesture'

    #  Qt's '~QGestureManager::ObjectGesture()'. Naming it makes this a value
    #  class: Python owns every C++ QGestureManager::ObjectGesture behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QGestureManager13ObjectGestureD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGestureManager::ObjectGesture, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    object = Field()
    gesture = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QGestureManager::ObjectGesture::object'.
      """
      #  reads the data member QObject *
      #      QGestureManager::ObjectGesture::object
      address = self.uglySide.call(
          'ritual_get_15QGestureManager13ObjectGesture6object',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @gesture.GET
    def _getGesture(self) -> Qt.GestureType:
      """
      Reads Qt's data member 'Qt::GestureType
      QGestureManager::ObjectGesture::gesture'.
      """
      #  reads the data member Qt::GestureType
      #      QGestureManager::ObjectGesture::gesture
      return Qt.GestureType(self.uglySide.call(
          'ritual_get_15QGestureManager13ObjectGesture7gesture',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QGestureManager::ObjectGesture::object'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('object', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QGestureManager::ObjectGesture::object
      self.uglySide.call(
          'ritual_set_15QGestureManager13ObjectGesture6object',
          self._addressOf(value, 'QObject'),
      )

    @gesture.SET
    def _setGesture(self, value: Qt.GestureType) -> None:
      """
      Writes Qt's data member 'Qt::GestureType
      QGestureManager::ObjectGesture::gesture'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.GestureType):
        raise TypeException('gesture', value, Qt.GestureType)
      #  writes the data member Qt::GestureType
      #      QGestureManager::ObjectGesture::gesture
      self.uglySide.call(
          'ritual_set_15QGestureManager13ObjectGesture7gesture', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectGesture:
      """
      Gives a new QGestureManager::ObjectGesture made by Qt's copy
      constructor: a C++ QGestureManager::ObjectGesture of its own, which
      Python owns, holding what this one holds.
      """
      return QGestureManager.ObjectGesture(self)

    def __deepcopy__(self, memo: dict) -> ObjectGesture:
      """As '__copy__': C++ copies a QGestureManager::ObjectGesture whole."""
      return QGestureManager.ObjectGesture(self)

    @overload(THIS)
    def __lt__(self, rhs: QGestureManager.ObjectGesture) -> bool:
      """
      Calls Qt's 'bool QGestureManager::ObjectGesture::operator<(const
      ObjectGesture &rhs) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgesturemanager-objectgesture.html#operator<

      Parameters
      ----------

      rhs : QGestureManager.ObjectGesture
        Passed on as a value: Qt reads the C++
        QGestureManager::ObjectGesture, which stays Python's own.
      """
      #  bool QGestureManager::ObjectGesture::operator<(const ObjectGesture
      #      &rhs) const
      return self.uglySide.call(
          'ritual_ZNK15QGestureManager13ObjectGestureltERKS0_',
          self._valueOf(rhs),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QGestureManager.ObjectGesture) -> None:
      """
      Notes what was given, for Qt's
      'QGestureManager::ObjectGesture::ObjectGesture(const
      QGestureManager::ObjectGesture &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgesturemanager-objectgesture.html#ObjectGesture

      Parameters
      ----------

      other : QGestureManager.ObjectGesture
        Passed on as a value: Qt reads the C++
        QGestureManager::ObjectGesture, which stays Python's own.
      """
      #  QGestureManager::ObjectGesture::ObjectGesture(const
      #      QGestureManager::ObjectGesture &other)
      self._noteCreation(
          QGestureManager.ObjectGesture, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN15QGestureManager13ObjectGestureC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGestureManager'

  #  A C++ QGestureManager Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGestureManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGestureManager, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_activeGestures = Field()
  m_maybeGestures = Field()
  m_gestureToRecognizer = Field()
  m_gestureOwners = Field()
  m_lastCustomGestureId = Field()
  m_deletedRecognizers = Field()
  m_gesturesToDelete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_activeGestures.GET
  def _getM_activeGestures(self) -> QSet[QGesture]:
    """
    Reads Qt's data member 'QSet<QGesture *>
    QGestureManager::m_activeGestures' in place: what it gives stands for the
    member itself, and a change made through it changes this QGestureManager.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGesture *>
    #      QGestureManager::m_activeGestures
    address = self.uglySide.call(
        'ritual_get_15QGestureManager16m_activeGestures',
    )
    from . import QGesture
    return QSet[QGesture]._cuteInside(address, self)

  @m_maybeGestures.GET
  def _getM_maybeGestures(self) -> QSet[QGesture]:
    """
    Reads Qt's data member 'QSet<QGesture *>
    QGestureManager::m_maybeGestures' in place: what it gives stands for the
    member itself, and a change made through it changes this QGestureManager.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGesture *>
    #      QGestureManager::m_maybeGestures
    address = self.uglySide.call(
        'ritual_get_15QGestureManager15m_maybeGestures',
    )
    from . import QGesture
    return QSet[QGesture]._cuteInside(address, self)

  @m_gestureToRecognizer.GET
  def _getM_gestureToRecognizer(self) -> QHash[QGesture, QGestureRecognizer]:
    """
    Reads Qt's data member 'QHash<QGesture *, QGestureRecognizer *>
    QGestureManager::m_gestureToRecognizer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGestureManager. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGesture *, QGestureRecognizer *>
    #      QGestureManager::m_gestureToRecognizer
    address = self.uglySide.call(
        'ritual_get_15QGestureManager21m_gestureToRecognizer',
    )
    from . import QGestureRecognizer
    return QHash[QGesture, QGestureRecognizer]._cuteInside(address, self)

  @m_gestureOwners.GET
  def _getM_gestureOwners(self) -> QHash[QGesture, QObject]:
    """
    Reads Qt's data member 'QHash<QGesture *, QObject *>
    QGestureManager::m_gestureOwners' in place: what it gives stands for the
    member itself, and a change made through it changes this QGestureManager.
    It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGesture *, QObject *>
    #      QGestureManager::m_gestureOwners
    address = self.uglySide.call(
        'ritual_get_15QGestureManager15m_gestureOwners',
    )
    return QHash[QGesture, QObject]._cuteInside(address, self)

  @m_lastCustomGestureId.GET
  def _getM_lastCustomGestureId(self) -> int:
    """
    Reads Qt's data member 'int QGestureManager::m_lastCustomGestureId'.
    """
    #  reads the data member int QGestureManager::m_lastCustomGestureId
    return self.uglySide.call(
        'ritual_get_15QGestureManager21m_lastCustomGestureId',
    )

  @m_deletedRecognizers.GET
  def _getM_deletedRecognizers(self) -> QHash[QGesture, QGestureRecognizer]:
    """
    Reads Qt's data member 'QHash<QGesture *, QGestureRecognizer *>
    QGestureManager::m_deletedRecognizers' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGestureManager. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGesture *, QGestureRecognizer *>
    #      QGestureManager::m_deletedRecognizers
    address = self.uglySide.call(
        'ritual_get_15QGestureManager20m_deletedRecognizers',
    )
    from . import QGestureRecognizer
    return QHash[QGesture, QGestureRecognizer]._cuteInside(address, self)

  @m_gesturesToDelete.GET
  def _getM_gesturesToDelete(self) -> QSet[QGesture]:
    """
    Reads Qt's data member 'QSet<QGesture *>
    QGestureManager::m_gesturesToDelete' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGestureManager. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGesture *>
    #      QGestureManager::m_gesturesToDelete
    address = self.uglySide.call(
        'ritual_get_15QGestureManager18m_gesturesToDelete',
    )
    from . import QGesture
    return QSet[QGesture]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGestureManager::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgesturemanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGestureManager::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QGestureManager10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_activeGestures.SET
  def _setM_activeGestures(self, value: QSet[QGesture]) -> None:
    """
    Writes Qt's data member 'QSet<QGesture *>
    QGestureManager::m_activeGestures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGesture
    if isinstance(value, (list, tuple)):
      value = QSet[QGesture](value)
    if not isinstance(value, QSet[QGesture]):
      raise TypeException('m_activeGestures', value, QSet[QGesture])
    #  writes the data member QSet<QGesture *>
    #      QGestureManager::m_activeGestures
    self.uglySide.call(
        'ritual_set_15QGestureManager16m_activeGestures',
        self._valueOf(value),
    )

  @m_maybeGestures.SET
  def _setM_maybeGestures(self, value: QSet[QGesture]) -> None:
    """
    Writes Qt's data member 'QSet<QGesture *>
    QGestureManager::m_maybeGestures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGesture
    if isinstance(value, (list, tuple)):
      value = QSet[QGesture](value)
    if not isinstance(value, QSet[QGesture]):
      raise TypeException('m_maybeGestures', value, QSet[QGesture])
    #  writes the data member QSet<QGesture *>
    #      QGestureManager::m_maybeGestures
    self.uglySide.call(
        'ritual_set_15QGestureManager15m_maybeGestures',
        self._valueOf(value),
    )

  @m_gestureToRecognizer.SET
  def _setM_gestureToRecognizer(
      self,
      value: QHash[QGesture, QGestureRecognizer],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGesture *, QGestureRecognizer *>
    QGestureManager::m_gestureToRecognizer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGestureRecognizer
    if isinstance(value, (list, tuple)):
      value = QHash[QGesture, QGestureRecognizer](value)
    if not isinstance(value, QHash[QGesture, QGestureRecognizer]):
      raise TypeException(
          'm_gestureToRecognizer', value, QHash[QGesture, QGestureRecognizer])
    #  writes the data member QHash<QGesture *, QGestureRecognizer *>
    #      QGestureManager::m_gestureToRecognizer
    self.uglySide.call(
        'ritual_set_15QGestureManager21m_gestureToRecognizer',
        self._valueOf(value),
    )

  @m_gestureOwners.SET
  def _setM_gestureOwners(self, value: QHash[QGesture, QObject]) -> None:
    """
    Writes Qt's data member 'QHash<QGesture *, QObject *>
    QGestureManager::m_gestureOwners'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[QGesture, QObject](value)
    if not isinstance(value, QHash[QGesture, QObject]):
      raise TypeException('m_gestureOwners', value, QHash[QGesture, QObject])
    #  writes the data member QHash<QGesture *, QObject *>
    #      QGestureManager::m_gestureOwners
    self.uglySide.call(
        'ritual_set_15QGestureManager15m_gestureOwners',
        self._valueOf(value),
    )

  @m_lastCustomGestureId.SET
  def _setM_lastCustomGestureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGestureManager::m_lastCustomGestureId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastCustomGestureId', value, int)
    #  writes the data member int QGestureManager::m_lastCustomGestureId
    self.uglySide.call(
        'ritual_set_15QGestureManager21m_lastCustomGestureId', value,
    )

  @m_deletedRecognizers.SET
  def _setM_deletedRecognizers(
      self,
      value: QHash[QGesture, QGestureRecognizer],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGesture *, QGestureRecognizer *>
    QGestureManager::m_deletedRecognizers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGestureRecognizer
    if isinstance(value, (list, tuple)):
      value = QHash[QGesture, QGestureRecognizer](value)
    if not isinstance(value, QHash[QGesture, QGestureRecognizer]):
      raise TypeException(
          'm_deletedRecognizers', value, QHash[QGesture, QGestureRecognizer])
    #  writes the data member QHash<QGesture *, QGestureRecognizer *>
    #      QGestureManager::m_deletedRecognizers
    self.uglySide.call(
        'ritual_set_15QGestureManager20m_deletedRecognizers',
        self._valueOf(value),
    )

  @m_gesturesToDelete.SET
  def _setM_gesturesToDelete(self, value: QSet[QGesture]) -> None:
    """
    Writes Qt's data member 'QSet<QGesture *>
    QGestureManager::m_gesturesToDelete'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGesture
    if isinstance(value, (list, tuple)):
      value = QSet[QGesture](value)
    if not isinstance(value, QSet[QGesture]):
      raise TypeException('m_gesturesToDelete', value, QSet[QGesture])
    #  writes the data member QSet<QGesture *>
    #      QGestureManager::m_gesturesToDelete
    self.uglySide.call(
        'ritual_set_15QGestureManager18m_gesturesToDelete',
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
    Qt's 'QGestureManager::QGestureManager(QObject *parent)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'panTouchPoints'.
    """
    raise NotImplementedError(
        "'QGestureManager.__init__' has no cute function yet. Qt's "
        "'QGestureManager::QGestureManager(QObject *parent)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'panTouchPoints'."
    )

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

  @overload(QGestureRecognizer)
  @overload(NoneType)
  def registerGestureRecognizer(
      self,
      recognizer: Optional[QGestureRecognizer],
  ) -> Qt.GestureType:
    """
    Calls Qt's 'Qt::GestureType
    QGestureManager::registerGestureRecognizer(QGestureRecognizer
    *recognizer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgesturemanager.html#registerGestureRecognizer

    Parameters
    ----------

    recognizer : Optional[QGestureRecognizer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.GestureType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.GestureType(number)'
      gives.
    """
    #  Qt::GestureType
    #      QGestureManager::registerGestureRecognizer(QGestureRecognizer
    #      *recognizer)
    return Qt.GestureType(self.uglySide.call(
        'ritual_ZN15QGestureManager25registerGestureRecognizerEP18QGestureR'
        'ecognizer',
        self._addressOf(recognizer, 'QGestureRecognizer'),
    ))

  @overload(Qt.GestureType)
  def unregisterGestureRecognizer(self, type: Qt.GestureType) -> None:
    """
    Calls Qt's 'void
    QGestureManager::unregisterGestureRecognizer(Qt::GestureType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgesturemanager.html#unregisterGestureRecognizer

    Parameters
    ----------

    type : Qt.GestureType
      Passed on as its number.
    """
    #  void QGestureManager::unregisterGestureRecognizer(Qt::GestureType
    #      type)
    self.uglySide.call(
        'ritual_ZN15QGestureManager27unregisterGestureRecognizerEN2Qt11Gest'
        'ureTypeE',
        type.value,
    )

  @overload(QObject, Qt.GestureType)
  @overload(NoneType, Qt.GestureType)
  def cleanupCachedGestures(
      self,
      target: Optional[QObject],
      type: Qt.GestureType,
  ) -> None:
    """
    Calls Qt's 'void QGestureManager::cleanupCachedGestures(QObject *target,
    Qt::GestureType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgesturemanager.html#cleanupCachedGestures

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.GestureType
      Passed on as its number.
    """
    #  void QGestureManager::cleanupCachedGestures(QObject *target,
    #      Qt::GestureType type)
    self.uglySide.call(
        'ritual_ZN15QGestureManager21cleanupCachedGesturesEP7QObjectN2Qt11G'
        'estureTypeE',
        self._addressOf(target, 'QObject'), type.value,
    )

  @overload(QGesture)
  @overload(NoneType)
  def recycle(self, gesture: Optional[QGesture]) -> None:
    """
    Calls Qt's 'void QGestureManager::recycle(QGesture *gesture)'.

    Qt's own words: https://doc.qt.io/qt-6/qgesturemanager.html#recycle

    Parameters
    ----------

    gesture : Optional[QGesture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGestureManager::recycle(QGesture *gesture)
    self.uglySide.call(
        'ritual_ZN15QGestureManager7recycleEP8QGesture',
        self._addressOf(gesture),
    )

  @overload(QGesture)
  @overload(NoneType)
  def cleanupGesturesForRemovedRecognizer(
      self,
      gesture: Optional[QGesture],
  ) -> None:
    """
    Calls Qt's 'void
    QGestureManager::cleanupGesturesForRemovedRecognizer(QGesture *gesture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgesturemanager.html

    Parameters
    ----------

    gesture : Optional[QGesture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGestureManager::cleanupGesturesForRemovedRecognizer(QGesture
    #      *gesture)
    self.uglySide.call(
        'ritual_ZN15QGestureManager35cleanupGesturesForRemovedRecognizerEP8'
        'QGesture',
        self._addressOf(gesture),
    )

  @overload(QSet[QGesture], object, object)
  def getGestureTargets(
      self,
      gestures: QSet[QGesture],
      conflicts: object,
      normal: object,
  ) -> None:
    """
    Calls Qt's 'void QGestureManager::getGestureTargets(const QSet<QGesture
    *> &gestures, QHash<QWidget *, QList<QGesture *>> *conflicts,
    QHash<QWidget *, QList<QGesture *>> *normal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgesturemanager.html#getGestureTargets

    Parameters
    ----------

    gestures : QSet[QGesture]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.

    conflicts : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    normal : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QGestureManager::getGestureTargets(const QSet<QGesture *>
    #      &gestures, QHash<QWidget *, QList<QGesture *>> *conflicts,
    #      QHash<QWidget *, QList<QGesture *>> *normal)
    conflicts = self._memoryOf(conflicts, ctypes.c_void_p, True)
    normal = self._memoryOf(normal, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN15QGestureManager17getGestureTargetsERK4QSetIP8QGestureEP'
        '5QHashIP7QWidget5QListIS2_EESC_',
        self._valueOf(gestures), conflicts[0], normal[0],
    )

  @staticmethod
  def cancelGesturesForChildren(*__, **_) -> Never:
    """
    Qt's 'void QGestureManager::cancelGesturesForChildren(QGesture
    *originatingGesture)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: unknown type name
    'lcGestureManager'; did you mean 'QGestureManager'?.
    """
    raise NotImplementedError(
        "'QGestureManager.cancelGesturesForChildren' has no cute function "
        "yet. Qt's 'void "
        "QGestureManager::cancelGesturesForChildren(QGesture "
        "*originatingGesture)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: unknown "
        "type name 'lcGestureManager'; did you mean 'QGestureManager'?.")

  @staticmethod
  def deliverEvents(*__, **_) -> Never:
    """
    Qt's 'void QGestureManager::deliverEvents(const QSet<QGesture *>
    &gestures, QSet<QGesture *> *undeliveredGestures)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'lcGestureManager'; did you mean
    'QGestureManager'?.
    """
    raise NotImplementedError(
        "'QGestureManager.deliverEvents' has no cute function yet. Qt's "
        "'void QGestureManager::deliverEvents(const QSet<QGesture *> "
        "&gestures, QSet<QGesture *> *undeliveredGestures)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'lcGestureManager'; did you "
        "mean 'QGestureManager'?.")

  @staticmethod
  def filterEvent(*__, **_) -> Never:
    """
    - Qt's 'bool QGestureManager::filterEvent(QObject *receiver, QEvent
      *event)': leans on 'QWidgetWindow::staticMetaObject', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'bool QGestureManager::filterEvent(QWidget *receiver, QEvent
      *event)': leans on
      'QGestureManager::filterEventThroughContexts(QMultiMap<QObject*,
      Qt::GestureType> const&, QEvent*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'bool QGestureManager::filterEvent(QGraphicsObject *receiver,
      QEvent *event)': leans on
      'QGestureManager::filterEventThroughContexts(QMultiMap<QObject*,
      Qt::GestureType> const&, QEvent*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGestureManager.filterEvent' has no cute function yet. Qt's 'bool "
        "QGestureManager::filterEvent(QObject *receiver, QEvent *event)': "
        "leans on 'QWidgetWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'bool QGestureManager::filterEvent(QWidget *receiver, "
        "QEvent *event)': leans on "
        "'QGestureManager::filterEventThroughContexts(QMultiMap<QObject*, "
        "Qt::GestureType> const&, QEvent*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'bool QGestureManager::filterEvent(QGraphicsObject "
        "*receiver, QEvent *event)': leans on "
        "'QGestureManager::filterEventThroughContexts(QMultiMap<QObject*, "
        "Qt::GestureType> const&, QEvent*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def filterEventThroughContexts(*__, **_) -> Never:
    """
    Qt's 'bool QGestureManager::filterEventThroughContexts(const
    QMultiMap<QObject *, Qt::GestureType> &contexts, QEvent *event)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcGestureManager'; did you mean
    'QGestureManager'?.
    """
    raise NotImplementedError(
        "'QGestureManager.filterEventThroughContexts' has no cute function "
        "yet. Qt's 'bool QGestureManager::filterEventThroughContexts(const "
        "QMultiMap<QObject *, Qt::GestureType> &contexts, QEvent *event)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name "
        "'lcGestureManager'; did you mean 'QGestureManager'?.")

  @staticmethod
  def gesturePending(*__, **_) -> Never:
    """
    Qt's 'bool QGestureManager::gesturePending(QObject *o)': leans on
    'QGestureManager::QGestureManager(QObject*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGestureManager.gesturePending' has no cute function yet. Qt's "
        "'bool QGestureManager::gesturePending(QObject *o)': leans on "
        "'QGestureManager::QGestureManager(QObject*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def getState(*__, **_) -> Never:
    """
    Qt's 'QGesture *QGestureManager::getState(QObject *widget,
    QGestureRecognizer *recognizer, Qt::GestureType gesture)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcGestureManager'; did you
    mean 'QGestureManager'?.
    """
    raise NotImplementedError(
        "'QGestureManager.getState' has no cute function yet. Qt's "
        "'QGesture *QGestureManager::getState(QObject *widget, "
        "QGestureRecognizer *recognizer, Qt::GestureType gesture)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'lcGestureManager'; did you mean 'QGestureManager'?.")

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QGestureManager *QGestureManager::instance(InstanceCreation ic)':
    leans on 'QGestureManager::QGestureManager(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QGestureManager.instance' has no cute function yet. Qt's "
        "'QGestureManager *QGestureManager::instance(InstanceCreation ic)': "
        "leans on 'QGestureManager::QGestureManager(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
