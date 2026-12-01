"""
QDBusMenuConnection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbusmenuconnection_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDBusMenuConnection to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QDBusTrayIcon
  from ..QtDBus import QDBusConnection, QDBusError, QDBusServiceWatcher
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusError = WAIT['QDBusError']
  QDBusTrayIcon = WAIT['QDBusTrayIcon']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMenuConnection(QObject):
  """
  The cute side of Qt's QDBusMenuConnection: a plain Python object standing
  in front of one C++ QDBusMenuConnection.

  It is built on the cute 'QObject', as Qt's QDBusMenuConnection is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusMenuConnection that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'connection',
  'dbusWatcher', 'isWatcherRegistered', 'registerTrayIconMenu',
  'unregisterTrayIconMenu', 'registerTrayIcon',
  'registerTrayIconWithWatcher', 'unregisterTrayIcon', 'trayIconRegistered',
  'dbusError'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QDBusMenuConnection that Python can read are attributes, 4 in all:
  'm_serviceName', 'm_connection', 'm_dbusWatcher', 'm_watcherRegistered';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDBusMenuConnection::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QDBusMenuConnection::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QDBusMenuConnection::~QDBusMenuConnection()': the destructor:
    Python never removes a C++ QDBusMenuConnection.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 leans on
  'QDBusMenuConnection.

  What to expect
  --------------

  - The C++ QDBusMenuConnection is created at the first use, not by
    'QDBusMenuConnection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusMenuConnection.
  - Qt tells when it has removed the C++ QDBusMenuConnection. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDBusMenuConnection that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMenuConnection'
  #  The signals Qt declares in QDBusMenuConnection, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('trayIconRegistered',)

  #  A C++ QDBusMenuConnection Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusMenuConnection'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMenuConnection, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_serviceName = Field()
  m_connection = Field()
  m_dbusWatcher = Field()
  m_watcherRegistered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_serviceName.GET
  def _getM_serviceName(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMenuConnection::m_serviceName'.
    """
    #  reads the data member QString QDBusMenuConnection::m_serviceName
    return self.uglySide.call(
        'ritual_get_19QDBusMenuConnection13m_serviceName',
    )

  @m_connection.GET
  def _getM_connection(self) -> QDBusConnection:
    """
    Reads Qt's data member 'QDBusConnection
    QDBusMenuConnection::m_connection' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDBusMenuConnection. It keeps this object alive while it is held.
    """
    #  reads the data member QDBusConnection
    #      QDBusMenuConnection::m_connection
    address = self.uglySide.call(
        'ritual_get_19QDBusMenuConnection12m_connection',
    )
    from ..QtDBus import QDBusConnection
    return QDBusConnection._cuteInside(address, self)

  @m_dbusWatcher.GET
  def _getM_dbusWatcher(self) -> Optional[QDBusServiceWatcher]:
    """
    Reads Qt's data member 'QDBusServiceWatcher *
    QDBusMenuConnection::m_dbusWatcher'.
    """
    #  reads the data member QDBusServiceWatcher *
    #      QDBusMenuConnection::m_dbusWatcher
    address = self.uglySide.call(
        'ritual_get_19QDBusMenuConnection13m_dbusWatcher',
    )
    from ..QtDBus import QDBusServiceWatcher
    return QDBusServiceWatcher._cuteAt(address)

  @m_watcherRegistered.GET
  def _getM_watcherRegistered(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusMenuConnection::m_watcherRegistered'.
    """
    #  reads the data member bool QDBusMenuConnection::m_watcherRegistered
    return self.uglySide.call(
        'ritual_get_19QDBusMenuConnection19m_watcherRegistered',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDBusMenuConnection::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDBusMenuConnection::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QDBusMenuConnection10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def connection(self) -> QDBusConnection:
    """
    Calls Qt's 'QDBusConnection QDBusMenuConnection::connection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#connection

    Returns
    -------

    QDBusConnection
      A new cute QDBusConnection around the copy Qt gave back. Python owns
      it.
    """
    #  QDBusConnection QDBusMenuConnection::connection() const
    address = self.uglySide.call(
        'ritual_ZNK19QDBusMenuConnection10connectionEv',
    )
    from ..QtDBus import QDBusConnection
    return QDBusConnection._cuteOwning(address)

  def dbusWatcher(self) -> Optional[QDBusServiceWatcher]:
    """
    Calls Qt's 'QDBusServiceWatcher *QDBusMenuConnection::dbusWatcher()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#dbusWatcher

    Returns
    -------

    Optional[QDBusServiceWatcher]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDBusServiceWatcher *QDBusMenuConnection::dbusWatcher() const
    address = self.uglySide.call(
        'ritual_ZNK19QDBusMenuConnection11dbusWatcherEv',
    )
    from ..QtDBus import QDBusServiceWatcher
    return QDBusServiceWatcher._cuteAt(address)

  def isWatcherRegistered(self) -> bool:
    """
    Calls Qt's 'bool QDBusMenuConnection::isWatcherRegistered() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#isWatcherRegistered
    """
    #  bool QDBusMenuConnection::isWatcherRegistered() const
    return self.uglySide.call(
        'ritual_ZNK19QDBusMenuConnection19isWatcherRegisteredEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_serviceName.SET
  def _setM_serviceName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMenuConnection::m_serviceName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_serviceName', value, str)
    #  writes the data member QString QDBusMenuConnection::m_serviceName
    self.uglySide.call(
        'ritual_set_19QDBusMenuConnection13m_serviceName', value,
    )

  @m_connection.SET
  def _setM_connection(self, value: QDBusConnection) -> None:
    """
    Writes Qt's data member 'QDBusConnection
    QDBusMenuConnection::m_connection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtDBus import QDBusConnection
    if not isinstance(value, QDBusConnection):
      raise TypeException('m_connection', value, QDBusConnection)
    #  writes the data member QDBusConnection
    #      QDBusMenuConnection::m_connection
    self.uglySide.call(
        'ritual_set_19QDBusMenuConnection12m_connection',
        self._valueOf(value),
    )

  @m_dbusWatcher.SET
  def _setM_dbusWatcher(self, value: QDBusServiceWatcher) -> None:
    """
    Writes Qt's data member 'QDBusServiceWatcher *
    QDBusMenuConnection::m_dbusWatcher'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtDBus import QDBusServiceWatcher
    if not isinstance(value, (QDBusServiceWatcher, NoneType)):
      raise TypeException(
          'm_dbusWatcher', value, QDBusServiceWatcher, NoneType)
    #  writes the data member QDBusServiceWatcher *
    #      QDBusMenuConnection::m_dbusWatcher
    self.uglySide.call(
        'ritual_set_19QDBusMenuConnection13m_dbusWatcher',
        self._addressOf(value),
    )

  @m_watcherRegistered.SET
  def _setM_watcherRegistered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusMenuConnection::m_watcherRegistered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_watcherRegistered', value, bool)
    #  writes the data member bool QDBusMenuConnection::m_watcherRegistered
    self.uglySide.call(
        'ritual_set_19QDBusMenuConnection19m_watcherRegistered', value,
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
    Qt's 'QDBusMenuConnection::QDBusMenuConnection(QObject *parent, const
    QString &serviceName)': leans on
    'QDBusMenuConnection::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMenuConnection.__init__' has no cute function yet. Qt's "
        "'QDBusMenuConnection::QDBusMenuConnection(QObject *parent, const "
        "QString &serviceName)': leans on "
        "'QDBusMenuConnection::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QDBusTrayIcon)
  @overload(NoneType)
  def registerTrayIconMenu(self, item: Optional[QDBusTrayIcon]) -> bool:
    """
    Calls Qt's 'bool QDBusMenuConnection::registerTrayIconMenu(QDBusTrayIcon
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#registerTrayIconMenu

    Parameters
    ----------

    item : Optional[QDBusTrayIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QDBusMenuConnection::registerTrayIconMenu(QDBusTrayIcon *item)
    return self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection20registerTrayIconMenuEP13QDBusTrayI'
        'con',
        self._addressOf(item),
    )

  @overload(QDBusTrayIcon)
  @overload(NoneType)
  def unregisterTrayIconMenu(self, item: Optional[QDBusTrayIcon]) -> None:
    """
    Calls Qt's 'void
    QDBusMenuConnection::unregisterTrayIconMenu(QDBusTrayIcon *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#unregisterTrayIconMenu

    Parameters
    ----------

    item : Optional[QDBusTrayIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusMenuConnection::unregisterTrayIconMenu(QDBusTrayIcon *item)
    self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection22unregisterTrayIconMenuEP13QDBusTra'
        'yIcon',
        self._addressOf(item),
    )

  @overload(QDBusTrayIcon)
  @overload(NoneType)
  def registerTrayIcon(self, item: Optional[QDBusTrayIcon]) -> bool:
    """
    Calls Qt's 'bool QDBusMenuConnection::registerTrayIcon(QDBusTrayIcon
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#registerTrayIcon

    Parameters
    ----------

    item : Optional[QDBusTrayIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QDBusMenuConnection::registerTrayIcon(QDBusTrayIcon *item)
    return self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection16registerTrayIconEP13QDBusTrayIcon',
        self._addressOf(item),
    )

  @overload(QDBusTrayIcon)
  @overload(NoneType)
  def registerTrayIconWithWatcher(
      self,
      item: Optional[QDBusTrayIcon],
  ) -> bool:
    """
    Calls Qt's 'bool
    QDBusMenuConnection::registerTrayIconWithWatcher(QDBusTrayIcon *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html

    Parameters
    ----------

    item : Optional[QDBusTrayIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QDBusMenuConnection::registerTrayIconWithWatcher(QDBusTrayIcon
    #      *item)
    return self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection27registerTrayIconWithWatcherEP13QDB'
        'usTrayIcon',
        self._addressOf(item),
    )

  @overload(QDBusTrayIcon)
  @overload(NoneType)
  def unregisterTrayIcon(self, item: Optional[QDBusTrayIcon]) -> None:
    """
    Calls Qt's 'void QDBusMenuConnection::unregisterTrayIcon(QDBusTrayIcon
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#unregisterTrayIcon

    Parameters
    ----------

    item : Optional[QDBusTrayIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusMenuConnection::unregisterTrayIcon(QDBusTrayIcon *item)
    self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection18unregisterTrayIconEP13QDBusTrayIco'
        'n',
        self._addressOf(item),
    )

  def trayIconRegistered(self) -> None:
    """
    Calls Qt's 'void QDBusMenuConnection::trayIconRegistered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuconnection.html#trayIconRegistered
    """
    #  void QDBusMenuConnection::trayIconRegistered()
    self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection18trayIconRegisteredEv',
    )

  @overload(QDBusError)
  def dbusError(self, error: QDBusError) -> None:
    """
    Calls Qt's 'void QDBusMenuConnection::dbusError(const QDBusError
    &error)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuconnection.html#dbusError

    Parameters
    ----------

    error : QDBusError
      Passed on as a value: Qt reads the C++ QDBusError, which stays Python's
      own.
    """
    #  void QDBusMenuConnection::dbusError(const QDBusError &error)
    self.uglySide.call(
        'ritual_ZN19QDBusMenuConnection9dbusErrorERK10QDBusError',
        self._valueOf(error),
    )
