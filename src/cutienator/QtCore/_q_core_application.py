"""
QCoreApplication binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcoreapplication.h, Qt 6.12.0. Changes made here are lost, save
#  'nativeInterface', 'requestPermission', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt, QEventLoop, QObject, QStringList, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QAbstractEventDispatcher, QAbstractNativeEventFilter
  from . import QCoreApplicationPrivate, QDeadlineTimer, QEvent, QMetaObject
  from . import QPermission, QPostEventList, QTranslator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractEventDispatcher = WAIT['QAbstractEventDispatcher']
  QAbstractNativeEventFilter = WAIT['QAbstractNativeEventFilter']
  QCoreApplicationPrivate = WAIT['QCoreApplicationPrivate']
  QDeadlineTimer = WAIT['QDeadlineTimer']
  QEvent = WAIT['QEvent']
  QPermission = WAIT['QPermission']
  QPostEventList = WAIT['QPostEventList']
  QTranslator = WAIT['QTranslator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCoreApplication(QObject):
  """
  The cute side of Qt's QCoreApplication: a plain Python object standing in
  front of one C++ QCoreApplication.

  It is built on the cute 'QObject', as Qt's QCoreApplication is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCoreApplication that has a ritual and that Python
  can call so far, 59 names in all: 'metaObject', 'tr', 'd_func',
  'arguments', 'setAttribute', 'testAttribute', 'setOrganizationDomain',
  'organizationDomain', 'setOrganizationName', 'organizationName',
  'setApplicationName', 'applicationName', 'setApplicationVersion',
  'applicationVersion', 'setSetuidAllowed', 'isSetuidAllowed', 'instance',
  'instanceExists', 'exec', 'processEvents', 'sendEvent', 'postEvent',
  'sendPostedEvents', 'removePostedEvents', 'eventDispatcher',
  'setEventDispatcher', 'notify', 'startingUp', 'closingDown',
  'applicationDirPath', 'applicationFilePath', 'applicationPid',
  'checkPermission', 'requestPermission', 'setLibraryPaths', 'libraryPaths',
  'addLibraryPath', 'removeLibraryPath', 'installTranslator',
  'removeTranslator', 'translate', 'resolveInterface',
  'installNativeEventFilter', 'removeNativeEventFilter', 'isQuitLockEnabled',
  'setQuitLockEnabled', 'quit', 'exit', 'aboutToQuit',
  'organizationNameChanged', 'organizationDomainChanged',
  'applicationNameChanged', 'applicationVersionChanged', 'event',
  'compressEvent', 'sendSpontaneousEvent', 'notifyInternal2', 'forwardEvent',
  'requestPermissionImpl'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCoreApplication::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QCoreApplication::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QCoreApplicationPrivate *QCoreApplication::d_func() const':
    takes in Python what 'QCoreApplicationPrivate
    *QCoreApplication::d_func()' takes.
  - Qt's 'QCoreApplication::~QCoreApplication()': the destructor: Python
    never removes a C++ QCoreApplication.

  What has no ritual
  ------------------

  5 of the 73 functions Qt declares: 1 a template; 2 not a gap; 2 forbidden.
  2 more templates, the two forms of 'requestPermission', have one ritual
  written by hand.

  What to expect
  --------------

  - The C++ QCoreApplication is created by 'QCoreApplication(...)' at once,
    since nearly every other object of Qt can only be made after it.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoreApplication.
  - Qt tells when it has removed the C++ QCoreApplication. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's template choosing a type at the call, 'nativeInterface', is written
    by hand, on 'resolveInterface' and no ritual of its own: the type is an
    argument, as 'nativeInterface<QNativeInterface::QX11Application>()' is
    'nativeInterface(QNativeInterface.QX11Application)'. An interface of
    another application class is refused with 'TypeError', as the C++
    compiler refuses it.
  - Qt's templates taking a functor, the two forms of 'requestPermission',
    are written by hand, on a ritual written by hand: any callable of Python
    that takes the QPermission or nothing is taken, as
    'requestPermission(permission, functor)' and
    'requestPermission(permission, context, functor)'. Python holds the
    function until Qt lets go of the request.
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
    Calls Qt's 'QString QCoreApplication::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#tr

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
    #  QString QCoreApplication::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def arguments() -> QStringList:
    """
    Calls Qt's 'QStringList QCoreApplication::arguments()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#arguments

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCoreApplication::arguments()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication9argumentsEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(Qt.ApplicationAttribute)
  @overload(Qt.ApplicationAttribute, bool)
  def setAttribute(
      attribute: Qt.ApplicationAttribute,
      on: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QCoreApplication::setAttribute(Qt::ApplicationAttribute
    attribute, bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#setAttribute

    Parameters
    ----------

    attribute : Qt.ApplicationAttribute
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QCoreApplication::setAttribute(Qt::ApplicationAttribute
    #      attribute, bool on)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication12setAttributeEN2Qt20ApplicationAttribu'
        'teEb',
        attribute.value, on,
    )

  @staticmethod
  @overload(Qt.ApplicationAttribute)
  def testAttribute(attribute: Qt.ApplicationAttribute) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::testAttribute(Qt::ApplicationAttribute
    attribute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#testAttribute

    Parameters
    ----------

    attribute : Qt.ApplicationAttribute
      Passed on as its number.
    """
    #  bool QCoreApplication::testAttribute(Qt::ApplicationAttribute
    #      attribute)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication13testAttributeEN2Qt20ApplicationAttrib'
        'uteE',
        attribute.value,
    )

  @staticmethod
  @overload(str)
  def setOrganizationDomain(orgDomain: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::setOrganizationDomain(const QString
    &orgDomain)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setOrganizationDomain

    Parameters
    ----------

    orgDomain : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::setOrganizationDomain(const QString &orgDomain)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication21setOrganizationDomainERK7QString',
        orgDomain,
    )

  @staticmethod
  def organizationDomain() -> str:
    """
    Calls Qt's 'QString QCoreApplication::organizationDomain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#organizationDomain

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::organizationDomain()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication18organizationDomainEv',
    )

  @staticmethod
  @overload(str)
  def setOrganizationName(orgName: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::setOrganizationName(const QString
    &orgName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setOrganizationName

    Parameters
    ----------

    orgName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::setOrganizationName(const QString &orgName)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication19setOrganizationNameERK7QString',
        orgName,
    )

  @staticmethod
  def organizationName() -> str:
    """
    Calls Qt's 'QString QCoreApplication::organizationName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#organizationName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::organizationName()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication16organizationNameEv',
    )

  @staticmethod
  @overload(str)
  def setApplicationName(application: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::setApplicationName(const QString
    &application)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setApplicationName

    Parameters
    ----------

    application : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::setApplicationName(const QString &application)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication18setApplicationNameERK7QString',
        application,
    )

  @staticmethod
  def applicationName() -> str:
    """
    Calls Qt's 'QString QCoreApplication::applicationName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::applicationName()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication15applicationNameEv',
    )

  @staticmethod
  @overload(str)
  def setApplicationVersion(version: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::setApplicationVersion(const QString
    &version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setApplicationVersion

    Parameters
    ----------

    version : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::setApplicationVersion(const QString &version)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication21setApplicationVersionERK7QString',
        version,
    )

  @staticmethod
  def applicationVersion() -> str:
    """
    Calls Qt's 'QString QCoreApplication::applicationVersion()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationVersion

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::applicationVersion()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication18applicationVersionEv',
    )

  @staticmethod
  @overload(bool)
  def setSetuidAllowed(allow: bool) -> None:
    """
    Calls Qt's 'void QCoreApplication::setSetuidAllowed(bool allow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setSetuidAllowed

    Parameters
    ----------

    allow : bool
      Passed on as it is.
    """
    #  void QCoreApplication::setSetuidAllowed(bool allow)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication16setSetuidAllowedEb', allow,
    )

  @staticmethod
  def isSetuidAllowed() -> bool:
    """
    Calls Qt's 'bool QCoreApplication::isSetuidAllowed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#isSetuidAllowed
    """
    #  bool QCoreApplication::isSetuidAllowed()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication15isSetuidAllowedEv',
    )

  @staticmethod
  def instance() -> Optional[QCoreApplication]:
    """
    Calls Qt's 'QCoreApplication *QCoreApplication::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#instance

    Returns
    -------

    Optional[QCoreApplication]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoreApplication *QCoreApplication::instance()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication8instanceEv',
    )
    return QCoreApplication._cuteAt(address)

  @staticmethod
  def instanceExists() -> bool:
    """
    Calls Qt's 'bool QCoreApplication::instanceExists()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#instanceExists
    """
    #  bool QCoreApplication::instanceExists()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication14instanceExistsEv',
    )

  @staticmethod
  def exec() -> int:
    """
    Calls Qt's 'int QCoreApplication::exec()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#exec
    """
    #  int QCoreApplication::exec()
    return Rituals.callFrom('QtCore', 'ritual_ZN16QCoreApplication4execEv')

  @staticmethod
  @overload()
  @overload(QEventLoop.ProcessEventsFlags)
  def processEvents(
      flags: QEventLoop.ProcessEventsFlags = (
          QEventLoop.ProcessEventsFlags.AllEvents),
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#processEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QEventLoop.ProcessEventsFlags.AllEvents.
    """
    #  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
    #      flags)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17'
        'ProcessEventsFlagEE',
        flags.value,
    )

  @staticmethod
  @overload(QEventLoop.ProcessEventsFlags, int)
  def processEvents(
      flags: QEventLoop.ProcessEventsFlags,
      maxtime: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags flags, int
    maxtime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#processEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.

    maxtime : int
      Passed on as it is.
    """
    #  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
    #      flags, int maxtime)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17'
        'ProcessEventsFlagEEi',
        flags.value, maxtime,
    )

  @staticmethod
  @overload(QEventLoop.ProcessEventsFlags, QDeadlineTimer)
  def processEvents(
      flags: QEventLoop.ProcessEventsFlags,
      deadline: QDeadlineTimer,
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags flags,
    QDeadlineTimer deadline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#processEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  void QCoreApplication::processEvents(QEventLoop::ProcessEventsFlags
    #      flags, QDeadlineTimer deadline)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication13processEventsE6QFlagsIN10QEventLoop17'
        'ProcessEventsFlagEE14QDeadlineTimer',
        flags.value, CuteMixin._valueOf(deadline),
    )

  @staticmethod
  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def sendEvent(
      receiver: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::sendEvent(QObject *receiver, QEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#sendEvent

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::sendEvent(QObject *receiver, QEvent *event)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication9sendEventEP7QObjectP6QEvent',
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(event),
    )

  @staticmethod
  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  @overload(QObject, QEvent, int)
  @overload(QObject, NoneType, int)
  @overload(NoneType, QEvent, int)
  @overload(NoneType, NoneType, int)
  def postEvent(
      receiver: Optional[QObject],
      event: Optional[QEvent],
      priority: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QCoreApplication::postEvent(QObject *receiver, QEvent
    *event, int priority)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#postEvent

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    priority : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QCoreApplication::postEvent(QObject *receiver, QEvent *event, int
    #      priority)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication9postEventEP7QObjectP6QEventi',
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(event), priority,
    )

  @staticmethod
  @overload()
  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, int)
  @overload(NoneType, int)
  def sendPostedEvents(
      receiver: Optional[QObject] = None,
      event_type: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QCoreApplication::sendPostedEvents(QObject *receiver,
    int event_type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#sendPostedEvents

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    event_type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QCoreApplication::sendPostedEvents(QObject *receiver, int
    #      event_type)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication16sendPostedEventsEP7QObjecti',
        CuteMixin._addressOf(receiver, 'QObject'), event_type,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, int)
  @overload(NoneType, int)
  def removePostedEvents(
      receiver: Optional[QObject],
      eventType: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QCoreApplication::removePostedEvents(QObject *receiver,
    int eventType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#removePostedEvents

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    eventType : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QCoreApplication::removePostedEvents(QObject *receiver, int
    #      eventType)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication18removePostedEventsEP7QObjecti',
        CuteMixin._addressOf(receiver, 'QObject'), eventType,
    )

  @staticmethod
  def eventDispatcher() -> Optional[QAbstractEventDispatcher]:
    """
    Calls Qt's 'QAbstractEventDispatcher
    *QCoreApplication::eventDispatcher()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#eventDispatcher

    Returns
    -------

    Optional[QAbstractEventDispatcher]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractEventDispatcher *QCoreApplication::eventDispatcher()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication15eventDispatcherEv',
    )
    from . import QAbstractEventDispatcher
    return QAbstractEventDispatcher._cuteAt(address)

  @staticmethod
  @overload(QAbstractEventDispatcher)
  @overload(NoneType)
  def setEventDispatcher(
      eventDispatcher: Optional[QAbstractEventDispatcher],
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::setEventDispatcher(QAbstractEventDispatcher
    *eventDispatcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setEventDispatcher

    Parameters
    ----------

    eventDispatcher : Optional[QAbstractEventDispatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCoreApplication::setEventDispatcher(QAbstractEventDispatcher
    #      *eventDispatcher)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication18setEventDispatcherEP24QAbstractEventD'
        'ispatcher',
        CuteMixin._addressOf(eventDispatcher),
    )

  @staticmethod
  def startingUp() -> bool:
    """
    Calls Qt's 'bool QCoreApplication::startingUp()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#startingUp
    """
    #  bool QCoreApplication::startingUp()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication10startingUpEv',
    )

  @staticmethod
  def closingDown() -> bool:
    """
    Calls Qt's 'bool QCoreApplication::closingDown()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#closingDown
    """
    #  bool QCoreApplication::closingDown()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication11closingDownEv',
    )

  @staticmethod
  def applicationDirPath() -> str:
    """
    Calls Qt's 'QString QCoreApplication::applicationDirPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationDirPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::applicationDirPath()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication18applicationDirPathEv',
    )

  @staticmethod
  def applicationFilePath() -> str:
    """
    Calls Qt's 'QString QCoreApplication::applicationFilePath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::applicationFilePath()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication19applicationFilePathEv',
    )

  @staticmethod
  def applicationPid() -> int:
    """
    Calls Qt's 'qint64 QCoreApplication::applicationPid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationPid
    """
    #  qint64 QCoreApplication::applicationPid()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication14applicationPidEv',
    )

  @staticmethod
  @overload(QStringList)
  def setLibraryPaths(paths: QStringList) -> None:
    """
    Calls Qt's 'void QCoreApplication::setLibraryPaths(const QStringList
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setLibraryPaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCoreApplication::setLibraryPaths(const QStringList &a0)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication15setLibraryPathsERK5QListI7QStringE',
        CuteMixin._valueOf(paths),
    )

  @staticmethod
  def libraryPaths() -> QStringList:
    """
    Calls Qt's 'QStringList QCoreApplication::libraryPaths()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#libraryPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCoreApplication::libraryPaths()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication12libraryPathsEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def addLibraryPath(path: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::addLibraryPath(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#addLibraryPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::addLibraryPath(const QString &a0)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication14addLibraryPathERK7QString',
        path,
    )

  @staticmethod
  @overload(str)
  def removeLibraryPath(path: str) -> None:
    """
    Calls Qt's 'void QCoreApplication::removeLibraryPath(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#removeLibraryPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCoreApplication::removeLibraryPath(const QString &a0)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication17removeLibraryPathERK7QString',
        path,
    )

  @staticmethod
  @overload(QTranslator)
  @overload(NoneType)
  def installTranslator(messageFile: Optional[QTranslator]) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::installTranslator(QTranslator
    *messageFile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#installTranslator

    Parameters
    ----------

    messageFile : Optional[QTranslator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::installTranslator(QTranslator *messageFile)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication17installTranslatorEP11QTranslator',
        CuteMixin._addressOf(messageFile),
    )

  @staticmethod
  @overload(QTranslator)
  @overload(NoneType)
  def removeTranslator(messageFile: Optional[QTranslator]) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::removeTranslator(QTranslator
    *messageFile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#removeTranslator

    Parameters
    ----------

    messageFile : Optional[QTranslator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::removeTranslator(QTranslator *messageFile)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication16removeTranslatorEP11QTranslator',
        CuteMixin._addressOf(messageFile),
    )

  @staticmethod
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, str)
  @overload(str, str, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(NoneType, str, str)
  @overload(NoneType, str, NoneType)
  @overload(NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType)
  @overload(str, str, str, int)
  @overload(str, str, NoneType, int)
  @overload(str, NoneType, str, int)
  @overload(str, NoneType, NoneType, int)
  @overload(NoneType, str, str, int)
  @overload(NoneType, str, NoneType, int)
  @overload(NoneType, NoneType, str, int)
  @overload(NoneType, NoneType, NoneType, int)
  def translate(
      context: Optional[str],
      key: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QCoreApplication::translate(const char *context,
    const char *key, const char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#translate

    Parameters
    ----------

    context : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    key : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCoreApplication::translate(const char *context, const char
    #      *key, const char *disambiguation, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication9translateEPKcS1_S1_i',
        CuteMixin._bytesOf(context), CuteMixin._bytesOf(key),
        CuteMixin._bytesOf(disambiguation), n,
    )

  @staticmethod
  def isQuitLockEnabled() -> bool:
    """
    Calls Qt's 'bool QCoreApplication::isQuitLockEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#isQuitLockEnabled
    """
    #  bool QCoreApplication::isQuitLockEnabled()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication17isQuitLockEnabledEv',
    )

  @staticmethod
  @overload(bool)
  def setQuitLockEnabled(enabled: bool) -> None:
    """
    Calls Qt's 'void QCoreApplication::setQuitLockEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#setQuitLockEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCoreApplication::setQuitLockEnabled(bool enabled)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication18setQuitLockEnabledEb',
        enabled,
    )

  @staticmethod
  def quit() -> None:
    """
    Calls Qt's 'void QCoreApplication::quit()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#quit
    """
    #  void QCoreApplication::quit()
    Rituals.callFrom('QtCore', 'ritual_ZN16QCoreApplication4quitEv')

  @staticmethod
  @overload()
  @overload(int)
  def exit(retcode: int = 0) -> None:
    """
    Calls Qt's 'void QCoreApplication::exit(int retcode)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#exit

    Parameters
    ----------

    retcode : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QCoreApplication::exit(int retcode)
    Rituals.callFrom('QtCore', 'ritual_ZN16QCoreApplication4exitEi', retcode)

  @staticmethod
  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def sendSpontaneousEvent(
      receiver: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::sendSpontaneousEvent(QObject
    *receiver, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#sendSpontaneousEvent

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::sendSpontaneousEvent(QObject *receiver, QEvent
    #      *event)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication20sendSpontaneousEventEP7QObjectP6QEven'
        't',
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(event),
    )

  @staticmethod
  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def notifyInternal2(
      receiver: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::notifyInternal2(QObject *receiver,
    QEvent *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#notifyInternal2

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::notifyInternal2(QObject *receiver, QEvent *a1)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication15notifyInternal2EP7QObjectP6QEvent',
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(event),
    )

  @staticmethod
  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  @overload(QObject, QEvent, QEvent)
  @overload(QObject, QEvent, NoneType)
  @overload(QObject, NoneType, QEvent)
  @overload(QObject, NoneType, NoneType)
  @overload(NoneType, QEvent, QEvent)
  @overload(NoneType, QEvent, NoneType)
  @overload(NoneType, NoneType, QEvent)
  @overload(NoneType, NoneType, NoneType)
  def forwardEvent(
      receiver: Optional[QObject],
      event: Optional[QEvent],
      originatingEvent: Optional[QEvent] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::forwardEvent(QObject *receiver, QEvent
    *event, QEvent *originatingEvent)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#forwardEvent

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    originatingEvent : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QCoreApplication::forwardEvent(QObject *receiver, QEvent *event,
    #      QEvent *originatingEvent)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QCoreApplication12forwardEventEP7QObjectP6QEventS3_',
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(event), CuteMixin._addressOf(originatingEvent),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoreApplication'
  #  The signals Qt declares in QCoreApplication, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'aboutToQuit', 'organizationNameChanged', 'organizationDomainChanged',
      'applicationNameChanged', 'applicationVersionChanged',
  )

  #  What C++ makes a QCoreApplication of, unasked, where a QCoreApplication
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QCoreApplication is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QCoreApplicationPrivate',)

  #  A C++ QCoreApplication Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoreApplication'

  #  The functions Qt calls itself that QCoreApplication is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'notify': (
          ('_ZN16QCoreApplication6notifyEP7QObjectP6QEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'compressEvent': (
          ('_ZN16QCoreApplication13compressEventEP6QEventP7QObjectP14QPostE'
           'ventList',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QEvent'),
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'address', 'QtCore:QPostEventList'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCoreApplication::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCoreApplication::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QCoreApplication10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str, int)
  @overload(NoneType, int)
  def resolveInterface(
      self,
      name: Optional[str],
      revision: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QCoreApplication::resolveInterface(const char *name,
    int revision) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#resolveInterface

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    revision : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QCoreApplication::resolveInterface(const char *name, int
    #      revision) const
    return self.uglySide.call(
        'ritual_ZNK16QCoreApplication16resolveInterfaceEPKci',
        self._bytesOf(name), revision,
    )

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

  @overload(list)
  @overload(list, int)
  def __init__(self, argv: list, a2: int = 396288) -> None:
    """
    Calls Qt's 'QCoreApplication::QCoreApplication(int &argc, char **argv,
    int a2)' at once: nearly every other object of Qt can only be made after
    the application.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#QCoreApplication

    Parameters
    ----------

    argv : list
      The texts the program was started with, as 'sys.argv'. Passed on as Qt
      takes them: how many they are, and where the first one is.

    a2 : int
      Passed on as it is. May be left out, as in Qt: it is then 396288.
    """
    #  QCoreApplication::QCoreApplication(int &argc, char **argv, int a2)
    self._noteCreation(QCoreApplication, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplicationC1ERiPPci',
        *self._startTextsOf(argv), a2,
    ))
    self._getUglySide()

  @overload(QCoreApplicationPrivate)
  def __init__(self, p: QCoreApplicationPrivate) -> None:
    """
    Calls Qt's 'QCoreApplication::QCoreApplication(QCoreApplicationPrivate
    &p)' at once: nearly every other object of Qt can only be made after the
    application.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#QCoreApplication

    Parameters
    ----------

    p : QCoreApplicationPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QCoreApplication::QCoreApplication(QCoreApplicationPrivate &p)
    self._noteCreation(QCoreApplication, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplicationC1ER23QCoreApplicationPrivate',
        self._addressOf(p),
    ))
    self._getUglySide()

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

  def d_func(self) -> Optional[QCoreApplicationPrivate]:
    """
    Calls Qt's 'QCoreApplicationPrivate *QCoreApplication::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#d_func

    Returns
    -------

    Optional[QCoreApplicationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoreApplicationPrivate *QCoreApplication::d_func()
    address = self.uglySide.call('ritual_ZN16QCoreApplication6d_funcEv')
    from . import QCoreApplicationPrivate
    return QCoreApplicationPrivate._cuteAt(address)

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def notify(
      self,
      receiver: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::notify(QObject *a0, QEvent *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#notify

    Parameters
    ----------

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::notify(QObject *a0, QEvent *a1)
    ritual = 'ritual_ZN16QCoreApplication6notifyEP7QObjectP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QCoreApplication6notifyEP7QObjectP6QEvent'
    return self.uglySide.call(
        ritual, self._addressOf(receiver, 'QObject'), self._addressOf(event),
    )

  @overload(QPermission)
  def checkPermission(self, permission: QPermission) -> Qt.PermissionStatus:
    """
    Calls Qt's 'Qt::PermissionStatus QCoreApplication::checkPermission(const
    QPermission &permission)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#checkPermission

    Parameters
    ----------

    permission : QPermission
      Passed on as a value: Qt reads the C++ QPermission, which stays
      Python's own.

    Returns
    -------

    Qt.PermissionStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.PermissionStatus(number)' gives.
    """
    #  Qt::PermissionStatus QCoreApplication::checkPermission(const
    #      QPermission &permission)
    return Qt.PermissionStatus(self.uglySide.call(
        'ritual_ZN16QCoreApplication15checkPermissionERK11QPermission',
        self._valueOf(permission),
    ))

  @overload(QAbstractNativeEventFilter)
  @overload(NoneType)
  def installNativeEventFilter(
      self,
      filterObj: Optional[QAbstractNativeEventFilter],
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::installNativeEventFilter(QAbstractNativeEventFilter
    *filterObj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#installNativeEventFilter

    Parameters
    ----------

    filterObj : Optional[QAbstractNativeEventFilter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCoreApplication::installNativeEventFilter(
    #      QAbstractNativeEventFilter *filterObj)
    self.uglySide.call(
        'ritual_ZN16QCoreApplication24installNativeEventFilterEP26QAbstract'
        'NativeEventFilter',
        self._addressOf(filterObj),
    )

  @overload(QAbstractNativeEventFilter)
  @overload(NoneType)
  def removeNativeEventFilter(
      self,
      filterObj: Optional[QAbstractNativeEventFilter],
  ) -> None:
    """
    Calls Qt's 'void
    QCoreApplication::removeNativeEventFilter(QAbstractNativeEventFilter
    *filterObj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#removeNativeEventFilter

    Parameters
    ----------

    filterObj : Optional[QAbstractNativeEventFilter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCoreApplication::removeNativeEventFilter(
    #      QAbstractNativeEventFilter *filterObj)
    self.uglySide.call(
        'ritual_ZN16QCoreApplication23removeNativeEventFilterEP26QAbstractN'
        'ativeEventFilter',
        self._addressOf(filterObj),
    )

  def aboutToQuit(self) -> None:
    """
    Calls Qt's 'void QCoreApplication::aboutToQuit(QPrivateSignal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#aboutToQuit
    """
    #  void QCoreApplication::aboutToQuit(QPrivateSignal a0)
    self.uglySide.call(
        'ritual_ZN16QCoreApplication11aboutToQuitENS_14QPrivateSignalE',
    )

  def organizationNameChanged(self) -> None:
    """
    Calls Qt's 'void QCoreApplication::organizationNameChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#organizationNameChanged
    """
    #  void QCoreApplication::organizationNameChanged()
    self.uglySide.call(
        'ritual_ZN16QCoreApplication23organizationNameChangedEv',
    )

  def organizationDomainChanged(self) -> None:
    """
    Calls Qt's 'void QCoreApplication::organizationDomainChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#organizationDomainChanged
    """
    #  void QCoreApplication::organizationDomainChanged()
    self.uglySide.call(
        'ritual_ZN16QCoreApplication25organizationDomainChangedEv',
    )

  def applicationNameChanged(self) -> None:
    """
    Calls Qt's 'void QCoreApplication::applicationNameChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationNameChanged
    """
    #  void QCoreApplication::applicationNameChanged()
    self.uglySide.call(
        'ritual_ZN16QCoreApplication22applicationNameChangedEv',
    )

  def applicationVersionChanged(self) -> None:
    """
    Calls Qt's 'void QCoreApplication::applicationVersionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#applicationVersionChanged
    """
    #  void QCoreApplication::applicationVersionChanged()
    self.uglySide.call(
        'ritual_ZN16QCoreApplication25applicationVersionChangedEv',
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoreapplication.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::event(QEvent *a0)
    ritual = 'ritual_ZN16QCoreApplication5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QCoreApplication5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QEvent, QObject, QPostEventList)
  @overload(QEvent, QObject, NoneType)
  @overload(QEvent, NoneType, QPostEventList)
  @overload(QEvent, NoneType, NoneType)
  @overload(NoneType, QObject, QPostEventList)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, QPostEventList)
  @overload(NoneType, NoneType, NoneType)
  def compressEvent(
      self,
      event: Optional[QEvent],
      receiver: Optional[QObject],
      postedEvents: Optional[QPostEventList],
  ) -> bool:
    """
    Calls Qt's 'bool QCoreApplication::compressEvent(QEvent *a0, QObject
    *receiver, QPostEventList *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#compressEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    postedEvents : Optional[QPostEventList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCoreApplication::compressEvent(QEvent *a0, QObject *receiver,
    #      QPostEventList *a2)
    ritual = (
        'ritual_ZN16QCoreApplication13compressEventEP6QEventP7QObjectP14QPo'
        'stEventList')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QCoreApplication13compressEventEP6QEventP7QObject'
          'P14QPostEventList')
    return self.uglySide.call(
        ritual,
        self._addressOf(event), self._addressOf(receiver, 'QObject'),
        self._addressOf(postedEvents),
    )

  @overload(QPermission, WAIT['QtPrivate.QSlotObjectBase'], QObject)
  @overload(QPermission, WAIT['QtPrivate.QSlotObjectBase'], NoneType)
  @overload(QPermission, NoneType, QObject)
  @overload(QPermission, NoneType, NoneType)
  def requestPermissionImpl(
      self,
      permission: QPermission,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      context: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QCoreApplication::requestPermissionImpl(const
    QPermission &permission, QtPrivate::QSlotObjectBase *slotObj, const
    QObject *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#requestPermissionImpl

    Parameters
    ----------

    permission : QPermission
      Passed on as a value: Qt reads the C++ QPermission, which stays
      Python's own.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCoreApplication::requestPermissionImpl(const QPermission
    #      &permission, QtPrivate::QSlotObjectBase *slotObj, const QObject
    #      *context)
    self.uglySide.call(
        'ritual_ZN16QCoreApplication21requestPermissionImplERK11QPermission'
        'PN9QtPrivate15QSlotObjectBaseEPK7QObject',
        self._valueOf(permission), self._addressOf(slotObj,
        'QtPrivate::QSlotObjectBase'), self._addressOf(context, 'QObject'),
    )

  @overload(type)
  def nativeInterface(self, cls: type) -> Any:
    """
    Gives what the application is to the system it runs on, as one of
    Qt's native interfaces, as Qt's template 'NativeInterface
    *QCoreApplication::nativeInterface<NativeInterface>() const' does:
    'nativeInterface<QNativeInterface::QX11Application>()' is
    'nativeInterface(QNativeInterface.QX11Application)'. Written by hand,
    as Qt's: 'resolveInterface' of the class of the application, asked by
    the name and the revision Qt declares for the interface, and the cute
    object of the interface at the address it gives. The cute
    QGuiApplication and QApplication have this function from here, and
    ask their own 'resolveInterface', as theirs of C++ do.

    Qt writes the name, the revision and the application class of an
    interface where it declares it ('QT_DECLARE_NATIVE_INTERFACE'), for
    the C++ compiler alone: no ritual reads them. They stand here as Qt
    6.12.0 declares them, for each interface of an application it has.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#nativeInterface

    Parameters
    ----------

    cls : type
      The cute class of the interface, as
      'QNativeInterface.QX11Application' of QtGui.

    Returns
    -------

    Any
      The cute object of 'cls' standing for the interface. None where the
      application has no such interface, as on another system or another
      platform plugin.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: 'cls' is no native interface of an
      application, or one of an application class this application is
      not, as QX11Application for a QCoreApplication that is no
      QGuiApplication. Nothing reaches C++ then.
    """
    #  Qt's QT_DECLARE_NATIVE_INTERFACE lines for applications, of
    #  qcoreapplication_platform.h, qguiapplication_platform.h and
    #  qguiapplication_p.h: the revision, and the class the interface is of.
    declared = {
        'QNativeInterface::QAndroidApplication': (1, 'QCoreApplication'),
        'QNativeInterface::QX11Application': (1, 'QGuiApplication'),
        'QNativeInterface::QWaylandApplication': (2, 'QGuiApplication'),
        'QNativeInterface::QVisionOSApplication': (1, 'QGuiApplication'),
        'QNativeInterface::Private::QWindowsApplication': (
            1, 'QGuiApplication'),
    }
    #  The cute class itself: a class of a program built on one stands
    #  for no class of C++ that Qt's object could be.
    qtClass = vars(cls).get('__qt_class__', None)
    if qtClass not in declared:
      infoSpec = """Qt's 'nativeInterface' takes the cute class of a
      native interface of an application, as
      QNativeInterface.QX11Application, and '%s' is none Qt 6.12.0
      declares."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    revision, base = declared[qtClass]
    if not any(vars(each).get('__qt_class__', None) == base
               for each in type(self).__mro__):
      infoSpec = """'%s' is a native interface of a %s, and this
      application is a '%s', which is none."""
      info = infoSpec % (cls.__name__, base, type(self).__name__)
      raise TypeError(' '.join(info.split()))
    #  Qt names an interface by its own name alone, without what it is
    #  written inside.
    address = self.resolveInterface(qtClass.rpartition('::')[2], revision)
    return cls._cuteAt(address)

  @overload(QPermission, Callable)
  def requestPermission(
      self,
      permission: QPermission,
      functor: Callable,
  ) -> None:
    """
    Requests a permission and has a function called with the answer, as
    Qt's template 'void QCoreApplication::requestPermission(const
    QPermission &permission, Functor &&functor)' does. Written by hand, as
    Qt's: 'requestPermission(permission, None, functor)'; see the form
    taking a context.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#requestPermission
    """
    self.requestPermission(permission, None, functor)

  @overload(QPermission, QObject, Callable)
  @overload(QPermission, NoneType, Callable)
  def requestPermission(
      self,
      permission: QPermission,
      context: Optional[QObject],
      functor: Callable,
  ) -> None:
    """
    Requests a permission and has a function called with the answer in
    the context of an object, as Qt's template 'void
    QCoreApplication::requestPermission(const QPermission &permission,
    const QObject *context, Functor functor)' does. Written by hand: a
    ritual written by hand runs Qt's template with a functor of C++ that
    calls the function of Python.

    Qt calls the function once, from its loop of events, in the thread of
    the context, with a QPermission whose 'status' says what was
    answered; where Qt has removed the context by then, it is not
    called. Python holds the function until Qt lets go of the request,
    answered or not. What the function raises is raised where Python
    was, by 'Rituals.keepException'.

    A function of the class of the context, read through the class as C++
    writes '&Receiver::slot', is called on the context:
    'requestPermission(permission, receiver, Receiver.slot)' is
    'requestPermission(permission, receiver, receiver.slot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoreapplication.html#requestPermission-1

    Parameters
    ----------

    permission : QPermission
      Passed on as a value: Qt reads the C++ QPermission, which stays
      Python's own.

    context : Optional[QObject]
      The object the request goes with. None is no object, as in Qt's
      form without one: the function is then called in the main thread.

    functor : Callable
      The function, called with a copy of the QPermission that Python
      owns, or with nothing where it takes nothing.

    Raises
    ------

    TypeError
      The function can be called neither with one argument nor with
      nothing, which the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    import itertools
    from ..cute import Signal
    name = getattr(functor, '__name__', None)
    if context is not None and isinstance(name, str) and getattr(
        type(context), name, None) is functor:
      #  The function the class of the context holds under that name:
      #  read through the context, a method of it.
      functor = getattr(context, name)
    try:
      signature = inspect.signature(functor)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is handed the
      #  permission.
      signature = None
    count = 1
    if Signal._findDispatcher(functor) is not None:
      #  A cute function of overloads: the most that one of its forms
      #  takes, as a signal counts it.
      count = Signal._countTaken(functor, 1)
    elif signature is not None:
      try:
        signature.bind(permission)
      except TypeError:
        count = 0
        try:
          signature.bind()
        except TypeError as typeError:
          infoSpec = """Qt's 'requestPermission' takes a function it can
          call with the QPermission or with nothing, and %r cannot be
          called so: %s."""
          info = infoSpec % (functor, typeError)
          raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__permission_functions__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function of each request by its key, with whether it takes
      #  the permission, the two functions of C every request calls, and
      #  the next key.
      waiting = dict()

      def call(key: int, address: int) -> None:
        """Hands the answer of a request to its function, for Qt."""
        try:
          function, takes = waiting[key]
          if not takes:
            function()
            return
          #  The QPermission is Qt's own, for this call alone: the
          #  function gets a copy Python owns.
          from . import QPermission
          copy = Rituals.callFrom(
              'QtCore', 'ritual_ZN11QPermissionC1ERKS_', address)
          function(QPermission._cuteOwning(copy))
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function of a request Qt is done with."""
        waiting.pop(key, None)

      state = (
          waiting,
          ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)(call),
          ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__permission_functions__', state)
    waiting, call, drop, keys = state
    key = next(keys)
    waiting[key] = (functor, count)
    try:
      self.uglySide.call(
          'ritual_cute_request_permission', self._valueOf(permission),
          self._addressOf(context, 'QObject'),
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key,
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise
