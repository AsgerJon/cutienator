"""
QSpiAccessibleBridge binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspiaccessiblebridge_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiAccessibleBridge to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QPlatformAccessibility

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QAccessibleEvent
  from ..QtDBus import QDBusConnection
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleEvent = WAIT['QAccessibleEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSpiAccessibleBridge(QObject, QPlatformAccessibility):
  """
  The cute side of Qt's QSpiAccessibleBridge: a plain Python object standing
  in front of one C++ QSpiAccessibleBridge.

  It is built on the cute 'QObject', as Qt's QSpiAccessibleBridge is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QPlatformAccessibility' as well, as Qt's QSpiAccessibleBridge is built on
  Qt's QPlatformAccessibility too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSpiAccessibleBridge that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr',
  'notifyAccessibilityUpdate', 'dBusConnection', 'instance',
  'enabledChanged', 'initializeConstantMappings', 'updateStatus'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSpiAccessibleBridge that Python can read are attributes, 4 in all:
  'cache', 'dec', 'dbusAdaptor', 'dbusConnection'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSpiAccessibleBridge::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSpiAccessibleBridge::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSpiAccessibleBridge::~QSpiAccessibleBridge()': the destructor:
    Python never removes a C++ QSpiAccessibleBridge.
  - Qt's 'const SpiRoleMapping &QSpiAccessibleBridge::spiRoleNames() const':
    gives 'QHash<QAccessible::Role, RoleNames>', which has no cute class yet.
  - Qt's 'writes the data member QtGuiPrivate::DeviceEventControllerAdaptor *
    QSpiAccessibleBridge::dec': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member AtSpiAdaptor *
    QSpiAccessibleBridge::dbusAdaptor': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QAtSpiDBusConnection *
    QSpiAccessibleBridge::dbusConnection': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 16 functions Qt declares: 2 not a gap; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QSpiAccessibleBridge is created at the first use, not by
    'QSpiAccessibleBridge(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSpiAccessibleBridge.
  - Qt tells when it has removed the C++ QSpiAccessibleBridge. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSpiAccessibleBridge that has no cute function yet,
    'namesForRole', 'spiRoleNames', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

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
    Calls Qt's 'QString QSpiAccessibleBridge::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qspiaccessiblebridge.html#tr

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
    #  QString QSpiAccessibleBridge::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN20QSpiAccessibleBridge2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def instance() -> Optional[QSpiAccessibleBridge]:
    """
    Calls Qt's 'QSpiAccessibleBridge *QSpiAccessibleBridge::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qspiaccessiblebridge.html#instance

    Returns
    -------

    Optional[QSpiAccessibleBridge]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpiAccessibleBridge *QSpiAccessibleBridge::instance()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN20QSpiAccessibleBridge8instanceEv',
    )
    return QSpiAccessibleBridge._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiAccessibleBridge'

  #  Qt's QSpiAccessibleBridge is built on more than one class. The part of a
  #  C++ QSpiAccessibleBridge that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QPlatformAccessibility':
          'ritual_cast_QSpiAccessibleBridge_QPlatformAccessibility',
  }

  #  A C++ QSpiAccessibleBridge Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSpiAccessibleBridge'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiAccessibleBridge, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cache = Field()
  dec = Field()
  dbusAdaptor = Field()
  dbusConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.GET
  def _getCache(self) -> Optional[QSpiDBusCache]:
    """
    Reads Qt's data member 'QSpiDBusCache * QSpiAccessibleBridge::cache'.
    """
    #  reads the data member QSpiDBusCache * QSpiAccessibleBridge::cache
    address = self.uglySide.call('ritual_get_20QSpiAccessibleBridge5cache')
    from . import QSpiDBusCache
    return QSpiDBusCache._cuteAt(address)

  @dec.GET
  def _getDec(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtGuiPrivate::DeviceEventControllerAdaptor *
    QSpiAccessibleBridge::dec'.
    """
    #  reads the data member QtGuiPrivate::DeviceEventControllerAdaptor *
    #      QSpiAccessibleBridge::dec
    return self.uglySide.call('ritual_get_20QSpiAccessibleBridge3dec')

  @dbusAdaptor.GET
  def _getDbusAdaptor(self) -> Optional[int]:
    """
    Reads Qt's data member 'AtSpiAdaptor *
    QSpiAccessibleBridge::dbusAdaptor'.
    """
    #  reads the data member AtSpiAdaptor * QSpiAccessibleBridge::dbusAdaptor
    return self.uglySide.call(
        'ritual_get_20QSpiAccessibleBridge11dbusAdaptor',
    )

  @dbusConnection.GET
  def _getDbusConnection(self) -> Optional[int]:
    """
    Reads Qt's data member 'QAtSpiDBusConnection *
    QSpiAccessibleBridge::dbusConnection'.
    """
    #  reads the data member QAtSpiDBusConnection *
    #      QSpiAccessibleBridge::dbusConnection
    return self.uglySide.call(
        'ritual_get_20QSpiAccessibleBridge14dbusConnection',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSpiAccessibleBridge::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSpiAccessibleBridge::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QSpiAccessibleBridge10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def dBusConnection(self) -> QDBusConnection:
    """
    Calls Qt's 'QDBusConnection QSpiAccessibleBridge::dBusConnection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html#dBusConnection

    Returns
    -------

    QDBusConnection
      A new cute QDBusConnection around the copy Qt gave back. Python owns
      it.
    """
    #  QDBusConnection QSpiAccessibleBridge::dBusConnection() const
    address = self.uglySide.call(
        'ritual_ZNK20QSpiAccessibleBridge14dBusConnectionEv',
    )
    from ..QtDBus import QDBusConnection
    return QDBusConnection._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.SET
  def _setCache(self, value: QSpiDBusCache) -> None:
    """
    Writes Qt's data member 'QSpiDBusCache * QSpiAccessibleBridge::cache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSpiDBusCache
    if not isinstance(value, (QSpiDBusCache, NoneType)):
      raise TypeException('cache', value, QSpiDBusCache, NoneType)
    #  writes the data member QSpiDBusCache * QSpiAccessibleBridge::cache
    self.uglySide.call(
        'ritual_set_20QSpiAccessibleBridge5cache', self._addressOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSpiAccessibleBridge::QSpiAccessibleBridge()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html#QSpiAccessibleBridge
    """
    #  QSpiAccessibleBridge::QSpiAccessibleBridge()
    self._noteCreation(QSpiAccessibleBridge, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QSpiAccessibleBridgeC1Ev',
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

  @overload(QAccessibleEvent)
  @overload(NoneType)
  def notifyAccessibilityUpdate(
      self,
      event: Optional[QAccessibleEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QSpiAccessibleBridge::notifyAccessibilityUpdate(QAccessibleEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html

    Parameters
    ----------

    event : Optional[QAccessibleEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSpiAccessibleBridge::notifyAccessibilityUpdate(QAccessibleEvent
    #      *event)
    ritual = (
        'ritual_ZN20QSpiAccessibleBridge25notifyAccessibilityUpdateEP16QAcc'
        'essibleEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QSpiAccessibleBridge25notifyAccessibilityUpdateEP'
          '16QAccessibleEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(bool)
  def enabledChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QSpiAccessibleBridge::enabledChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html#enabledChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QSpiAccessibleBridge::enabledChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN20QSpiAccessibleBridge14enabledChangedEb', enabled,
    )

  def initializeConstantMappings(self) -> None:
    """
    Calls Qt's 'void QSpiAccessibleBridge::initializeConstantMappings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html
    """
    #  void QSpiAccessibleBridge::initializeConstantMappings()
    self.uglySide.call(
        'ritual_ZN20QSpiAccessibleBridge26initializeConstantMappingsEv',
    )

  def updateStatus(self) -> None:
    """
    Calls Qt's 'void QSpiAccessibleBridge::updateStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspiaccessiblebridge.html#updateStatus
    """
    #  void QSpiAccessibleBridge::updateStatus()
    self.uglySide.call('ritual_ZN20QSpiAccessibleBridge12updateStatusEv')

  @staticmethod
  def namesForRole(*__, **_) -> Never:
    """
    Qt's 'RoleNames QSpiAccessibleBridge::namesForRole(QAccessible::Role
    role)': the compiler refuses its ritual as it would be written here:
    calling 'namesForRole' with incomplete return type 'RoleNames'.
    """
    raise NotImplementedError(
        "'QSpiAccessibleBridge.namesForRole' has no cute function yet. Qt's "
        "'RoleNames QSpiAccessibleBridge::namesForRole(QAccessible::Role "
        "role)': the compiler refuses its ritual as it would be written "
        "here: calling 'namesForRole' with incomplete return type "
        "'RoleNames'.")

  @staticmethod
  def spiRoleNames(*__, **_) -> Never:
    """
    Qt's 'const SpiRoleMapping &QSpiAccessibleBridge::spiRoleNames() const':
    gives 'QHash<QAccessible::Role, RoleNames>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSpiAccessibleBridge.spiRoleNames' has no cute function yet. Qt's "
        "'const SpiRoleMapping &QSpiAccessibleBridge::spiRoleNames() "
        "const': gives 'QHash<QAccessible::Role, RoleNames>', which has no "
        "cute class yet.")
