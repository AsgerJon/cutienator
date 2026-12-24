"""
QWebEnginePage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginepage.h, Qt 6.12.0. Changes made here are lost,
#  save 'findText', 'toHtml', 'toPlainText', written by hand on 2026-12-06,
#  and 'runJavaScript', 'printToPdf', '_paperOfQt', '_checkNamed', 'action',
#  'save', 'setLifecycleState', '_refuseDiscarded', written by hand on
#  2026-12-16, and 'setWebChannel', written by hand on 2026-12-20, and
#  'findText', written by hand on 2026-12-23, and '__checked_writes__',
#  written by hand on 2026-12-23, and 'chooseFiles', written by hand on
#  2026-12-24, and 'settings', 'scripts', written by hand on 2026-12-24, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList
from . import QWebEngineDownloadRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QMetaObject, QPointF, QRect
  from ..QtCore import QSizeF, QString, QUrl
  from ..QtGui import QAction, QColor, QIcon, QPageLayout, QPageRanges
  from ..QtNetwork import QAuthenticator
  from . import QWebEngineCertificateError
  from . import QWebEngineClientCertificateSelection
  from . import QWebEngineDesktopMediaRequest
  from . import QWebEngineFileSystemAccessRequest, QWebEngineFindTextResult
  from . import QWebEngineFrame, QWebEngineFullScreenRequest
  from . import QWebEngineHistory, QWebEngineHttpRequest
  from . import QWebEngineLoadingInfo, QWebEngineNavigationRequest
  from . import QWebEngineNewWindowRequest, QWebEnginePermission
  from . import QWebEngineProfile, QWebEngineQuotaRequest
  from . import QWebEngineRegisterProtocolHandlerRequest
  from . import QWebEngineScriptCollection, QWebEngineSettings
  from . import QWebEngineUrlRequestInterceptor, QWebEngineWebAuthUxRequest
  from ..QtWebChannel import QWebChannel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QEvent = WAIT['QEvent']
  QIcon = WAIT['QIcon']
  QPageLayout = WAIT['QPageLayout']
  QPageRanges = WAIT['QPageRanges']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QSizeF = WAIT['QSizeF']
  QString = WAIT['QString']
  QUrl = WAIT['QUrl']
  QWebChannel = WAIT['QWebChannel']
  QWebEngineCertificateError = WAIT['QWebEngineCertificateError']
  QWebEngineClientCertificateSelection = WAIT['QWebEngineClientCertificateSelection']
  QWebEngineDesktopMediaRequest = WAIT['QWebEngineDesktopMediaRequest']
  QWebEngineFileSystemAccessRequest = WAIT['QWebEngineFileSystemAccessRequest']
  QWebEngineFindTextResult = WAIT['QWebEngineFindTextResult']
  QWebEngineFrame = WAIT['QWebEngineFrame']
  QWebEngineFullScreenRequest = WAIT['QWebEngineFullScreenRequest']
  QWebEngineHttpRequest = WAIT['QWebEngineHttpRequest']
  QWebEngineLoadingInfo = WAIT['QWebEngineLoadingInfo']
  QWebEngineNavigationRequest = WAIT['QWebEngineNavigationRequest']
  QWebEngineNewWindowRequest = WAIT['QWebEngineNewWindowRequest']
  QWebEnginePermission = WAIT['QWebEnginePermission']
  QWebEngineProfile = WAIT['QWebEngineProfile']
  QWebEngineQuotaRequest = WAIT['QWebEngineQuotaRequest']
  QWebEngineRegisterProtocolHandlerRequest = WAIT['QWebEngineRegisterProtocolHandlerRequest']
  QWebEngineUrlRequestInterceptor = WAIT['QWebEngineUrlRequestInterceptor']
  QWebEngineWebAuthUxRequest = WAIT['QWebEngineWebAuthUxRequest']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEnginePage(QObject):
  """
  The cute side of Qt's QWebEnginePage: a plain Python object standing in
  front of one C++ QWebEnginePage.

  It is built on the cute 'QObject', as Qt's QWebEnginePage is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEnginePage that has a ritual and that Python can
  call so far, 105 names in all: 'metaObject', 'tr', 'history',
  'hasSelection', 'selectedText', 'profile', 'action', 'triggerAction',
  'replaceMisspelledWord', 'event', 'setFeaturePermission', 'isLoading',
  'load', 'download', 'setHtml', 'setContent', 'title', 'setUrl', 'url',
  'requestedUrl', 'iconUrl', 'icon', 'zoomFactor', 'setZoomFactor',
  'scrollPosition', 'contentsSize', 'runJavaScript', 'scripts', 'settings',
  'webChannel', 'setWebChannel', 'backgroundColor', 'setBackgroundColor',
  'save', 'isAudioMuted', 'setAudioMuted', 'recentlyAudible',
  'renderProcessPid', 'printToPdf', 'setInspectedPage', 'inspectedPage',
  'setDevToolsPage', 'devToolsPage', 'devToolsId',
  'setUrlRequestInterceptor', 'lifecycleState', 'setLifecycleState',
  'recommendedState', 'isVisible', 'setVisible', 'mainFrame',
  'findFrameByName', 'acceptAsNewWindow', 'loadStarted', 'loadProgress',
  'loadFinished', 'loadingChanged', 'linkHovered', 'selectionChanged',
  'geometryChangeRequested', 'windowCloseRequested',
  'featurePermissionRequested', 'featurePermissionRequestCanceled',
  'fullScreenRequested', 'permissionRequested', 'quotaRequested',
  'registerProtocolHandlerRequested', 'fileSystemAccessRequested',
  'selectClientCertificate', 'authenticationRequired',
  'proxyAuthenticationRequired', 'renderProcessTerminated',
  'desktopMediaRequested', 'certificateError', 'navigationRequested',
  'newWindowRequested', 'titleChanged', 'urlChanged', 'iconUrlChanged',
  'iconChanged', 'zoomFactorChanged', 'scrollPositionChanged',
  'contentsSizeChanged', 'audioMutedChanged', 'recentlyAudibleChanged',
  'renderProcessPidChanged', 'pdfPrintingFinished', 'printRequested',
  'printRequestedByFrame', 'visibleChanged', 'lifecycleStateChanged',
  'recommendedStateChanged', 'findTextFinished', '_q_aboutToDelete',
  'webAuthUxRequested', 'createWindow', 'chooseFiles', 'javaScriptAlert',
  'javaScriptConfirm', 'javaScriptPrompt', 'javaScriptConsoleMessage',
  'acceptNavigationRequest', 'findText', 'toHtml', 'toPlainText'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEnginePage::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWebEnginePage::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QWebEnginePage::~QWebEnginePage()': the destructor: Python never
    removes a C++ QWebEnginePage.
  - Qt's 'void QWebEnginePage::runJavaScript(const QString &script,
    std::nullptr_t a1)': takes in Python what 'void
    QWebEnginePage::runJavaScript(const QString &scriptSource, quint32
    worldId)' takes.
  - Qt's 'void QWebEnginePage::runJavaScript(const QString &script, quint32
    worldId, std::nullptr_t a2)': takes in Python what 'void
    QWebEnginePage::runJavaScript(const QString &scriptSource, quint32
    worldId)' takes.

  What has no ritual
  ------------------

  4 of the 125 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEnginePage is created at the first use, not by
    'QWebEnginePage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWebEnginePage.
  - Qt tells when it has removed the C++ QWebEnginePage. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's functions taking a function of C++, 'findText', 'toHtml',
    'toPlainText', 'runJavaScript' and 'printToPdf', are written by hand,
    each on a ritual written by hand: any function of Python is taken, as
    'page.toHtml(lambda html: ...)', and one Qt could not call with what it
    hands over is refused with 'TypeError' before C++. Python holds it
    until Qt lets go of it, after Qt called it, and what it raises is
    raised where Python was, by 'Rituals.keepException'. None is refused
    where Qt calls the function it is given ('toHtml', 'toPlainText') and
    where nothing else would have the result ('printToPdf'), and is no
    function for 'findText' and 'runJavaScript'.
  """

  #  The enums Qt writes inside QWebEnginePage, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Feature(CuteNum):
    """
    The enum 'QWebEnginePage::Feature' of Qt, with the 10 names Qt gives in
    it.
    """

    Notifications = Kee[int](0)
    Geolocation = Kee[int](1)
    MediaAudioCapture = Kee[int](2)
    MediaVideoCapture = Kee[int](3)
    MediaAudioVideoCapture = Kee[int](4)
    MouseLock = Kee[int](5)
    DesktopVideoCapture = Kee[int](6)
    DesktopAudioVideoCapture = Kee[int](7)
    ClipboardReadWrite = Kee[int](8)
    LocalFontsAccess = Kee[int](9)

  class FileSelectionMode(CuteNum):
    """
    The enum 'QWebEnginePage::FileSelectionMode' of Qt, with the 4 names Qt
    gives in it.
    """

    FileSelectOpen = Kee[int](0)
    FileSelectOpenMultiple = Kee[int](1)
    FileSelectUploadFolder = Kee[int](2)
    FileSelectSave = Kee[int](3)

  class FindFlag(CuteFlags):
    """
    The flags enum 'QWebEnginePage::FindFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QWebEnginePage::FindFlags'.
    """

    FindBackward = 0x1
    FindCaseSensitively = 0x2

  FindFlags = FindFlag

  class JavaScriptConsoleMessageLevel(CuteNum):
    """
    The enum 'QWebEnginePage::JavaScriptConsoleMessageLevel' of Qt, with the
    3 names Qt gives in it.
    """

    InfoMessageLevel = Kee[int](0)
    WarningMessageLevel = Kee[int](1)
    ErrorMessageLevel = Kee[int](2)

  class LifecycleState(CuteNum, scoped=True):
    """
    The enum 'QWebEnginePage::LifecycleState' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Active = Kee[int](0)
    Frozen = Kee[int](1)
    Discarded = Kee[int](2)

  class NavigationType(CuteNum):
    """
    The enum 'QWebEnginePage::NavigationType' of Qt, with the 7 names Qt
    gives in it.
    """

    NavigationTypeLinkClicked = Kee[int](0)
    NavigationTypeTyped = Kee[int](1)
    NavigationTypeFormSubmitted = Kee[int](2)
    NavigationTypeBackForward = Kee[int](3)
    NavigationTypeReload = Kee[int](4)
    NavigationTypeOther = Kee[int](5)
    NavigationTypeRedirect = Kee[int](6)

  class PermissionPolicy(CuteNum):
    """
    The enum 'QWebEnginePage::PermissionPolicy' of Qt, with the 3 names Qt
    gives in it.
    """

    PermissionUnknown = Kee[int](0)
    PermissionGrantedByUser = Kee[int](1)
    PermissionDeniedByUser = Kee[int](2)

  class RenderProcessTerminationStatus(CuteNum):
    """
    The enum 'QWebEnginePage::RenderProcessTerminationStatus' of Qt, with the
    4 names Qt gives in it.
    """

    NormalTerminationStatus = Kee[int](0)
    AbnormalTerminationStatus = Kee[int](1)
    CrashedTerminationStatus = Kee[int](2)
    KilledTerminationStatus = Kee[int](3)

  class WebAction(CuteNum):
    """
    The enum 'QWebEnginePage::WebAction' of Qt, with the 49 names Qt gives in
    it.
    """

    NoWebAction = Kee[int](-1)
    Back = Kee[int](0)
    Forward = Kee[int](1)
    Stop = Kee[int](2)
    Reload = Kee[int](3)
    Cut = Kee[int](4)
    Copy = Kee[int](5)
    Paste = Kee[int](6)
    Undo = Kee[int](7)
    Redo = Kee[int](8)
    SelectAll = Kee[int](9)
    ReloadAndBypassCache = Kee[int](10)
    PasteAndMatchStyle = Kee[int](11)
    OpenLinkInThisWindow = Kee[int](12)
    OpenLinkInNewWindow = Kee[int](13)
    OpenLinkInNewTab = Kee[int](14)
    CopyLinkToClipboard = Kee[int](15)
    DownloadLinkToDisk = Kee[int](16)
    CopyImageToClipboard = Kee[int](17)
    CopyImageUrlToClipboard = Kee[int](18)
    DownloadImageToDisk = Kee[int](19)
    CopyMediaUrlToClipboard = Kee[int](20)
    ToggleMediaControls = Kee[int](21)
    ToggleMediaLoop = Kee[int](22)
    ToggleMediaPlayPause = Kee[int](23)
    ToggleMediaMute = Kee[int](24)
    DownloadMediaToDisk = Kee[int](25)
    InspectElement = Kee[int](26)
    ExitFullScreen = Kee[int](27)
    RequestClose = Kee[int](28)
    Unselect = Kee[int](29)
    SavePage = Kee[int](30)
    OpenLinkInNewBackgroundTab = Kee[int](31)
    ViewSource = Kee[int](32)
    ToggleBold = Kee[int](33)
    ToggleItalic = Kee[int](34)
    ToggleUnderline = Kee[int](35)
    ToggleStrikethrough = Kee[int](36)
    AlignLeft = Kee[int](37)
    AlignCenter = Kee[int](38)
    AlignRight = Kee[int](39)
    AlignJustified = Kee[int](40)
    Indent = Kee[int](41)
    Outdent = Kee[int](42)
    InsertOrderedList = Kee[int](43)
    InsertUnorderedList = Kee[int](44)
    ChangeTextDirectionLTR = Kee[int](45)
    ChangeTextDirectionRTL = Kee[int](46)
    WebActionCount = Kee[int](47)

  class WebWindowType(CuteNum):
    """
    The enum 'QWebEnginePage::WebWindowType' of Qt, with the 4 names Qt gives
    in it.
    """

    WebBrowserWindow = Kee[int](0)
    WebBrowserTab = Kee[int](1)
    WebDialog = Kee[int](2)
    WebBrowserBackgroundTab = Kee[int](3)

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
    Calls Qt's 'QString QWebEnginePage::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#tr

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
    #  QString QWebEnginePage::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN14QWebEnginePage2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _paperOfQt() -> QPageLayout:
    """Gives the layout Qt's header writes where 'printToPdf' is handed none:
    A4, upright, with no margins. Written by hand on 2026-12-16."""
    from ..QtCore import QMarginsF
    from ..QtGui import QPageLayout, QPageSize
    return QPageLayout(
        QPageSize(QPageSize.PageSizeId.A4), QPageLayout.Orientation.Portrait,
        QMarginsF())

  @staticmethod
  def _checkNamed(member: CuteNum, *refused: CuteNum) -> None:
    """
    Refuses a number an enumerating class of the web engine has no name for,
    as 'WebAction(5000)', where Qt reads by it without looking. Written by
    hand on 2026-12-16, for 'action', 'save' and 'setLifecycleState', and for
    the functions of QWebEngineView and QQuickWebEngineView that are like
    them.

    Parameters
    ----------

    member : CuteNum
      What the program gave.

    *refused : CuteNum
      The members that have a name and stand for nothing, as
      'WebActionCount'.

    Raises
    ------

    ValueError
      'member' has no name, or is one of 'refused'.
    """
    cls = type(member)
    if cls.isNameless(member) or any(member is one for one in refused):
      infoSpec = """%s stands for nothing: Qt reads by the number of a
      '%s' without looking whether there is one."""
      info = infoSpec % (member, cls.__qualname__)
      raise ValueError(' '.join(info.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEnginePage'
  #  What is looked at first where one of these properties is read or written
  #  by its name; see 'CheckedProperties'.
  __checked_writes__ = ('lifecycleState',)
  #  The signals Qt declares in QWebEnginePage, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'loadStarted', 'loadProgress', 'loadFinished', 'loadingChanged',
      'linkHovered', 'selectionChanged', 'geometryChangeRequested',
      'windowCloseRequested', 'featurePermissionRequested',
      'featurePermissionRequestCanceled', 'fullScreenRequested',
      'permissionRequested', 'quotaRequested',
      'registerProtocolHandlerRequested', 'fileSystemAccessRequested',
      'selectClientCertificate', 'authenticationRequired',
      'proxyAuthenticationRequired', 'renderProcessTerminated',
      'desktopMediaRequested', 'certificateError', 'navigationRequested',
      'newWindowRequested', 'titleChanged', 'urlChanged', 'iconUrlChanged',
      'iconChanged', 'zoomFactorChanged', 'scrollPositionChanged',
      'contentsSizeChanged', 'audioMutedChanged', 'recentlyAudibleChanged',
      'renderProcessPidChanged', 'pdfPrintingFinished', 'printRequested',
      'printRequestedByFrame', 'visibleChanged', 'lifecycleStateChanged',
      'recommendedStateChanged', 'findTextFinished', '_q_aboutToDelete',
      'webAuthUxRequested',
  )

  #  What C++ makes a QWebEnginePage of, unasked, where a QWebEnginePage is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QWebEnginePage is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWebEngineProfile',)

  #  A C++ QWebEnginePage Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebEnginePage'

  #  The functions Qt calls itself that QWebEnginePage is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'triggerAction': (
          ('_ZN14QWebEnginePage13triggerActionENS_9WebActionEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtWebEngineCore:QWebEnginePage.WebAction'),
               ('bool', 'number', ''),
           )),
      ),
      'createWindow': (
          ('_ZN14QWebEnginePage12createWindowENS_13WebWindowTypeE',
           ('address', 'address', 'QtWebEngineCore:QWebEnginePage'),
           (
               ('int', 'enum',
                'QtWebEngineCore:QWebEnginePage.WebWindowType'),
           )),
      ),
      'chooseFiles': (
          ('_ZN14QWebEnginePage11chooseFilesENS_17FileSelectionModeERK5QLis'
           'tI7QStringES5_',
           ('address', 'list', 'QList|text'),
           (
               ('int', 'enum',
                'QtWebEngineCore:QWebEnginePage.FileSelectionMode'),
               ('address', 'list', 'QList|text'),
               ('address', 'list', 'QList|text'),
           )),
      ),
      'javaScriptAlert': (
          ('_ZN14QWebEnginePage15javaScriptAlertERK4QUrlRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'text', ''),
           )),
      ),
      'javaScriptConfirm': (
          ('_ZN14QWebEnginePage17javaScriptConfirmERK4QUrlRK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'text', ''),
           )),
      ),
      'javaScriptPrompt': (
          ('_ZN14QWebEnginePage16javaScriptPromptERK4QUrlRK7QStringS5_PS3_',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'javaScriptConsoleMessage': (
          ('_ZN14QWebEnginePage24javaScriptConsoleMessageENS_29JavaScriptCo'
           'nsoleMessageLevelERK7QStringiS3_',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtWebEngineCore:QWebEnginePage.JavaScriptConsoleMessageLevel'),
               ('address', 'text', ''),
               ('int', 'number', ''),
               ('address', 'text', ''),
           )),
      ),
      'acceptNavigationRequest': (
          ('_ZN14QWebEnginePage23acceptNavigationRequestERK4QUrlNS_14Naviga'
           'tionTypeEb',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('int', 'enum',
                'QtWebEngineCore:QWebEnginePage.NavigationType'),
               ('bool', 'number', ''),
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
    Calls Qt's 'const QMetaObject *QWebEnginePage::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEnginePage::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def history(self) -> Optional[QWebEngineHistory]:
    """
    Calls Qt's 'QWebEngineHistory *QWebEnginePage::history() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#history

    Returns
    -------

    Optional[QWebEngineHistory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineHistory *QWebEnginePage::history() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage7historyEv')
    from . import QWebEngineHistory
    return QWebEngineHistory._cuteAt(address)

  def hasSelection(self) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::hasSelection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#hasSelection
    """
    #  bool QWebEnginePage::hasSelection() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage12hasSelectionEv')

  def selectedText(self) -> str:
    """
    Calls Qt's 'QString QWebEnginePage::selectedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#selectedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEnginePage::selectedText() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage12selectedTextEv')

  def profile(self) -> Optional[QWebEngineProfile]:
    """
    Calls Qt's 'QWebEngineProfile *QWebEnginePage::profile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#profile

    Returns
    -------

    Optional[QWebEngineProfile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineProfile *QWebEnginePage::profile() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage7profileEv')
    from . import QWebEngineProfile
    return QWebEngineProfile._cuteAt(address)

  @overload(WebAction)
  def action(self, action: WebAction) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QWebEnginePage::action(WebAction action) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#action

    Parameters
    ----------

    action : WebAction
      Passed on as its number.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    ValueError
      'WebActionCount', or a number with no name there: Qt ended the
      program.
    """
    QWebEnginePage._checkNamed(action, QWebEnginePage.WebActionCount)
    #  QAction *QWebEnginePage::action(WebAction action) const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage6actionENS_9WebActionE', action.value,
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def isLoading(self) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::isLoading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#isLoading
    """
    #  bool QWebEnginePage::isLoading() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage9isLoadingEv')

  def title(self) -> str:
    """
    Calls Qt's 'QString QWebEnginePage::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEnginePage::title() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage5titleEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEnginePage::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEnginePage::url() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def requestedUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEnginePage::requestedUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#requestedUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEnginePage::requestedUrl() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage12requestedUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def iconUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEnginePage::iconUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#iconUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEnginePage::iconUrl() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage7iconUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def icon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QWebEnginePage::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QWebEnginePage::icon() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage4iconEv')
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def zoomFactor(self) -> float:
    """
    Calls Qt's 'qreal QWebEnginePage::zoomFactor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#zoomFactor
    """
    #  qreal QWebEnginePage::zoomFactor() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage10zoomFactorEv')

  def scrollPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QWebEnginePage::scrollPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#scrollPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QWebEnginePage::scrollPosition() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage14scrollPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def contentsSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QWebEnginePage::contentsSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#contentsSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QWebEnginePage::contentsSize() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage12contentsSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def settings(self) -> Optional[QWebEngineSettings]:
    """
    Calls Qt's 'QWebEngineSettings *QWebEnginePage::settings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#settings

    Returns
    -------

    Optional[QWebEngineSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineSettings *QWebEnginePage::settings() const
    from . import QWebEngineSettings
    return self._cuteOfOwn(
        QWebEngineSettings, 'ritual_ZNK14QWebEnginePage8settingsEv')

  def webChannel(self) -> Optional[QWebChannel]:
    """
    Calls Qt's 'QWebChannel *QWebEnginePage::webChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#webChannel

    Returns
    -------

    Optional[QWebChannel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebChannel *QWebEnginePage::webChannel() const
    address = self.uglySide.call('ritual_ZNK14QWebEnginePage10webChannelEv')
    from ..QtWebChannel import QWebChannel
    return QWebChannel._cuteAt(address)

  def backgroundColor(self) -> QColor:
    """
    Calls Qt's 'QColor QWebEnginePage::backgroundColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#backgroundColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QWebEnginePage::backgroundColor() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage15backgroundColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def isAudioMuted(self) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::isAudioMuted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#isAudioMuted
    """
    #  bool QWebEnginePage::isAudioMuted() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage12isAudioMutedEv')

  def recentlyAudible(self) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::recentlyAudible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#recentlyAudible
    """
    #  bool QWebEnginePage::recentlyAudible() const
    return self.uglySide.call(
        'ritual_ZNK14QWebEnginePage15recentlyAudibleEv',
    )

  def renderProcessPid(self) -> int:
    """
    Calls Qt's 'qint64 QWebEnginePage::renderProcessPid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#renderProcessPid
    """
    #  qint64 QWebEnginePage::renderProcessPid() const
    return self.uglySide.call(
        'ritual_ZNK14QWebEnginePage16renderProcessPidEv',
    )

  def inspectedPage(self) -> Optional[QWebEnginePage]:
    """
    Calls Qt's 'QWebEnginePage *QWebEnginePage::inspectedPage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#inspectedPage

    Returns
    -------

    Optional[QWebEnginePage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEnginePage *QWebEnginePage::inspectedPage() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage13inspectedPageEv',
    )
    return QWebEnginePage._cuteAt(address)

  def devToolsPage(self) -> Optional[QWebEnginePage]:
    """
    Calls Qt's 'QWebEnginePage *QWebEnginePage::devToolsPage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#devToolsPage

    Returns
    -------

    Optional[QWebEnginePage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEnginePage *QWebEnginePage::devToolsPage() const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEnginePage12devToolsPageEv',
    )
    return QWebEnginePage._cuteAt(address)

  def devToolsId(self) -> str:
    """
    Calls Qt's 'QString QWebEnginePage::devToolsId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#devToolsId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEnginePage::devToolsId() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage10devToolsIdEv')

  def lifecycleState(self) -> LifecycleState:
    """
    Calls Qt's 'LifecycleState QWebEnginePage::lifecycleState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#lifecycleState

    Returns
    -------

    LifecycleState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'LifecycleState(number)'
      gives.
    """
    #  LifecycleState QWebEnginePage::lifecycleState() const
    return QWebEnginePage.LifecycleState(self.uglySide.call(
        'ritual_ZNK14QWebEnginePage14lifecycleStateEv',
    ))

  def recommendedState(self) -> LifecycleState:
    """
    Calls Qt's 'LifecycleState QWebEnginePage::recommendedState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#recommendedState

    Returns
    -------

    LifecycleState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'LifecycleState(number)'
      gives.
    """
    #  LifecycleState QWebEnginePage::recommendedState() const
    return QWebEnginePage.LifecycleState(self.uglySide.call(
        'ritual_ZNK14QWebEnginePage16recommendedStateEv',
    ))

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#isVisible
    """
    #  bool QWebEnginePage::isVisible() const
    return self.uglySide.call('ritual_ZNK14QWebEnginePage9isVisibleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl, Feature, PermissionPolicy)
  def setFeaturePermission(
      self,
      securityOrigin: QUrl,
      feature: Feature,
      policy: PermissionPolicy,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setFeaturePermission(const QUrl
    &securityOrigin, Feature feature, PermissionPolicy policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setFeaturePermission

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    feature : Feature
      Passed on as its number.

    policy : PermissionPolicy
      Passed on as its number.
    """
    #  void QWebEnginePage::setFeaturePermission(const QUrl &securityOrigin,
    #      Feature feature, PermissionPolicy policy)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage20setFeaturePermissionERK4QUrlNS_7Feature'
        'ENS_16PermissionPolicyE',
        self._valueOf(securityOrigin), feature.value, policy.value,
    )

  @overload(str)
  @overload(str, QUrl)
  def setHtml(self, html: str, baseUrl: Optional[QUrl] = None) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setHtml(const QString &html, const QUrl
    &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setHtml

    Parameters
    ----------

    html : str
      Passed on as it is: a QString is made of it for the call.

    baseUrl : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  void QWebEnginePage::setHtml(const QString &html, const QUrl &baseUrl)
    if baseUrl is None:
      from ..QtCore import QUrl
      baseUrl = QUrl()
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage7setHtmlERK7QStringRK4QUrl',
        html, self._valueOf(baseUrl),
    )

  @overload(QByteArray)
  @overload(QByteArray, str)
  @overload(QByteArray, str, QUrl)
  def setContent(
      self,
      data: QByteArray,
      mimeType: Optional[str] = None,
      baseUrl: Optional[QUrl] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setContent(const QByteArray &data, const
    QString &mimeType, const QUrl &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setContent

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    mimeType : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    baseUrl : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  void QWebEnginePage::setContent(const QByteArray &data, const QString
    #      &mimeType, const QUrl &baseUrl)
    if baseUrl is None:
      from ..QtCore import QUrl
      baseUrl = QUrl()
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage10setContentERK10QByteArrayRK7QStringRK4Q'
        'Url',
        self._valueOf(data), mimeType, self._valueOf(baseUrl),
    )

  @overload(QUrl)
  def setUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEnginePage::setUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage6setUrlERK4QUrl', self._valueOf(url),
    )

  @overload(float)
  def setZoomFactor(self, factor: float) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setZoomFactor(qreal factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setZoomFactor

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QWebEnginePage::setZoomFactor(qreal factor)
    self.uglySide.call('ritual_ZN14QWebEnginePage13setZoomFactorEd', factor)

  @overload(QWebChannel)
  @overload(NoneType)
  @overload(QWebChannel, int)
  @overload(NoneType, int)
  def setWebChannel(
      self,
      channel: Optional[QWebChannel],
      worldId: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setWebChannel(QWebChannel *a0, quint32
    worldId)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setWebChannel

    Parameters
    ----------

    channel : Optional[QWebChannel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    worldId : int
      Passed on as it is, from 0 to 255. May be left out, as in Qt: it is
      then 0.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'.
    """
    #  void QWebEnginePage::setWebChannel(QWebChannel *a0, quint32 worldId)
    from . import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage13setWebChannelEP11QWebChannelj',
        self._addressOf(channel), worldId,
    )

  @overload(QColor)
  def setBackgroundColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setBackgroundColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setBackgroundColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QWebEnginePage::setBackgroundColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage18setBackgroundColorERK6QColor',
        self._valueOf(color),
    )

  @overload(bool)
  def setAudioMuted(self, muted: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setAudioMuted(bool muted)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setAudioMuted

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::setAudioMuted(bool muted)
    self.uglySide.call('ritual_ZN14QWebEnginePage13setAudioMutedEb', muted)

  @overload(THIS)
  @overload(NoneType)
  def setInspectedPage(self, page: Optional[QWebEnginePage]) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setInspectedPage(QWebEnginePage *page)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setInspectedPage

    Parameters
    ----------

    page : Optional[QWebEnginePage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEnginePage::setInspectedPage(QWebEnginePage *page)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage16setInspectedPageEPS_',
        self._addressOf(page),
    )

  @overload(THIS)
  @overload(NoneType)
  def setDevToolsPage(self, page: Optional[QWebEnginePage]) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setDevToolsPage(QWebEnginePage *page)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setDevToolsPage

    Parameters
    ----------

    page : Optional[QWebEnginePage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEnginePage::setDevToolsPage(QWebEnginePage *page)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage15setDevToolsPageEPS_',
        self._addressOf(page),
    )

  @overload(QWebEngineUrlRequestInterceptor)
  @overload(NoneType)
  def setUrlRequestInterceptor(
      self,
      interceptor: Optional[QWebEngineUrlRequestInterceptor],
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::setUrlRequestInterceptor(QWebEngineUrlRequestInterceptor
    *interceptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setUrlRequestInterceptor

    Parameters
    ----------

    interceptor : Optional[QWebEngineUrlRequestInterceptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEnginePage::setUrlRequestInterceptor(
    #      QWebEngineUrlRequestInterceptor *interceptor)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage24setUrlRequestInterceptorEP31QWebEngineU'
        'rlRequestInterceptor',
        self._addressOf(interceptor),
    )

  @overload(LifecycleState)
  def setLifecycleState(self, state: LifecycleState) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setLifecycleState(LifecycleState
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#setLifecycleState

    Parameters
    ----------

    state : LifecycleState
      Passed on as its number.

    Raises
    ------

    ValueError
      The number has no name there: Qt read past the end of its names.
    """
    QWebEnginePage._checkNamed(state)
    #  void QWebEnginePage::setLifecycleState(LifecycleState state)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage17setLifecycleStateENS_14LifecycleStateE',
        state.value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::setVisible(bool visible)
    self.uglySide.call('ritual_ZN14QWebEnginePage10setVisibleEb', visible)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWebEngineProfile)
  @overload(QWebEngineProfile, QObject)
  @overload(QWebEngineProfile, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      profile: Optional[QWebEngineProfile],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QWebEnginePage::QWebEnginePage(QWebEngineProfile *profile,
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#QWebEnginePage

    Parameters
    ----------

    profile : Optional[QWebEngineProfile]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEnginePage::QWebEnginePage(QWebEngineProfile *profile, QObject
    #      *parent)
    self._noteCreation(QWebEnginePage, lambda: Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN14QWebEnginePageC1EP17QWebEngineProfileP7QObject',
        self._addressOf(profile), self._addressOf(parent),
    ))

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QWebEnginePage::QWebEnginePage(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#QWebEnginePage

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEnginePage::QWebEnginePage(QObject *parent)
    self._noteCreation(QWebEnginePage, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN14QWebEnginePageC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refuseDiscarded(self, what: str = 'printed') -> None:
    """
    Refuses to do with a page that is discarded what ended the program.
    Written by hand on 2026-12-16, for 'printToPdf' here and in
    QWebEngineView, and for 'setPage' there.

    Parameters
    ----------

    what : str
      What cannot be done with it, for the message.

    Raises
    ------

    RuntimeError
      The 'lifecycleState()' of the page is 'Discarded'.
    """
    if QWebEnginePage.lifecycleState(self) is (
        QWebEnginePage.LifecycleState.Discarded):
      infoSpec = """The page is discarded, and cannot be %s until it is
      made active again by 'setLifecycleState', or loaded."""
      raise RuntimeError(' '.join((infoSpec % what).split()))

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

  @overload(WebAction)
  @overload(WebAction, bool)
  def triggerAction(self, action: WebAction, checked: bool = False) -> None:
    """
    Calls Qt's 'void QWebEnginePage::triggerAction(WebAction action, bool
    checked)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#triggerAction

    Parameters
    ----------

    action : WebAction
      Passed on as its number.

    checked : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QWebEnginePage::triggerAction(WebAction action, bool checked)
    ritual = 'ritual_ZN14QWebEnginePage13triggerActionENS_9WebActionEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEnginePage13triggerActionENS_9WebActionEb'
    self.uglySide.call(ritual, action.value, checked)

  @overload(str)
  def replaceMisspelledWord(self, replacement: str) -> None:
    """
    Calls Qt's 'void QWebEnginePage::replaceMisspelledWord(const QString
    &replacement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#replaceMisspelledWord

    Parameters
    ----------

    replacement : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::replaceMisspelledWord(const QString &replacement)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage21replaceMisspelledWordERK7QString',
        replacement,
    )

  @overload(QEvent)
  def event(self, e: QEvent) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#event

    Parameters
    ----------

    e : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QWebEnginePage::event(QEvent *a0)
    ritual = 'ritual_ZN14QWebEnginePage5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEnginePage5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QUrl)
  def load(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEnginePage::load(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#load

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEnginePage::load(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage4loadERK4QUrl', self._valueOf(url),
    )

  @overload(QWebEngineHttpRequest)
  def load(self, request: QWebEngineHttpRequest) -> None:
    """
    Calls Qt's 'void QWebEnginePage::load(const QWebEngineHttpRequest
    &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#load

    Parameters
    ----------

    request : QWebEngineHttpRequest
      Passed on as a value: Qt reads the C++ QWebEngineHttpRequest, which
      stays Python's own.
    """
    #  void QWebEnginePage::load(const QWebEngineHttpRequest &request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage4loadERK21QWebEngineHttpRequest',
        self._valueOf(request),
    )

  @overload(QUrl)
  @overload(QUrl, str)
  def download(self, url: QUrl, filename: Optional[str] = None) -> None:
    """
    Calls Qt's 'void QWebEnginePage::download(const QUrl &url, const QString
    &filename)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#download

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    filename : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  void QWebEnginePage::download(const QUrl &url, const QString
    #      &filename)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage8downloadERK4QUrlRK7QString',
        self._valueOf(url), filename,
    )

  @overload(str)
  @overload(str, int)
  def runJavaScript(self, scriptSource: str, worldId: int = 0) -> None:
    """
    Calls Qt's 'void QWebEnginePage::runJavaScript(const QString
    &scriptSource, quint32 worldId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#runJavaScript-1

    Parameters
    ----------

    scriptSource : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is, from 0 to 255. May be left out, as in Qt: it is
      then 0.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'.
    """
    #  void QWebEnginePage::runJavaScript(const QString &scriptSource,
    #      quint32 worldId)
    from . import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage13runJavaScriptERK7QStringj',
        scriptSource, worldId,
    )

  @overload(str, Callable)
  @overload(str, NoneType)
  def runJavaScript(
      self,
      scriptSource: str,
      resultCallback: Optional[Callable],
  ) -> None:
    """
    Runs a script in the page and hands its result to a function of Python,
    as Qt's template 'void QWebEnginePage::runJavaScript(const QString
    &script, Functor &&resultCallback)' does with a function of C++:
    'page.runJavaScript("document.title", lambda result:
    print(result.value()))'. The script runs in the world of the number 0,
    that of the page itself; see the form with 'worldId'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#runJavaScript

    Parameters
    ----------

    scriptSource : str
      Passed on as it is: a QString is made of it for the call.

    resultCallback : Optional[Callable]
      Called with the result, a QVariant; see the form with 'worldId'.
      None, as left out: the script runs, and nothing has its result.
    """
    QWebEnginePage.runJavaScript(self, scriptSource, 0, resultCallback)

  @overload(str, int, Callable)
  @overload(str, int, NoneType)
  def runJavaScript(
      self,
      scriptSource: str,
      worldId: int,
      resultCallback: Optional[Callable],
  ) -> None:
    """
    Runs a script in one world of the page and hands its result to a
    function of Python, as Qt's template 'void
    QWebEnginePage::runJavaScript(const QString &script, quint32 worldId,
    Functor &&resultCallback)' does with a function of C++. Written by hand
    on 2026-12-16, on the hand ritual 'ritual_cute_page_run_java_script'.

    Qt returns at once, and calls the function once the script has run,
    with Python's own copy of the result, a QVariant: 'result.value()' is
    the number, the text, the list or the dict the script ends with, and
    None for nothing, as where it raised. Python holds the function until Qt
    lets go of it, after that call. What it raises is kept by
    'Rituals.keepException' and raised where Python was. Where the page goes
    before the script has run, Qt calls the function all the same, as the
    page goes, with an invalid QVariant: 'result.isValid()' is False, and the
    page is not to be used in it.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#runJavaScript-2

    Parameters
    ----------

    scriptSource : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is: the world of scripts this one runs in, as a member
      of QWebEngineScript.ScriptWorldId.

    resultCallback : Optional[Callable]
      Called with a QVariant. None: the script runs, and nothing has its
      result.

    Raises
    ------

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.
    """
    from ..QtCore import QVariant
    from . import QWebEngineProfile
    if resultCallback is None:
      QWebEnginePage.runJavaScript(self, scriptSource, worldId)
      return
    QWebEngineProfile._checkWorld(worldId)
    address = self._valueOf(self)
    QWebEngineProfile._keepForResult(
        resultCallback, 'QWebEnginePage::runJavaScript', QVariant,
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_page_run_java_script', address,
            scriptSource, worldId, call, drop, key))

  def scripts(self) -> Optional[QWebEngineScriptCollection]:
    """
    Calls Qt's 'QWebEngineScriptCollection &QWebEnginePage::scripts()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#scripts

    Returns
    -------

    Optional[QWebEngineScriptCollection]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineScriptCollection &QWebEnginePage::scripts()
    from . import QWebEngineScriptCollection
    return self._cuteOfOwn(
        QWebEngineScriptCollection, 'ritual_ZN14QWebEnginePage7scriptsEv')

  @overload(str)
  @overload(str, QWebEngineDownloadRequest.SavePageFormat)
  def save(
      self,
      filePath: str,
      format: QWebEngineDownloadRequest.SavePageFormat = (
          QWebEngineDownloadRequest.SavePageFormat.MimeHtmlSaveFormat),
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::save(const QString &filePath,
    QWebEngineDownloadRequest::SavePageFormat format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#save

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    format : QWebEngineDownloadRequest.SavePageFormat
      Passed on as its number. May be left out, as in Qt: it is then
      QWebEngineDownloadRequest.SavePageFormat.MimeHtmlSaveFormat.

    Raises
    ------

    ValueError
      The number has no name there: Qt ended the program.
    """
    QWebEnginePage._checkNamed(format)
    #  void QWebEnginePage::save(const QString &filePath,
    #      QWebEngineDownloadRequest::SavePageFormat format) const
    self.uglySide.call(
        'ritual_ZNK14QWebEnginePage4saveERK7QStringN25QWebEngineDownloadReq'
        'uest14SavePageFormatE',
        filePath, format.value,
    )

  @overload(str)
  @overload(str, QPageLayout)
  @overload(str, QPageLayout, QPageRanges)
  def printToPdf(
      self,
      filePath: str,
      layout: Optional[QPageLayout] = None,
      ranges: Optional[QPageRanges] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::printToPdf(const QString &filePath,
    const QPageLayout &layout, const QPageRanges &ranges)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#printToPdf-1

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    layout : Optional[QPageLayout]
      Passed on as a value: Qt reads the C++ QPageLayout, which stays
      Python's own. May be left out, as in Qt: it is then A4, upright, with
      no margins.

    ranges : Optional[QPageRanges]
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own. May be left out, as in Qt: a new 'QPageRanges()' is then
      passed on.

    Raises
    ------

    RuntimeError
      The page is discarded; see 'setLifecycleState'. Qt ended the program.
    """
    self._refuseDiscarded()
    #  void QWebEnginePage::printToPdf(const QString &filePath, const
    #      QPageLayout &layout, const QPageRanges &ranges)
    if layout is None:
      layout = QWebEnginePage._paperOfQt()
    if ranges is None:
      from ..QtGui import QPageRanges
      ranges = QPageRanges()
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage10printToPdfERK7QStringRK11QPageLayoutRK1'
        '1QPageRanges',
        filePath, self._valueOf(layout), self._valueOf(ranges),
    )

  @overload(Callable)
  @overload(Callable, QPageLayout)
  @overload(Callable, QPageLayout, QPageRanges)
  def printToPdf(
      self,
      resultCallback: Callable,
      layout: Optional[QPageLayout] = None,
      ranges: Optional[QPageRanges] = None,
  ) -> None:
    """
    Prints the page as a PDF document and hands its bytes to a function of
    Python, as Qt's template 'void QWebEnginePage::printToPdf(Functor
    &&resultCallback, const QPageLayout &layout, const QPageRanges
    &ranges)' does with a function of C++: 'page.printToPdf(lambda pdf:
    print(pdf.size()))'. Written by hand on 2026-12-16, on the hand ritual
    'ritual_cute_page_print_to_pdf'.

    Qt returns at once, and calls the function when the document is made,
    with a QByteArray of Python's own: empty where the printing failed, as
    with a layout that is not valid, or while another printing of the page
    still runs. A page that goes before it is made calls no function.
    Python holds the function until Qt lets go of it, after that call. What
    it raises is kept by 'Rituals.keepException' and raised where Python
    was. None is refused: nothing would have the document.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#printToPdf

    Parameters
    ----------

    resultCallback : Callable
      Called with a QByteArray.

    layout : Optional[QPageLayout]
      Passed on as a value: Qt reads the C++ QPageLayout, which stays
      Python's own. May be left out, as in Qt: it is then A4, upright, with
      no margins.

    ranges : Optional[QPageRanges]
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own. May be left out, as in Qt: a new 'QPageRanges()' is then
      passed on, which is every page.

    Raises
    ------

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.

    RuntimeError
      The page is discarded; see 'setLifecycleState'. Qt ended the program.
    """
    from ..QtCore import QByteArray
    from ..QtGui import QPageRanges
    from . import QWebEngineProfile
    self._refuseDiscarded()
    if layout is None:
      layout = QWebEnginePage._paperOfQt()
    if ranges is None:
      ranges = QPageRanges()
    address = self._valueOf(self)
    paper, pages = self._valueOf(layout), self._valueOf(ranges)
    QWebEngineProfile._keepForResult(
        resultCallback, 'QWebEnginePage::printToPdf', QByteArray,
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_page_print_to_pdf',
            address, call, drop, key, paper, pages), self)

  @overload(QPageLayout)
  @overload(QPageLayout, QPageRanges)
  def printToPdf(
      self,
      layout: QPageLayout,
      ranges: Optional[QPageRanges] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::printToPdf(std::nullptr_t a0, const
    QPageLayout &layout, const QPageRanges &ranges)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#printToPdf

    Parameters
    ----------

    layout : QPageLayout
      Passed on as a value: Qt reads the C++ QPageLayout, which stays
      Python's own.

    ranges : Optional[QPageRanges]
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own. May be left out, as in Qt: a new 'QPageRanges()' is then
      passed on.

    Raises
    ------

    RuntimeError
      The page is discarded; see 'setLifecycleState'. Qt ended the program.
    """
    self._refuseDiscarded()
    #  void QWebEnginePage::printToPdf(std::nullptr_t a0, const QPageLayout
    #      &layout, const QPageRanges &ranges)
    if ranges is None:
      from ..QtGui import QPageRanges
      ranges = QPageRanges()
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage10printToPdfEDnRK11QPageLayoutRK11QPageRa'
        'nges',
        self._valueOf(layout), self._valueOf(ranges),
    )

  def mainFrame(self) -> QWebEngineFrame:
    """
    Calls Qt's 'QWebEngineFrame QWebEnginePage::mainFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#mainFrame

    Returns
    -------

    QWebEngineFrame
      A new cute QWebEngineFrame around the copy Qt gave back. Python owns
      it.
    """
    #  QWebEngineFrame QWebEnginePage::mainFrame()
    address = self.uglySide.call('ritual_ZN14QWebEnginePage9mainFrameEv')
    from . import QWebEngineFrame
    return QWebEngineFrame._cuteOwning(address)

  @overload(str)
  def findFrameByName(self, name: str) -> Optional[QWebEngineFrame]:
    """
    Calls Qt's 'std::optional<QWebEngineFrame>
    QWebEnginePage::findFrameByName(QAnyStringView name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#findFrameByName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWebEngineFrame]
      A new cute QWebEngineFrame around the copy Qt gave back. Python owns
      it. None where Qt gave back none.
    """
    #  std::optional<QWebEngineFrame>
    #      QWebEnginePage::findFrameByName(QAnyStringView name)
    address = self.uglySide.call(
        'ritual_ZN14QWebEnginePage15findFrameByNameE14QAnyStringView', name,
    )
    if address is None:
      return None
    from . import QWebEngineFrame
    return QWebEngineFrame._cuteOwning(address)

  @overload(QWebEngineNewWindowRequest)
  def acceptAsNewWindow(self, request: QWebEngineNewWindowRequest) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::acceptAsNewWindow(QWebEngineNewWindowRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#acceptAsNewWindow

    Parameters
    ----------

    request : QWebEngineNewWindowRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QWebEnginePage::acceptAsNewWindow(QWebEngineNewWindowRequest
    #      &request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage17acceptAsNewWindowER26QWebEngineNewWindo'
        'wRequest',
        self._addressOf(request),
    )

  def loadStarted(self) -> None:
    """
    Calls Qt's 'void QWebEnginePage::loadStarted()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#loadStarted
    """
    #  void QWebEnginePage::loadStarted()
    self.uglySide.call('ritual_ZN14QWebEnginePage11loadStartedEv')

  @overload(int)
  def loadProgress(self, progress: int) -> None:
    """
    Calls Qt's 'void QWebEnginePage::loadProgress(int progress)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#loadProgress

    Parameters
    ----------

    progress : int
      Passed on as it is.
    """
    #  void QWebEnginePage::loadProgress(int progress)
    self.uglySide.call('ritual_ZN14QWebEnginePage12loadProgressEi', progress)

  @overload(bool)
  def loadFinished(self, ok: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::loadFinished(bool ok)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#loadFinished

    Parameters
    ----------

    ok : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::loadFinished(bool ok)
    self.uglySide.call('ritual_ZN14QWebEnginePage12loadFinishedEb', ok)

  @overload(QWebEngineLoadingInfo)
  def loadingChanged(self, loadingInfo: QWebEngineLoadingInfo) -> None:
    """
    Calls Qt's 'void QWebEnginePage::loadingChanged(const
    QWebEngineLoadingInfo &loadingInfo)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#loadingChanged

    Parameters
    ----------

    loadingInfo : QWebEngineLoadingInfo
      Passed on as a value: Qt reads the C++ QWebEngineLoadingInfo, which
      stays Python's own.
    """
    #  void QWebEnginePage::loadingChanged(const QWebEngineLoadingInfo
    #      &loadingInfo)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage14loadingChangedERK21QWebEngineLoadingInf'
        'o',
        self._valueOf(loadingInfo),
    )

  @overload(str)
  def linkHovered(self, url: str) -> None:
    """
    Calls Qt's 'void QWebEnginePage::linkHovered(const QString &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#linkHovered

    Parameters
    ----------

    url : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::linkHovered(const QString &url)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage11linkHoveredERK7QString', url,
    )

  def selectionChanged(self) -> None:
    """
    Calls Qt's 'void QWebEnginePage::selectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#selectionChanged
    """
    #  void QWebEnginePage::selectionChanged()
    self.uglySide.call('ritual_ZN14QWebEnginePage16selectionChangedEv')

  @overload(QRect)
  def geometryChangeRequested(self, geom: QRect) -> None:
    """
    Calls Qt's 'void QWebEnginePage::geometryChangeRequested(const QRect
    &geom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#geometryChangeRequested

    Parameters
    ----------

    geom : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWebEnginePage::geometryChangeRequested(const QRect &geom)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage23geometryChangeRequestedERK5QRect',
        self._valueOf(geom),
    )

  def windowCloseRequested(self) -> None:
    """
    Calls Qt's 'void QWebEnginePage::windowCloseRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#windowCloseRequested
    """
    #  void QWebEnginePage::windowCloseRequested()
    self.uglySide.call('ritual_ZN14QWebEnginePage20windowCloseRequestedEv')

  @overload(QUrl, Feature)
  def featurePermissionRequested(
      self,
      securityOrigin: QUrl,
      feature: Feature,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::featurePermissionRequested(const QUrl
    &securityOrigin, QWebEnginePage::Feature feature)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#featurePermissionRequested

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    feature : Feature
      Passed on as its number.
    """
    #  void QWebEnginePage::featurePermissionRequested(const QUrl
    #      &securityOrigin, QWebEnginePage::Feature feature)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage26featurePermissionRequestedERK4QUrlNS_7F'
        'eatureE',
        self._valueOf(securityOrigin), feature.value,
    )

  @overload(QUrl, Feature)
  def featurePermissionRequestCanceled(
      self,
      securityOrigin: QUrl,
      feature: Feature,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::featurePermissionRequestCanceled(const
    QUrl &securityOrigin, QWebEnginePage::Feature feature)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    feature : Feature
      Passed on as its number.
    """
    #  void QWebEnginePage::featurePermissionRequestCanceled(const QUrl
    #      &securityOrigin, QWebEnginePage::Feature feature)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage32featurePermissionRequestCanceledERK4QUr'
        'lNS_7FeatureE',
        self._valueOf(securityOrigin), feature.value,
    )

  @overload(QWebEngineFullScreenRequest)
  def fullScreenRequested(
      self,
      fullScreenRequest: QWebEngineFullScreenRequest,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::fullScreenRequested(QWebEngineFullScreenRequest
    fullScreenRequest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#fullScreenRequested

    Parameters
    ----------

    fullScreenRequest : QWebEngineFullScreenRequest
      Passed on as a value: Qt reads the C++ QWebEngineFullScreenRequest,
      which stays Python's own.
    """
    #  void QWebEnginePage::fullScreenRequested(QWebEngineFullScreenRequest
    #      fullScreenRequest)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage19fullScreenRequestedE27QWebEngineFullScr'
        'eenRequest',
        self._valueOf(fullScreenRequest),
    )

  @overload(QWebEnginePermission)
  def permissionRequested(
      self,
      permissionRequest: QWebEnginePermission,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::permissionRequested(QWebEnginePermission
    permissionRequest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#permissionRequested

    Parameters
    ----------

    permissionRequest : QWebEnginePermission
      Passed on as a value: Qt reads the C++ QWebEnginePermission, which
      stays Python's own.
    """
    #  void QWebEnginePage::permissionRequested(QWebEnginePermission
    #      permissionRequest)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage19permissionRequestedE20QWebEnginePermiss'
        'ion',
        self._valueOf(permissionRequest),
    )

  @overload(QWebEngineQuotaRequest)
  def quotaRequested(self, quotaRequest: QWebEngineQuotaRequest) -> None:
    """
    Calls Qt's 'void QWebEnginePage::quotaRequested(QWebEngineQuotaRequest
    quotaRequest)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#quotaRequested

    Parameters
    ----------

    quotaRequest : QWebEngineQuotaRequest
      Passed on as a value: Qt reads the C++ QWebEngineQuotaRequest, which
      stays Python's own.
    """
    #  void QWebEnginePage::quotaRequested(QWebEngineQuotaRequest
    #      quotaRequest)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage14quotaRequestedE22QWebEngineQuotaRequest',
        self._valueOf(quotaRequest),
    )

  @overload(QWebEngineRegisterProtocolHandlerRequest)
  def registerProtocolHandlerRequested(
      self,
      request: QWebEngineRegisterProtocolHandlerRequest,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::registerProtocolHandlerRequested(
    QWebEngineRegisterProtocolHandlerRequest request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html

    Parameters
    ----------

    request : QWebEngineRegisterProtocolHandlerRequest
      Passed on as a value: Qt reads the C++
      QWebEngineRegisterProtocolHandlerRequest, which stays Python's own.
    """
    #  void QWebEnginePage::registerProtocolHandlerRequested(
    #      QWebEngineRegisterProtocolHandlerRequest request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage32registerProtocolHandlerRequestedE40QWeb'
        'EngineRegisterProtocolHandlerRequest',
        self._valueOf(request),
    )

  @overload(QWebEngineFileSystemAccessRequest)
  def fileSystemAccessRequested(
      self,
      request: QWebEngineFileSystemAccessRequest,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::fileSystemAccessRequested(
    QWebEngineFileSystemAccessRequest request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#fileSystemAccessRequested

    Parameters
    ----------

    request : QWebEngineFileSystemAccessRequest
      Passed on as a value: Qt reads the C++
      QWebEngineFileSystemAccessRequest, which stays Python's own.
    """
    #  void QWebEnginePage::fileSystemAccessRequested(
    #      QWebEngineFileSystemAccessRequest request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage25fileSystemAccessRequestedE33QWebEngineF'
        'ileSystemAccessRequest',
        self._valueOf(request),
    )

  @overload(QWebEngineClientCertificateSelection)
  def selectClientCertificate(
      self,
      clientCertSelection: QWebEngineClientCertificateSelection,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::selectClientCertificate(
    QWebEngineClientCertificateSelection clientCertSelection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#selectClientCertificate

    Parameters
    ----------

    clientCertSelection : QWebEngineClientCertificateSelection
      Passed on as a value: Qt reads the C++
      QWebEngineClientCertificateSelection, which stays Python's own.
    """
    #  void QWebEnginePage::selectClientCertificate(
    #      QWebEngineClientCertificateSelection clientCertSelection)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage23selectClientCertificateE36QWebEngineCli'
        'entCertificateSelection',
        self._valueOf(clientCertSelection),
    )

  @overload(QUrl, QAuthenticator)
  @overload(QUrl, NoneType)
  def authenticationRequired(
      self,
      requestUrl: QUrl,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::authenticationRequired(const QUrl
    &requestUrl, QAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#authenticationRequired

    Parameters
    ----------

    requestUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEnginePage::authenticationRequired(const QUrl &requestUrl,
    #      QAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage22authenticationRequiredERK4QUrlP14QAuthe'
        'nticator',
        self._valueOf(requestUrl), self._addressOf(authenticator),
    )

  @overload(QUrl, QAuthenticator, str)
  @overload(QUrl, NoneType, str)
  def proxyAuthenticationRequired(
      self,
      requestUrl: QUrl,
      authenticator: Optional[QAuthenticator],
      proxyHost: str,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::proxyAuthenticationRequired(const QUrl
    &requestUrl, QAuthenticator *authenticator, const QString &proxyHost)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#proxyAuthenticationRequired

    Parameters
    ----------

    requestUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    proxyHost : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::proxyAuthenticationRequired(const QUrl
    #      &requestUrl, QAuthenticator *authenticator, const QString
    #      &proxyHost)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage27proxyAuthenticationRequiredERK4QUrlP14Q'
        'AuthenticatorRK7QString',
        self._valueOf(requestUrl), self._addressOf(authenticator), proxyHost,
    )

  @overload(RenderProcessTerminationStatus, int)
  def renderProcessTerminated(
      self,
      terminationStatus: RenderProcessTerminationStatus,
      exitCode: int,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::renderProcessTerminated(RenderProcessTerminationStatus
    terminationStatus, int exitCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#renderProcessTerminated

    Parameters
    ----------

    terminationStatus : RenderProcessTerminationStatus
      Passed on as its number.

    exitCode : int
      Passed on as it is.
    """
    #  void QWebEnginePage::renderProcessTerminated(
    #      RenderProcessTerminationStatus terminationStatus, int exitCode)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage23renderProcessTerminatedENS_30RenderProc'
        'essTerminationStatusEi',
        terminationStatus.value, exitCode,
    )

  @overload(QWebEngineDesktopMediaRequest)
  def desktopMediaRequested(
      self,
      request: QWebEngineDesktopMediaRequest,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::desktopMediaRequested(const
    QWebEngineDesktopMediaRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#desktopMediaRequested

    Parameters
    ----------

    request : QWebEngineDesktopMediaRequest
      Passed on as a value: Qt reads the C++ QWebEngineDesktopMediaRequest,
      which stays Python's own.
    """
    #  void QWebEnginePage::desktopMediaRequested(const
    #      QWebEngineDesktopMediaRequest &request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage21desktopMediaRequestedERK29QWebEngineDes'
        'ktopMediaRequest',
        self._valueOf(request),
    )

  @overload(QWebEngineCertificateError)
  def certificateError(
      self,
      certificateError: QWebEngineCertificateError,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::certificateError(const
    QWebEngineCertificateError &certificateError)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#certificateError

    Parameters
    ----------

    certificateError : QWebEngineCertificateError
      Passed on as a value: Qt reads the C++ QWebEngineCertificateError,
      which stays Python's own.
    """
    #  void QWebEnginePage::certificateError(const QWebEngineCertificateError
    #      &certificateError)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage16certificateErrorERK26QWebEngineCertific'
        'ateError',
        self._valueOf(certificateError),
    )

  @overload(QWebEngineNavigationRequest)
  def navigationRequested(
      self,
      request: QWebEngineNavigationRequest,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::navigationRequested(QWebEngineNavigationRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#navigationRequested

    Parameters
    ----------

    request : QWebEngineNavigationRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QWebEnginePage::navigationRequested(QWebEngineNavigationRequest
    #      &request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage19navigationRequestedER27QWebEngineNaviga'
        'tionRequest',
        self._addressOf(request),
    )

  @overload(QWebEngineNewWindowRequest)
  def newWindowRequested(self, request: QWebEngineNewWindowRequest) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::newWindowRequested(QWebEngineNewWindowRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#newWindowRequested

    Parameters
    ----------

    request : QWebEngineNewWindowRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QWebEnginePage::newWindowRequested(QWebEngineNewWindowRequest
    #      &request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage18newWindowRequestedER26QWebEngineNewWind'
        'owRequest',
        self._addressOf(request),
    )

  @overload(str)
  def titleChanged(self, title: str) -> None:
    """
    Calls Qt's 'void QWebEnginePage::titleChanged(const QString &title)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#titleChanged

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::titleChanged(const QString &title)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage12titleChangedERK7QString', title,
    )

  @overload(QUrl)
  def urlChanged(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEnginePage::urlChanged(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#urlChanged

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEnginePage::urlChanged(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage10urlChangedERK4QUrl', self._valueOf(url),
    )

  @overload(QUrl)
  def iconUrlChanged(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEnginePage::iconUrlChanged(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#iconUrlChanged

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEnginePage::iconUrlChanged(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage14iconUrlChangedERK4QUrl',
        self._valueOf(url),
    )

  @overload(QIcon)
  def iconChanged(self, icon: QIcon) -> None:
    """
    Calls Qt's 'void QWebEnginePage::iconChanged(const QIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#iconChanged

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QWebEnginePage::iconChanged(const QIcon &icon)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage11iconChangedERK5QIcon',
        self._valueOf(icon),
    )

  @overload(float)
  def zoomFactorChanged(self, factor: float) -> None:
    """
    Calls Qt's 'void QWebEnginePage::zoomFactorChanged(qreal factor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#zoomFactorChanged

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QWebEnginePage::zoomFactorChanged(qreal factor)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage17zoomFactorChangedEd', factor,
    )

  @overload(QPointF)
  def scrollPositionChanged(self, position: QPointF) -> None:
    """
    Calls Qt's 'void QWebEnginePage::scrollPositionChanged(const QPointF
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#scrollPositionChanged

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWebEnginePage::scrollPositionChanged(const QPointF &position)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage21scrollPositionChangedERK7QPointF',
        self._valueOf(position),
    )

  @overload(QSizeF)
  def contentsSizeChanged(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QWebEnginePage::contentsSizeChanged(const QSizeF
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#contentsSizeChanged

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QWebEnginePage::contentsSizeChanged(const QSizeF &size)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage19contentsSizeChangedERK6QSizeF',
        self._valueOf(size),
    )

  @overload(bool)
  def audioMutedChanged(self, muted: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::audioMutedChanged(bool muted)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#audioMutedChanged

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::audioMutedChanged(bool muted)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage17audioMutedChangedEb', muted,
    )

  @overload(bool)
  def recentlyAudibleChanged(self, recentlyAudible: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::recentlyAudibleChanged(bool
    recentlyAudible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#recentlyAudibleChanged

    Parameters
    ----------

    recentlyAudible : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::recentlyAudibleChanged(bool recentlyAudible)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage22recentlyAudibleChangedEb',
        recentlyAudible,
    )

  @overload(int)
  def renderProcessPidChanged(self, pid: int) -> None:
    """
    Calls Qt's 'void QWebEnginePage::renderProcessPidChanged(qint64 pid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#renderProcessPidChanged

    Parameters
    ----------

    pid : int
      Passed on as it is.
    """
    #  void QWebEnginePage::renderProcessPidChanged(qint64 pid)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage23renderProcessPidChangedEx', pid,
    )

  @overload(str, bool)
  def pdfPrintingFinished(self, filePath: str, success: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::pdfPrintingFinished(const QString
    &filePath, bool success)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#pdfPrintingFinished

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    success : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::pdfPrintingFinished(const QString &filePath, bool
    #      success)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage19pdfPrintingFinishedERK7QStringb',
        filePath, success,
    )

  def printRequested(self) -> None:
    """
    Calls Qt's 'void QWebEnginePage::printRequested()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#printRequested
    """
    #  void QWebEnginePage::printRequested()
    self.uglySide.call('ritual_ZN14QWebEnginePage14printRequestedEv')

  @overload(QWebEngineFrame)
  def printRequestedByFrame(self, frame: QWebEngineFrame) -> None:
    """
    Calls Qt's 'void QWebEnginePage::printRequestedByFrame(QWebEngineFrame
    frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#printRequestedByFrame

    Parameters
    ----------

    frame : QWebEngineFrame
      Passed on as a value: Qt reads the C++ QWebEngineFrame, which stays
      Python's own.
    """
    #  void QWebEnginePage::printRequestedByFrame(QWebEngineFrame frame)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage21printRequestedByFrameE15QWebEngineFrame',
        self._valueOf(frame),
    )

  @overload(bool)
  def visibleChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QWebEnginePage::visibleChanged(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#visibleChanged

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QWebEnginePage::visibleChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage14visibleChangedEb', visible,
    )

  @overload(LifecycleState)
  def lifecycleStateChanged(self, state: LifecycleState) -> None:
    """
    Calls Qt's 'void QWebEnginePage::lifecycleStateChanged(LifecycleState
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#lifecycleStateChanged

    Parameters
    ----------

    state : LifecycleState
      Passed on as its number.
    """
    #  void QWebEnginePage::lifecycleStateChanged(LifecycleState state)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage21lifecycleStateChangedENS_14LifecycleSta'
        'teE',
        state.value,
    )

  @overload(LifecycleState)
  def recommendedStateChanged(self, state: LifecycleState) -> None:
    """
    Calls Qt's 'void QWebEnginePage::recommendedStateChanged(LifecycleState
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#recommendedStateChanged

    Parameters
    ----------

    state : LifecycleState
      Passed on as its number.
    """
    #  void QWebEnginePage::recommendedStateChanged(LifecycleState state)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage23recommendedStateChangedENS_14LifecycleS'
        'tateE',
        state.value,
    )

  @overload(QWebEngineFindTextResult)
  def findTextFinished(self, result: QWebEngineFindTextResult) -> None:
    """
    Calls Qt's 'void QWebEnginePage::findTextFinished(const
    QWebEngineFindTextResult &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#findTextFinished

    Parameters
    ----------

    result : QWebEngineFindTextResult
      Passed on as a value: Qt reads the C++ QWebEngineFindTextResult, which
      stays Python's own.
    """
    #  void QWebEnginePage::findTextFinished(const QWebEngineFindTextResult
    #      &result)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage16findTextFinishedERK24QWebEngineFindText'
        'Result',
        self._valueOf(result),
    )

  def _q_aboutToDelete(self) -> None:
    """
    Calls Qt's 'void QWebEnginePage::_q_aboutToDelete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#_q_aboutToDelete
    """
    #  void QWebEnginePage::_q_aboutToDelete()
    self.uglySide.call('ritual_ZN14QWebEnginePage16_q_aboutToDeleteEv')

  @overload(QWebEngineWebAuthUxRequest)
  @overload(NoneType)
  def webAuthUxRequested(
      self,
      request: Optional[QWebEngineWebAuthUxRequest],
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::webAuthUxRequested(QWebEngineWebAuthUxRequest *request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#webAuthUxRequested

    Parameters
    ----------

    request : Optional[QWebEngineWebAuthUxRequest]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEnginePage::webAuthUxRequested(QWebEngineWebAuthUxRequest
    #      *request)
    self.uglySide.call(
        'ritual_ZN14QWebEnginePage18webAuthUxRequestedEP26QWebEngineWebAuth'
        'UxRequest',
        self._addressOf(request),
    )

  @overload(WebWindowType)
  def createWindow(self, type: WebWindowType) -> Optional[QWebEnginePage]:
    """
    Calls Qt's 'QWebEnginePage *QWebEnginePage::createWindow(WebWindowType
    type)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#createWindow

    Parameters
    ----------

    type : WebWindowType
      Passed on as its number.

    Returns
    -------

    Optional[QWebEnginePage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEnginePage *QWebEnginePage::createWindow(WebWindowType type)
    ritual = 'ritual_ZN14QWebEnginePage12createWindowENS_13WebWindowTypeE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage12createWindowENS_13WebWindowTypeE')
    address = self.uglySide.call(ritual, type.value)
    return QWebEnginePage._cuteAt(address)

  @overload(FileSelectionMode, QStringList, QStringList)
  def chooseFiles(
      self,
      mode: FileSelectionMode,
      oldFiles: QStringList,
      acceptedMimeTypes: QStringList,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QWebEnginePage::chooseFiles(FileSelectionMode
    mode, const QStringList &oldFiles, const QStringList
    &acceptedMimeTypes)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#chooseFiles

    Parameters
    ----------

    mode : FileSelectionMode
      Passed on as its number.

    oldFiles : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
      For an empty one a list of one empty name is passed on, as Chromium
      does: Qt reads the first without a look, which ended the program.

    acceptedMimeTypes : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      One of the types is neither a suffix, as '.png', nor a type of file, as
      'image/png' or 'image/*': Qt ends the program for any other.
    """
    for kind in acceptedMimeTypes:
      if kind[:1] != '.' and not kind.endswith('/*') and (
          '/' not in kind or kind.endswith('*')):
        infoSpec = """'%s' is no type of file: it is a suffix, as '.png', or
        a type, as 'image/png' or 'image/*'."""
        raise ValueError(' '.join((infoSpec % kind).split()))
    if not len(oldFiles):
      oldFiles = QStringList([''])
    #  QStringList QWebEnginePage::chooseFiles(FileSelectionMode mode, const
    #      QStringList &oldFiles, const QStringList &acceptedMimeTypes)
    ritual = (
        'ritual_ZN14QWebEnginePage11chooseFilesENS_17FileSelectionModeERK5Q'
        'ListI7QStringES5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage11chooseFilesENS_17FileSelectionMod'
          'eERK5QListI7QStringES5_')
    address = self.uglySide.call(
        ritual,
        mode.value, self._valueOf(oldFiles),
        self._valueOf(acceptedMimeTypes),
    )
    return QStringList._cuteOwning(address)

  @overload(QUrl, str)
  def javaScriptAlert(self, securityOrigin: QUrl, msg: str) -> None:
    """
    Calls Qt's 'void QWebEnginePage::javaScriptAlert(const QUrl
    &securityOrigin, const QString &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#javaScriptAlert

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::javaScriptAlert(const QUrl &securityOrigin, const
    #      QString &msg)
    ritual = 'ritual_ZN14QWebEnginePage15javaScriptAlertERK4QUrlRK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage15javaScriptAlertERK4QUrlRK7QString')
    self.uglySide.call(ritual, self._valueOf(securityOrigin), msg)

  @overload(QUrl, str)
  def javaScriptConfirm(self, securityOrigin: QUrl, msg: str) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::javaScriptConfirm(const QUrl
    &securityOrigin, const QString &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#javaScriptConfirm

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QWebEnginePage::javaScriptConfirm(const QUrl &securityOrigin,
    #      const QString &msg)
    ritual = 'ritual_ZN14QWebEnginePage17javaScriptConfirmERK4QUrlRK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage17javaScriptConfirmERK4QUrlRK7QStri'
          'ng')
    return self.uglySide.call(ritual, self._valueOf(securityOrigin), msg)

  @overload(QUrl, str, str, QString)
  @overload(QUrl, str, str, NoneType)
  def javaScriptPrompt(
      self,
      securityOrigin: QUrl,
      msg: str,
      defaultValue: str,
      result: Optional[QString],
  ) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::javaScriptPrompt(const QUrl
    &securityOrigin, const QString &msg, const QString &defaultValue, QString
    *result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#javaScriptPrompt

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    msg : str
      Passed on as it is: a QString is made of it for the call.

    defaultValue : str
      Passed on as it is: a QString is made of it for the call.

    result : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWebEnginePage::javaScriptPrompt(const QUrl &securityOrigin,
    #      const QString &msg, const QString &defaultValue, QString *result)
    ritual = (
        'ritual_ZN14QWebEnginePage16javaScriptPromptERK4QUrlRK7QStringS5_PS'
        '3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage16javaScriptPromptERK4QUrlRK7QStrin'
          'gS5_PS3_')
    return self.uglySide.call(
        ritual,
        self._valueOf(securityOrigin), msg, defaultValue,
        self._addressOf(result),
    )

  @overload(JavaScriptConsoleMessageLevel, str, int, str)
  def javaScriptConsoleMessage(
      self,
      level: JavaScriptConsoleMessageLevel,
      message: str,
      lineNumber: int,
      sourceID: str,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEnginePage::javaScriptConsoleMessage(JavaScriptConsoleMessageLevel
    level, const QString &message, int lineNumber, const QString &sourceID)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#javaScriptConsoleMessage

    Parameters
    ----------

    level : JavaScriptConsoleMessageLevel
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.

    lineNumber : int
      Passed on as it is.

    sourceID : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEnginePage::javaScriptConsoleMessage(
    #      JavaScriptConsoleMessageLevel level, const QString &message, int
    #      lineNumber, const QString &sourceID)
    ritual = (
        'ritual_ZN14QWebEnginePage24javaScriptConsoleMessageENS_29JavaScrip'
        'tConsoleMessageLevelERK7QStringiS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage24javaScriptConsoleMessageENS_29Jav'
          'aScriptConsoleMessageLevelERK7QStringiS3_')
    self.uglySide.call(ritual, level.value, message, lineNumber, sourceID)

  @overload(QUrl, NavigationType, bool)
  def acceptNavigationRequest(
      self,
      url: QUrl,
      type: NavigationType,
      isMainFrame: bool,
  ) -> bool:
    """
    Calls Qt's 'bool QWebEnginePage::acceptNavigationRequest(const QUrl &url,
    NavigationType type, bool isMainFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#acceptNavigationRequest

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    type : NavigationType
      Passed on as its number.

    isMainFrame : bool
      Passed on as it is.
    """
    #  bool QWebEnginePage::acceptNavigationRequest(const QUrl &url,
    #      NavigationType type, bool isMainFrame)
    ritual = (
        'ritual_ZN14QWebEnginePage23acceptNavigationRequestERK4QUrlNS_14Nav'
        'igationTypeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEnginePage23acceptNavigationRequestERK4QUrlNS'
          '_14NavigationTypeEb')
    return self.uglySide.call(
        ritual, self._valueOf(url), type.value, isMainFrame,
    )

  @overload(str)
  @overload(str, FindFlags)
  @overload(str, FindFlags, NoneType)
  @overload(str, FindFlags, object)
  def findText(
      self,
      subString: str,
      options: Optional[FindFlags] = None,
      resultCallback: Optional[Callable] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEnginePage::findText(const QString &subString,
    FindFlags options, const std::function<void (const
    QWebEngineFindTextResult &)> &resultCallback)' with a function of
    Python for the callback: 'page.findText("word",
    QWebEnginePage.FindFlags(), lambda result: ...)'. Written by hand, on
    the hand ritual 'ritual_cute_page_find_text'.

    Qt calls the callback once the search is done, with a copy of the
    result, a QWebEngineFindTextResult that Python owns, as it sends
    'findTextFinished'. Python holds the callback until Qt lets go of it,
    after that call. What it raises is kept by 'Rituals.keepException'
    and raised where Python was.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#findText

    Parameters
    ----------

    subString : str
      Passed on as it is: a QString is made of it for the call. The empty
      text clears what was found, as in Qt.

    options : Optional[FindFlags]
      Passed on as its number. May be left out, as in Qt: it is then
      QWebEnginePage.FindFlags().

    resultCallback : Optional[Callable]
      Called with a QWebEngineFindTextResult. May be left out, as in Qt,
      or None: it is then the empty function, Qt's default, and nothing
      is called.

    Raises
    ------

    TypeException
      'resultCallback' cannot be called.

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QWebEngineFindTextResult, QWebEngineProfile
    if options is None:
      options = QWebEnginePage.FindFlags()
    ritual = 'ritual_cute_page_find_text'
    address = self._valueOf(self)
    if resultCallback is None:
      Rituals.callFrom(
          'QtWebEngineCore', ritual, address, subString, options.value,
          None, None, None)
      return
    QWebEngineProfile._checkCallback(
        resultCallback, 'resultCallback', 1, 'QWebEnginePage::findText')

    def handed(result: int) -> None:
      """Hands the callback a copy of the result Qt hands the functor."""
      from . import QWebEngineFindTextResult
      resultCallback(QWebEngineFindTextResult._cuteOwning(Rituals.callFrom(
          'QtWebEngineCore', 'ritual_ZN24QWebEngineFindTextResultC1ERKS_',
          result)))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', ritual, address, subString, options.value,
            call, drop, key))

  @overload(object)
  def toHtml(self, resultCallback: Callable) -> None:
    """
    Calls Qt's 'void QWebEnginePage::toHtml(const std::function<void (const
    QString &)> &resultCallback) const' with a function of Python for the
    callback: 'page.toHtml(lambda html: ...)'. Written by hand, on the
    hand ritual 'ritual_cute_page_to_html'.

    Qt calls the callback once, when the page has given its HTML, with
    the text, a str. Python holds the callback until Qt lets go of it,
    after that call. What it raises is kept by 'Rituals.keepException'
    and raised where Python was. Qt calls the function it is given, so
    None, the empty function, is refused.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginepage.html#toHtml

    Parameters
    ----------

    resultCallback : Callable
      Called with a str.

    Raises
    ------

    TypeException
      'resultCallback' cannot be called, None among such.

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QWebEngineProfile
    QWebEngineProfile._checkCallback(
        resultCallback, 'resultCallback', 1, 'QWebEnginePage::toHtml')
    address = self._valueOf(self)

    def handed(text: int) -> None:
      """Hands the callback the text Qt hands the functor, as a str."""
      resultCallback(Rituals.takeText(text))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_page_to_html', address, call,
            drop, key))

  @overload(object)
  def toPlainText(self, resultCallback: Callable) -> None:
    """
    Calls Qt's 'void QWebEnginePage::toPlainText(const std::function<void
    (const QString &)> &resultCallback) const' with a function of Python
    for the callback: 'page.toPlainText(lambda text: ...)'. Written by
    hand, on the hand ritual 'ritual_cute_page_to_plain_text'.

    Qt calls the callback once, when the page has given its text, with
    the text, a str. Python holds the callback until Qt lets go of it,
    after that call. What it raises is kept by 'Rituals.keepException'
    and raised where Python was. Qt calls the function it is given, so
    None, the empty function, is refused.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepage.html#toPlainText

    Parameters
    ----------

    resultCallback : Callable
      Called with a str.

    Raises
    ------

    TypeException
      'resultCallback' cannot be called, None among such.

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QWebEngineProfile
    QWebEngineProfile._checkCallback(
        resultCallback, 'resultCallback', 1, 'QWebEnginePage::toPlainText')
    address = self._valueOf(self)

    def handed(text: int) -> None:
      """Hands the callback the text Qt hands the functor, as a str."""
      resultCallback(Rituals.takeText(text))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', 'ritual_cute_page_to_plain_text', address,
            call, drop, key))
