"""
QDesktopUnixServices binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdesktopunixservices_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDesktopUnixServices to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import QPlatformServices

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QUrl
  from . import QPlatformServiceColorPicker, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesktopUnixServices(QPlatformServices):
  """
  The cute side of Qt's QDesktopUnixServices: a plain Python object standing
  in front of one C++ QDesktopUnixServices.

  It is built on the cute 'QPlatformServices', as Qt's QDesktopUnixServices
  is built on Qt's QPlatformServices, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesktopUnixServices that has a ritual and that
  Python can call so far, 15 names in all: 'desktopEnvironment',
  'hasCapability', 'openUrl', 'openDocument', 'colorPicker',
  'setApplicationBadge', 'portalWindowIdentifier',
  'registerDBusMenuForWindow', 'unregisterDBusMenuForWindow',
  'launchProcess', 'portalFocusWindowIdentifier',
  'openDocumentWithoutPortal', 'openDocumentWithPortal',
  'openUrlWithoutPortal', 'openUrlWithPortal'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QDesktopUnixServices that
  Python can read are attributes, 5 in all: 'm_webBrowser',
  'm_documentLauncher', 'm_watcher', 'm_hasNoPortal',
  'm_hasScreenshotPortalWithColorPicking'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesktopUnixServices::~QDesktopUnixServices()': the destructor:
    Python never removes a C++ QDesktopUnixServices.
  - Qt's 'writes the data member QPointer<QDBusPendingCallWatcher>
    QDesktopUnixServices::m_watcher': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 18 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QDesktopUnixServices is created at the first use, not by
    'QDesktopUnixServices(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesktopUnixServices.
  - Each name of Qt's QDesktopUnixServices that has no cute function yet,
    'runWithXdgActivationToken', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDesktopUnixServices, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class LaunchType(CuteNum, scoped=True):
    """
    The enum 'QDesktopUnixServices::LaunchType' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Browser = Kee[int](0)
    Document = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesktopUnixServices'

  #  A C++ QDesktopUnixServices Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesktopUnixServices'

  #  The functions Qt calls itself that QDesktopUnixServices is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'portalWindowIdentifier': (
          ('_ZN20QDesktopUnixServices22portalWindowIdentifierEP7QWindow',
           ('address', 'text', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'registerDBusMenuForWindow': (
          ('_ZN20QDesktopUnixServices25registerDBusMenuForWindowEP7QWindowR'
           'K7QStringS4_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'unregisterDBusMenuForWindow': (
          ('_ZN20QDesktopUnixServices27unregisterDBusMenuForWindowEP7QWindo'
           'w',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDesktopUnixServices, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_webBrowser = Field()
  m_documentLauncher = Field()
  m_watcher = Field()
  m_hasNoPortal = Field()
  m_hasScreenshotPortalWithColorPicking = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_webBrowser.GET
  def _getM_webBrowser(self) -> str:
    """
    Reads Qt's data member 'QString QDesktopUnixServices::m_webBrowser'.
    """
    #  reads the data member QString QDesktopUnixServices::m_webBrowser
    return self.uglySide.call(
        'ritual_get_20QDesktopUnixServices12m_webBrowser',
    )

  @m_documentLauncher.GET
  def _getM_documentLauncher(self) -> str:
    """
    Reads Qt's data member 'QString
    QDesktopUnixServices::m_documentLauncher'.
    """
    #  reads the data member QString QDesktopUnixServices::m_documentLauncher
    return self.uglySide.call(
        'ritual_get_20QDesktopUnixServices18m_documentLauncher',
    )

  @m_watcher.GET
  def _getM_watcher(self) -> Optional[QDBusPendingCallWatcher]:
    """
    Reads Qt's data member 'QPointer<QDBusPendingCallWatcher>
    QDesktopUnixServices::m_watcher'.
    """
    #  reads the data member QPointer<QDBusPendingCallWatcher>
    #      QDesktopUnixServices::m_watcher
    address = self.uglySide.call(
        'ritual_get_20QDesktopUnixServices9m_watcher',
    )
    from ..QtDBus import QDBusPendingCallWatcher
    return QDBusPendingCallWatcher._cuteAt(address)

  @m_hasNoPortal.GET
  def _getM_hasNoPortal(self) -> bool:
    """
    Reads Qt's data member 'bool QDesktopUnixServices::m_hasNoPortal'.
    """
    #  reads the data member bool QDesktopUnixServices::m_hasNoPortal
    return self.uglySide.call(
        'ritual_get_20QDesktopUnixServices13m_hasNoPortal',
    )

  @m_hasScreenshotPortalWithColorPicking.GET
  def _getM_hasScreenshotPortalWithColorPicking(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDesktopUnixServices::m_hasScreenshotPortalWithColorPicking'.
    """
    #  reads the data member bool
    #      QDesktopUnixServices::m_hasScreenshotPortalWithColorPicking
    return self.uglySide.call(
        'ritual_get_20QDesktopUnixServices37m_hasScreenshotPortalWithColorP'
        'icking',
    )

  def desktopEnvironment(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QDesktopUnixServices::desktopEnvironment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#desktopEnvironment

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QDesktopUnixServices::desktopEnvironment() const
    ritual = 'ritual_ZNK20QDesktopUnixServices18desktopEnvironmentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QDesktopUnixServices18desktopEnvironmentEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QPlatformServices.Capability)
  def hasCapability(self, capability: QPlatformServices.Capability) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::hasCapability(Capability
    capability) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#hasCapability

    Parameters
    ----------

    capability : QPlatformServices.Capability
      Passed on as its number.
    """
    #  bool QDesktopUnixServices::hasCapability(Capability capability) const
    ritual = (
        'ritual_ZNK20QDesktopUnixServices13hasCapabilityEN17QPlatformServic'
        'es10CapabilityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QDesktopUnixServices13hasCapabilityEN17QPlatform'
          'Services10CapabilityE')
    return self.uglySide.call(ritual, capability.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_webBrowser.SET
  def _setM_webBrowser(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDesktopUnixServices::m_webBrowser'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_webBrowser', value, str)
    #  writes the data member QString QDesktopUnixServices::m_webBrowser
    self.uglySide.call(
        'ritual_set_20QDesktopUnixServices12m_webBrowser', value,
    )

  @m_documentLauncher.SET
  def _setM_documentLauncher(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDesktopUnixServices::m_documentLauncher'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_documentLauncher', value, str)
    #  writes the data member QString
    #      QDesktopUnixServices::m_documentLauncher
    self.uglySide.call(
        'ritual_set_20QDesktopUnixServices18m_documentLauncher', value,
    )

  @m_hasNoPortal.SET
  def _setM_hasNoPortal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDesktopUnixServices::m_hasNoPortal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasNoPortal', value, bool)
    #  writes the data member bool QDesktopUnixServices::m_hasNoPortal
    self.uglySide.call(
        'ritual_set_20QDesktopUnixServices13m_hasNoPortal', value,
    )

  @m_hasScreenshotPortalWithColorPicking.SET
  def _setM_hasScreenshotPortalWithColorPicking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDesktopUnixServices::m_hasScreenshotPortalWithColorPicking'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'm_hasScreenshotPortalWithColorPicking', value, bool)
    #  writes the data member bool
    #      QDesktopUnixServices::m_hasScreenshotPortalWithColorPicking
    self.uglySide.call(
        'ritual_set_20QDesktopUnixServices37m_hasScreenshotPortalWithColorP'
        'icking',
        value,
    )

  @overload(int)
  def setApplicationBadge(self, number: int) -> None:
    """
    Calls Qt's 'void QDesktopUnixServices::setApplicationBadge(qint64
    number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#setApplicationBadge

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void QDesktopUnixServices::setApplicationBadge(qint64 number)
    self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices19setApplicationBadgeEx', number,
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
    'QDesktopUnixServices::QDesktopUnixServices()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#QDesktopUnixServices
    """
    #  QDesktopUnixServices::QDesktopUnixServices()
    self._noteCreation(QDesktopUnixServices, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QDesktopUnixServicesC1Ev',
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

  @overload(QUrl)
  def openUrl(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qdesktopunixservices.html#openUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QDesktopUnixServices::openUrl(const QUrl &url)
    ritual = 'ritual_ZN20QDesktopUnixServices7openUrlERK4QUrl'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDesktopUnixServices7openUrlERK4QUrl'
    return self.uglySide.call(ritual, self._valueOf(url))

  @overload(QUrl)
  def openDocument(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openDocument(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#openDocument

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QDesktopUnixServices::openDocument(const QUrl &url)
    ritual = 'ritual_ZN20QDesktopUnixServices12openDocumentERK4QUrl'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDesktopUnixServices12openDocumentERK4QUrl'
    return self.uglySide.call(ritual, self._valueOf(url))

  @overload()
  @overload(QWindow)
  @overload(NoneType)
  def colorPicker(
      self,
      parent: Optional[QWindow] = None,
  ) -> Optional[QPlatformServiceColorPicker]:
    """
    Calls Qt's 'QPlatformServiceColorPicker
    *QDesktopUnixServices::colorPicker(QWindow *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#colorPicker

    Parameters
    ----------

    parent : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QPlatformServiceColorPicker]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformServiceColorPicker *QDesktopUnixServices::colorPicker(QWindow
    #      *parent)
    ritual = 'ritual_ZN20QDesktopUnixServices11colorPickerEP7QWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDesktopUnixServices11colorPickerEP7QWindow'
    address = self.uglySide.call(ritual, self._addressOf(parent))
    from . import QPlatformServiceColorPicker
    return QPlatformServiceColorPicker._cuteAt(address)

  @overload(QWindow)
  @overload(NoneType)
  def portalWindowIdentifier(self, window: Optional[QWindow]) -> str:
    """
    Calls Qt's 'QString QDesktopUnixServices::portalWindowIdentifier(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#portalWindowIdentifier

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDesktopUnixServices::portalWindowIdentifier(QWindow *window)
    ritual = (
        'ritual_ZN20QDesktopUnixServices22portalWindowIdentifierEP7QWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QDesktopUnixServices22portalWindowIdentifierEP7QW'
          'indow')
    return self.uglySide.call(ritual, self._addressOf(window))

  @overload(QWindow, str, str)
  @overload(NoneType, str, str)
  def registerDBusMenuForWindow(
      self,
      window: Optional[QWindow],
      service: str,
      path: str,
  ) -> None:
    """
    Calls Qt's 'void QDesktopUnixServices::registerDBusMenuForWindow(QWindow
    *window, const QString &service, const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    service : str
      Passed on as it is: a QString is made of it for the call.

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDesktopUnixServices::registerDBusMenuForWindow(QWindow *window,
    #      const QString &service, const QString &path)
    ritual = (
        'ritual_ZN20QDesktopUnixServices25registerDBusMenuForWindowEP7QWind'
        'owRK7QStringS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QDesktopUnixServices25registerDBusMenuForWindowEP'
          '7QWindowRK7QStringS4_')
    self.uglySide.call(ritual, self._addressOf(window), service, path)

  @overload(QWindow)
  @overload(NoneType)
  def unregisterDBusMenuForWindow(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void
    QDesktopUnixServices::unregisterDBusMenuForWindow(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDesktopUnixServices::unregisterDBusMenuForWindow(QWindow
    #      *window)
    ritual = (
        'ritual_ZN20QDesktopUnixServices27unregisterDBusMenuForWindowEP7QWi'
        'ndow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QDesktopUnixServices27unregisterDBusMenuForWindow'
          'EP7QWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(LaunchType, QUrl, str)
  def launchProcess(
      self,
      type: LaunchType,
      url: QUrl,
      xdgActivationToken: str,
  ) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::launchProcess(LaunchType type,
    const QUrl &url, const QString &xdgActivationToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#launchProcess

    Parameters
    ----------

    type : LaunchType
      Passed on as its number.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    xdgActivationToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDesktopUnixServices::launchProcess(LaunchType type, const QUrl
    #      &url, const QString &xdgActivationToken)
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices13launchProcessENS_10LaunchTypeERK4'
        'QUrlRK7QString',
        type.value, self._valueOf(url), xdgActivationToken,
    )

  def portalFocusWindowIdentifier(self) -> str:
    """
    Calls Qt's 'QString QDesktopUnixServices::portalFocusWindowIdentifier()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDesktopUnixServices::portalFocusWindowIdentifier()
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices27portalFocusWindowIdentifierEv',
    )

  @overload(QUrl, str)
  def openDocumentWithoutPortal(
      self,
      url: QUrl,
      xdgActivationToken: str,
  ) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openDocumentWithoutPortal(const
    QUrl &url, const QString &xdgActivationToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    xdgActivationToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDesktopUnixServices::openDocumentWithoutPortal(const QUrl &url,
    #      const QString &xdgActivationToken)
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices25openDocumentWithoutPortalERK4QUrl'
        'RK7QString',
        self._valueOf(url), xdgActivationToken,
    )

  @overload(QUrl, str)
  def openDocumentWithPortal(
      self,
      url: QUrl,
      xdgActivationToken: str,
  ) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openDocumentWithPortal(const QUrl
    &url, const QString &xdgActivationToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#openDocumentWithPortal

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    xdgActivationToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDesktopUnixServices::openDocumentWithPortal(const QUrl &url,
    #      const QString &xdgActivationToken)
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices22openDocumentWithPortalERK4QUrlRK7'
        'QString',
        self._valueOf(url), xdgActivationToken,
    )

  @overload(QUrl, str)
  def openUrlWithoutPortal(self, url: QUrl, xdgActivationToken: str) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openUrlWithoutPortal(const QUrl
    &url, const QString &xdgActivationToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#openUrlWithoutPortal

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    xdgActivationToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDesktopUnixServices::openUrlWithoutPortal(const QUrl &url, const
    #      QString &xdgActivationToken)
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices20openUrlWithoutPortalERK4QUrlRK7QS'
        'tring',
        self._valueOf(url), xdgActivationToken,
    )

  @overload(QUrl, str)
  def openUrlWithPortal(self, url: QUrl, xdgActivationToken: str) -> bool:
    """
    Calls Qt's 'bool QDesktopUnixServices::openUrlWithPortal(const QUrl &url,
    const QString &xdgActivationToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopunixservices.html#openUrlWithPortal

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    xdgActivationToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDesktopUnixServices::openUrlWithPortal(const QUrl &url, const
    #      QString &xdgActivationToken)
    return self.uglySide.call(
        'ritual_ZN20QDesktopUnixServices17openUrlWithPortalERK4QUrlRK7QStri'
        'ng',
        self._valueOf(url), xdgActivationToken,
    )

  @staticmethod
  def runWithXdgActivationToken(*__, **_) -> Never:
    """
    Qt's 'QDesktopUnixServices::runWithXdgActivationToken': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QDesktopUnixServices.runWithXdgActivationToken' has no cute "
        "function yet. Qt's "
        "'QDesktopUnixServices::runWithXdgActivationToken': a template: a "
        "pattern and no single function.")
