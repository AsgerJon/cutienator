"""
QObjectRegistry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistry_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QObjectRegistry to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQml import QQmlGuardImpl
  from . import QObjectRegistryAttachedType

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObjectRegistry(QObject):
  """
  The cute side of Qt's QObjectRegistry: a plain Python object standing in
  front of one C++ QObjectRegistry.

  It is built on the cute 'QObject', as Qt's QObjectRegistry is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QObjectRegistry that has a ritual and that Python
  can call so far, 9 names in all: 'metaObject', 'tr',
  'qmlAttachedProperties', 'key', 'setKey', 'target', 'setTarget',
  'keyChanged', 'targetChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QObjectRegistry that Python can read
  are attributes, 3 in all: 'm_key', 'm_target', 'm_registry'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QObjectRegistry::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QObjectRegistry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QObjectRegistry::qt_qmlMarker_attached()': one of Qt's own
    inner workings.
  - Qt's 'QObjectRegistry::~QObjectRegistry()': the destructor: Python never
    removes a C++ QObjectRegistry.
  - Qt's 'writes the data member QPointer<QObjectRegistrySingleton>
    QObjectRegistry::m_registry': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QObjectRegistry is created at the first use, not by
    'QObjectRegistry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObjectRegistry.
  - Qt tells when it has removed the C++ QObjectRegistry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QObjectRegistry, each a class in here as in
  #  C++.

  class TargetGuard(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectRegistry::TargetGuard: a plain Python object
    standing in front of one C++ QObjectRegistry::TargetGuard.

    C++ hands a QObjectRegistry::TargetGuard around as a copy, so every C++
    QObjectRegistry::TargetGuard behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QObjectRegistry::TargetGuard that has a ritual and
    that Python can call so far, 1 name in all: 'objectDestroyedImpl'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QObjectRegistry::TargetGuard that Python can read are attributes, 1 in
    all: 'm_owner'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QObjectRegistry::TargetGuard::~TargetGuard()': the destructor:
      Python removes its C++ QObjectRegistry::TargetGuard by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QObjectRegistry::TargetGuard is created at the first use, not
      by 'QObjectRegistry::TargetGuard(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectRegistry::TargetGuard back gives a copy the
      ritual made for Python, in a new cute QObjectRegistry::TargetGuard.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QObjectRegistry = WAIT['QObjectRegistry']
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
      QObjectRegistry::TargetGuard::objectDestroyedImpl(QQmlGuardImpl
      *guard)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistry-targetguard.html

      Parameters
      ----------

      guard : Optional[QQmlGuardImpl]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QObjectRegistry::TargetGuard::objectDestroyedImpl(QQmlGuardImpl
      #      *guard)
      Rituals.callFrom(
          'QtQmlDesignSupport',
          'ritual_ZN15QObjectRegistry11TargetGuard19objectDestroyedImplEP13'
          'QQmlGuardImpl',
          CuteMixin._addressOf(guard),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectRegistry::TargetGuard'

    #  Qt's '~QObjectRegistry::TargetGuard()'. Naming it makes this a value
    #  class: Python owns every C++ QObjectRegistry::TargetGuard behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QObjectRegistry11TargetGuardD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectRegistry::TargetGuard, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_owner = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.GET
    def _getM_owner(self) -> Optional[QObjectRegistry]:
      """
      Reads Qt's data member 'QObjectRegistry *
      QObjectRegistry::TargetGuard::m_owner'.
      """
      #  reads the data member QObjectRegistry *
      #      QObjectRegistry::TargetGuard::m_owner
      address = self.uglySide.call(
          'ritual_get_15QObjectRegistry11TargetGuard7m_owner',
      )
      return QObjectRegistry._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.SET
    def _setM_owner(self, value: QObjectRegistry) -> None:
      """
      Writes Qt's data member 'QObjectRegistry *
      QObjectRegistry::TargetGuard::m_owner'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QObjectRegistry, NoneType)):
        raise TypeException('m_owner', value, QObjectRegistry, NoneType)
      #  writes the data member QObjectRegistry *
      #      QObjectRegistry::TargetGuard::m_owner
      self.uglySide.call(
          'ritual_set_15QObjectRegistry11TargetGuard7m_owner',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetGuard:
      """
      Gives a new QObjectRegistry::TargetGuard made by Qt's copy constructor:
      a C++ QObjectRegistry::TargetGuard of its own, which Python owns,
      holding what this one holds.
      """
      return QObjectRegistry.TargetGuard(self)

    def __deepcopy__(self, memo: dict) -> TargetGuard:
      """As '__copy__': C++ copies a QObjectRegistry::TargetGuard whole."""
      return QObjectRegistry.TargetGuard(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QObjectRegistry)
    @overload(NoneType)
    def __init__(self, owner: Optional[QObjectRegistry]) -> None:
      """
      Notes what was given, for Qt's
      'QObjectRegistry::TargetGuard::TargetGuard(QObjectRegistry *owner)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistry-targetguard.html#TargetGuard

      Parameters
      ----------

      owner : Optional[QObjectRegistry]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QObjectRegistry::TargetGuard::TargetGuard(QObjectRegistry *owner)
      self._noteCreation(
          QObjectRegistry.TargetGuard, lambda: Rituals.callFrom(
              'QtQmlDesignSupport',
              'ritual_ZN15QObjectRegistry11TargetGuardC1EPS_',
              self._addressOf(owner),
          ))

    @overload(THIS)
    def __init__(self, other: QObjectRegistry.TargetGuard) -> None:
      """
      Notes what was given, for Qt's
      'QObjectRegistry::TargetGuard::TargetGuard(const
      QObjectRegistry::TargetGuard &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectregistry-targetguard.html#TargetGuard

      Parameters
      ----------

      other : QObjectRegistry.TargetGuard
        Passed on as a value: Qt reads the C++ QObjectRegistry::TargetGuard,
        which stays Python's own.
      """
      #  QObjectRegistry::TargetGuard::TargetGuard(const
      #      QObjectRegistry::TargetGuard &other)
      self._noteCreation(
          QObjectRegistry.TargetGuard, lambda: Rituals.callFrom(
              'QtQmlDesignSupport',
              'ritual_ZN15QObjectRegistry11TargetGuardC1ERKS0_',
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
    Calls Qt's 'QString QObjectRegistry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#tr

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
    #  QString QObjectRegistry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQmlDesignSupport', 'ritual_ZN15QObjectRegistry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def qmlAttachedProperties(
      object: Optional[QObject],
  ) -> Optional[QObjectRegistryAttachedType]:
    """
    Calls Qt's 'QObjectRegistryAttachedType
    *QObjectRegistry::qmlAttachedProperties(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistry.html#qmlAttachedProperties

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObjectRegistryAttachedType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectRegistryAttachedType
    #      *QObjectRegistry::qmlAttachedProperties(QObject *object)
    address = Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN15QObjectRegistry21qmlAttachedPropertiesEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )
    from . import QObjectRegistryAttachedType
    return QObjectRegistryAttachedType._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectRegistry'
  #  The signals Qt declares in QObjectRegistry, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('keyChanged', 'targetChanged')

  #  What C++ makes a QObjectRegistry of, unasked, where a QObjectRegistry is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QObjectRegistry is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QObjectRegistry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QObjectRegistry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QObjectRegistry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_key = Field()
  m_target = Field()
  m_registry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.GET
  def _getM_key(self) -> str:
    """
    Reads Qt's data member 'QString QObjectRegistry::m_key'.
    """
    #  reads the data member QString QObjectRegistry::m_key
    return self.uglySide.call('ritual_get_15QObjectRegistry5m_key')

  @m_target.GET
  def _getM_target(self) -> TargetGuard:
    """
    Reads Qt's data member 'QObjectRegistry::TargetGuard
    QObjectRegistry::m_target' in place: what it gives stands for the member
    itself, and a change made through it changes this QObjectRegistry. It
    keeps this object alive while it is held.
    """
    #  reads the data member TargetGuard QObjectRegistry::m_target
    address = self.uglySide.call('ritual_get_15QObjectRegistry8m_target')
    return QObjectRegistry.TargetGuard._cuteInside(address, self)

  @m_registry.GET
  def _getM_registry(self) -> Optional[QObjectRegistrySingleton]:
    """
    Reads Qt's data member 'QPointer<QObjectRegistrySingleton>
    QObjectRegistry::m_registry'.
    """
    #  reads the data member QPointer<QObjectRegistrySingleton>
    #      QObjectRegistry::m_registry
    address = self.uglySide.call('ritual_get_15QObjectRegistry10m_registry')
    from . import QObjectRegistrySingleton
    return QObjectRegistrySingleton._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QObjectRegistry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QObjectRegistry::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QObjectRegistry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QObjectRegistry::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QObjectRegistry::key() const
    return self.uglySide.call('ritual_ZNK15QObjectRegistry3keyEv')

  def target(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QObjectRegistry::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#target

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QObjectRegistry::target() const
    address = self.uglySide.call('ritual_ZNK15QObjectRegistry6targetEv')
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.SET
  def _setM_key(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QObjectRegistry::m_key'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_key', value, str)
    #  writes the data member QString QObjectRegistry::m_key
    self.uglySide.call('ritual_set_15QObjectRegistry5m_key', value)

  @m_target.SET
  def _setM_target(self, value: TargetGuard) -> None:
    """
    Writes Qt's data member 'QObjectRegistry::TargetGuard
    QObjectRegistry::m_target'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QObjectRegistry.TargetGuard):
      raise TypeException('m_target', value, QObjectRegistry.TargetGuard)
    #  writes the data member TargetGuard QObjectRegistry::m_target
    self.uglySide.call(
        'ritual_set_15QObjectRegistry8m_target', self._valueOf(value),
    )

  @overload(str)
  def setKey(self, key: str) -> None:
    """
    Calls Qt's 'void QObjectRegistry::setKey(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#setKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObjectRegistry::setKey(const QString &key)
    self.uglySide.call('ritual_ZN15QObjectRegistry6setKeyERK7QString', key)

  @overload(QObject)
  @overload(NoneType)
  def setTarget(self, target: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObjectRegistry::setTarget(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#setTarget

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectRegistry::setTarget(QObject *target)
    self.uglySide.call(
        'ritual_ZN15QObjectRegistry9setTargetEP7QObject',
        self._addressOf(target, 'QObject'),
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
    Notes what was given, for Qt's 'QObjectRegistry::QObjectRegistry(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistry.html#QObjectRegistry

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObjectRegistry::QObjectRegistry(QObject *parent)
    self._noteCreation(QObjectRegistry, lambda: Rituals.callFrom(
        'QtQmlDesignSupport', 'ritual_ZN15QObjectRegistryC1EP7QObject',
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

  def keyChanged(self) -> None:
    """
    Calls Qt's 'void QObjectRegistry::keyChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#keyChanged
    """
    #  void QObjectRegistry::keyChanged()
    self.uglySide.call('ritual_ZN15QObjectRegistry10keyChangedEv')

  def targetChanged(self) -> None:
    """
    Calls Qt's 'void QObjectRegistry::targetChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectregistry.html#targetChanged
    """
    #  void QObjectRegistry::targetChanged()
    self.uglySide.call('ritual_ZN15QObjectRegistry13targetChangedEv')
