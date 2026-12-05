"""
QObjectRegistrySingleton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistrysingleton_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QObjectRegistrySingleton to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQml import QQmlEngine, QQmlGuardImpl
  from . import QAbstractObjectRegistryRefPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractObjectRegistryRefPrivate = WAIT['QAbstractObjectRegistryRefPrivate']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObjectRegistrySingleton(QObject):
  """
  The cute side of Qt's QObjectRegistrySingleton: a plain Python object
  standing in front of one C++ QObjectRegistrySingleton.

  It is built on the cute 'QObject', as Qt's QObjectRegistrySingleton is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QObjectRegistrySingleton that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr', 'registerRef',
  'deregisterRef', 'add', 'remove', 'objects', 'registryForObject',
  'registryForEngine', 'notifyRefs'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QObjectRegistrySingleton::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QObjectRegistrySingleton::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QObjectRegistrySingleton::qt_qmlMarker_singleton()': one of
    Qt's own inner workings.
  - Qt's 'QObjectRegistrySingleton::~QObjectRegistrySingleton()': the
    destructor: Python never removes a C++ QObjectRegistrySingleton.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QObjectRegistrySingleton is created at the first use, not by
    'QObjectRegistrySingleton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObjectRegistrySingleton.
  - Qt tells when it has removed the C++ QObjectRegistrySingleton. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QObjectRegistrySingleton, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Notification(CuteNum, scoped=True):
    """
    The enum 'QObjectRegistrySingleton::Notification' of Qt, with the 2 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    ObjectAdded = Kee[int](0)
    ObjectRemoved = Kee[int](1)

  class QmlIsSingleton(CuteNum, scoped=True):
    """
    The enum 'QObjectRegistrySingleton::QmlIsSingleton' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  #  The classes Qt writes inside QObjectRegistrySingleton, each a class in
  #  here as in C++.

  class ObjectGuard(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectRegistrySingleton::ObjectGuard: a plain
    Python object standing in front of one C++
    QObjectRegistrySingleton::ObjectGuard.

    C++ hands a QObjectRegistrySingleton::ObjectGuard around as a copy, so
    every C++ QObjectRegistrySingleton::ObjectGuard behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QObjectRegistrySingleton::ObjectGuard that has a
    ritual and that Python can call so far, 1 name in all:
    'objectDestroyedImpl'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QObjectRegistrySingleton::ObjectGuard that Python can read are
    attributes, 3 in all: 'm_owner', 'm_key', 'm_object'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QObjectRegistrySingleton::ObjectGuard::~ObjectGuard()': the
      destructor: Python removes its C++
      QObjectRegistrySingleton::ObjectGuard by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QObjectRegistrySingleton::ObjectGuard is created at the first
      use, not by 'QObjectRegistrySingleton::ObjectGuard(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectRegistrySingleton::ObjectGuard back gives a
      copy the ritual made for Python, in a new cute
      QObjectRegistrySingleton::ObjectGuard.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QObject = WAIT['QObject']
      QObjectRegistrySingleton = WAIT['QObjectRegistrySingleton']
      QQmlGuardImpl = WAIT['QQmlGuardImpl']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QQmlGuardImpl)
    @overload(NoneType)
    def objectDestroyedImpl(guard: Optional[QQmlGuardImpl]) -> None:
      """
      Calls Qt's 'void
      QObjectRegistrySingleton::ObjectGuard::objectDestroyedImpl(
      QQmlGuardImpl *guard)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistrysingleton-objectguard.html

      Parameters
      ----------

      guard : Optional[QQmlGuardImpl]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QObjectRegistrySingleton::ObjectGuard::objectDestroyedImpl(
      #      QQmlGuardImpl *guard)
      Rituals.callFrom(
          'QtQmlDesignSupport',
          'ritual_ZN24QObjectRegistrySingleton11ObjectGuard19objectDestroye'
          'dImplEP13QQmlGuardImpl',
          CuteMixin._addressOf(guard),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectRegistrySingleton::ObjectGuard'

    #  Qt's '~QObjectRegistrySingleton::ObjectGuard()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QObjectRegistrySingleton::ObjectGuard behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QObjectRegistrySingleton11ObjectGuardD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectRegistrySingleton::ObjectGuard, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_owner = Field()
    m_key = Field()
    m_object = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.GET
    def _getM_owner(self) -> Optional[QObjectRegistrySingleton]:
      """
      Reads Qt's data member 'QObjectRegistrySingleton *
      QObjectRegistrySingleton::ObjectGuard::m_owner'.
      """
      #  reads the data member QObjectRegistrySingleton *
      #      QObjectRegistrySingleton::ObjectGuard::m_owner
      address = self.uglySide.call(
          'ritual_get_24QObjectRegistrySingleton11ObjectGuard7m_owner',
      )
      return QObjectRegistrySingleton._cuteAt(address)

    @m_key.GET
    def _getM_key(self) -> str:
      """
      Reads Qt's data member 'QString
      QObjectRegistrySingleton::ObjectGuard::m_key'.
      """
      #  reads the data member QString
      #      QObjectRegistrySingleton::ObjectGuard::m_key
      return self.uglySide.call(
          'ritual_get_24QObjectRegistrySingleton11ObjectGuard5m_key',
      )

    @m_object.GET
    def _getM_object(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QObjectRegistrySingleton::ObjectGuard::m_object'.
      """
      #  reads the data member QObject *
      #      QObjectRegistrySingleton::ObjectGuard::m_object
      address = self.uglySide.call(
          'ritual_get_24QObjectRegistrySingleton11ObjectGuard8m_object',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.SET
    def _setM_owner(self, value: QObjectRegistrySingleton) -> None:
      """
      Writes Qt's data member 'QObjectRegistrySingleton *
      QObjectRegistrySingleton::ObjectGuard::m_owner'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QObjectRegistrySingleton, NoneType)):
        raise TypeException(
            'm_owner', value, QObjectRegistrySingleton, NoneType)
      #  writes the data member QObjectRegistrySingleton *
      #      QObjectRegistrySingleton::ObjectGuard::m_owner
      self.uglySide.call(
          'ritual_set_24QObjectRegistrySingleton11ObjectGuard7m_owner',
          self._addressOf(value),
      )

    @m_key.SET
    def _setM_key(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QObjectRegistrySingleton::ObjectGuard::m_key'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('m_key', value, str)
      #  writes the data member QString
      #      QObjectRegistrySingleton::ObjectGuard::m_key
      self.uglySide.call(
          'ritual_set_24QObjectRegistrySingleton11ObjectGuard5m_key', value,
      )

    @m_object.SET
    def _setM_object(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QObjectRegistrySingleton::ObjectGuard::m_object'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('m_object', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QObjectRegistrySingleton::ObjectGuard::m_object
      self.uglySide.call(
          'ritual_set_24QObjectRegistrySingleton11ObjectGuard8m_object',
          self._addressOf(value, 'QObject'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectGuard:
      """
      Gives a new QObjectRegistrySingleton::ObjectGuard made by Qt's copy
      constructor: a C++ QObjectRegistrySingleton::ObjectGuard of its own,
      which Python owns, holding what this one holds.
      """
      return QObjectRegistrySingleton.ObjectGuard(self)

    def __deepcopy__(self, memo: dict) -> ObjectGuard:
      """As '__copy__': C++ copies a QObjectRegistrySingleton::ObjectGuard whole."""
      return QObjectRegistrySingleton.ObjectGuard(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QObjectRegistrySingleton, str, QObject)
    @overload(QObjectRegistrySingleton, str, NoneType)
    @overload(NoneType, str, QObject)
    @overload(NoneType, str, NoneType)
    def __init__(
        self,
        owner: Optional[QObjectRegistrySingleton],
        key: str,
        obj: Optional[QObject],
    ) -> None:
      """
      Notes what was given, for Qt's
      'QObjectRegistrySingleton::ObjectGuard::ObjectGuard(
      QObjectRegistrySingleton *owner, const QString &key, QObject *obj)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistrysingleton-objectguard.html

      Parameters
      ----------

      owner : Optional[QObjectRegistrySingleton]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      key : str
        Passed on as it is: a QString is made of it for the call.

      obj : Optional[QObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QObjectRegistrySingleton::ObjectGuard::ObjectGuard(
      #      QObjectRegistrySingleton *owner, const QString &key, QObject
      #      *obj)
      self._noteCreation(
          QObjectRegistrySingleton.ObjectGuard, lambda: Rituals.callFrom(
              'QtQmlDesignSupport',
              'ritual_ZN24QObjectRegistrySingleton11ObjectGuardC1EPS_RK7QSt'
              'ringP7QObject',
              self._addressOf(owner), key, self._addressOf(obj, 'QObject'),
          ))

    @overload(THIS)
    def __init__(self, other: QObjectRegistrySingleton.ObjectGuard) -> None:
      """
      Notes what was given, for Qt's
      'QObjectRegistrySingleton::ObjectGuard::ObjectGuard(const
      QObjectRegistrySingleton::ObjectGuard &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistrysingleton-objectguard.html

      Parameters
      ----------

      other : QObjectRegistrySingleton.ObjectGuard
        Passed on as a value: Qt reads the C++
        QObjectRegistrySingleton::ObjectGuard, which stays Python's own.
      """
      #  QObjectRegistrySingleton::ObjectGuard::ObjectGuard(const
      #      QObjectRegistrySingleton::ObjectGuard &other)
      self._noteCreation(
          QObjectRegistrySingleton.ObjectGuard, lambda: Rituals.callFrom(
              'QtQmlDesignSupport',
              'ritual_ZN24QObjectRegistrySingleton11ObjectGuardC1ERKS0_',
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
    Calls Qt's 'QString QObjectRegistrySingleton::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistrysingleton.html#tr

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
    #  QString QObjectRegistrySingleton::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN24QObjectRegistrySingleton2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def registryForObject(
      obj: Optional[QObject],
  ) -> Optional[QObjectRegistrySingleton]:
    """
    Calls Qt's 'QObjectRegistrySingleton
    *QObjectRegistrySingleton::registryForObject(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#registryForObject

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObjectRegistrySingleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectRegistrySingleton
    #      *QObjectRegistrySingleton::registryForObject(QObject *obj)
    address = Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN24QObjectRegistrySingleton17registryForObjectEP7QObject',
        CuteMixin._addressOf(obj, 'QObject'),
    )
    return QObjectRegistrySingleton._cuteAt(address)

  @staticmethod
  @overload(QQmlEngine)
  @overload(NoneType)
  def registryForEngine(
      engine: Optional[QQmlEngine],
  ) -> Optional[QObjectRegistrySingleton]:
    """
    Calls Qt's 'QObjectRegistrySingleton
    *QObjectRegistrySingleton::registryForEngine(QQmlEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#registryForEngine

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObjectRegistrySingleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectRegistrySingleton
    #      *QObjectRegistrySingleton::registryForEngine(QQmlEngine *engine)
    address = Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN24QObjectRegistrySingleton17registryForEngineEP10QQmlEngi'
        'ne',
        CuteMixin._addressOf(engine),
    )
    return QObjectRegistrySingleton._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectRegistrySingleton'

  #  A C++ QObjectRegistrySingleton Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QObjectRegistrySingleton'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QObjectRegistrySingleton::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QObjectRegistrySingleton::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QObjectRegistrySingleton10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str)
  def objects(self, key: str) -> QSet[QObject]:
    """
    Calls Qt's 'QSet<QObject *> QObjectRegistrySingleton::objects(const
    QString &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#objects

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSet[QObject]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QObject *> QObjectRegistrySingleton::objects(const QString &key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QObjectRegistrySingleton7objectsERK7QString', key,
    )
    return QSet[QObject]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's
    'QObjectRegistrySingleton::QObjectRegistrySingleton(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObjectRegistrySingleton::QObjectRegistrySingleton(QObject *parent)
    self._noteCreation(QObjectRegistrySingleton, lambda: Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN24QObjectRegistrySingletonC1EP7QObject',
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

  @overload(QAbstractObjectRegistryRefPrivate)
  @overload(NoneType)
  def registerRef(
      self,
      ref: Optional[QAbstractObjectRegistryRefPrivate],
  ) -> None:
    """
    Calls Qt's 'void
    QObjectRegistrySingleton::registerRef(QAbstractObjectRegistryRefPrivate
    *ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#registerRef

    Parameters
    ----------

    ref : Optional[QAbstractObjectRegistryRefPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectRegistrySingleton::registerRef(
    #      QAbstractObjectRegistryRefPrivate *ref)
    self.uglySide.call(
        'ritual_ZN24QObjectRegistrySingleton11registerRefEP33QAbstractObjec'
        'tRegistryRefPrivate',
        self._addressOf(ref),
    )

  @overload(QAbstractObjectRegistryRefPrivate)
  @overload(NoneType)
  def deregisterRef(
      self,
      ref: Optional[QAbstractObjectRegistryRefPrivate],
  ) -> None:
    """
    Calls Qt's 'void
    QObjectRegistrySingleton::deregisterRef(QAbstractObjectRegistryRefPrivate
    *ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#deregisterRef

    Parameters
    ----------

    ref : Optional[QAbstractObjectRegistryRefPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectRegistrySingleton::deregisterRef(
    #      QAbstractObjectRegistryRefPrivate *ref)
    self.uglySide.call(
        'ritual_ZN24QObjectRegistrySingleton13deregisterRefEP33QAbstractObj'
        'ectRegistryRefPrivate',
        self._addressOf(ref),
    )

  @overload(str, QObject)
  @overload(str, NoneType)
  def add(self, key: str, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObjectRegistrySingleton::add(const QString &key,
    QObject *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistrysingleton.html#add

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectRegistrySingleton::add(const QString &key, QObject *obj)
    self.uglySide.call(
        'ritual_ZN24QObjectRegistrySingleton3addERK7QStringP7QObject',
        key, self._addressOf(obj, 'QObject'),
    )

  @overload(str, QObject)
  @overload(str, NoneType)
  def remove(self, key: str, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObjectRegistrySingleton::remove(const QString &key,
    QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#remove

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectRegistrySingleton::remove(const QString &key, QObject
    #      *obj)
    self.uglySide.call(
        'ritual_ZN24QObjectRegistrySingleton6removeERK7QStringP7QObject',
        key, self._addressOf(obj, 'QObject'),
    )

  @overload(str, QObject, Notification)
  @overload(str, NoneType, Notification)
  def notifyRefs(
      self,
      key: str,
      obj: Optional[QObject],
      notification: Notification,
  ) -> None:
    """
    Calls Qt's 'void QObjectRegistrySingleton::notifyRefs(const QString &key,
    QObject *obj, Notification notification)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistrysingleton.html#notifyRefs

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    notification : Notification
      Passed on as its number.
    """
    #  void QObjectRegistrySingleton::notifyRefs(const QString &key, QObject
    #      *obj, Notification notification)
    self.uglySide.call(
        'ritual_ZN24QObjectRegistrySingleton10notifyRefsERK7QStringP7QObjec'
        'tNS_12NotificationE',
        key, self._addressOf(obj, 'QObject'), notification.value,
    )
