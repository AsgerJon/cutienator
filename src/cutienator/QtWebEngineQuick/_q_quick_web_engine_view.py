"""
QQuickWebEngineView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineView in
#  'QtWebEngineQuick/private/qquickwebengineview_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum, Signal, WAIT
from ..QtCore import QObject
from ..QtQuick import QQuickItem
from ..QtWebEngineCore import QWebEngineDownloadRequest, QWebEnginePage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Union

  from ..QtCore import QPointF, QRect, QSizeF, QUrl
  from ..QtGui import QColor
  from ..QtQml import QJSValue, QQmlComponent
  from ..QtWebChannelQuick import QQmlWebChannel
  from ..QtWebEngineCore import QWebEngineCertificateError
  from ..QtWebEngineCore import QWebEngineContextMenuRequest
  from ..QtWebEngineCore import QWebEngineDesktopMediaRequest
  from ..QtWebEngineCore import QWebEngineFileSystemAccessRequest
  from ..QtWebEngineCore import QWebEngineFindTextResult
  from ..QtWebEngineCore import QWebEngineFullScreenRequest
  from ..QtWebEngineCore import QWebEngineLoadingInfo
  from ..QtWebEngineCore import QWebEngineNavigationRequest
  from ..QtWebEngineCore import QWebEngineNewWindowRequest
  from ..QtWebEngineCore import QWebEnginePermission, QWebEngineQuotaRequest
  from ..QtWebEngineCore import QWebEngineRegisterProtocolHandlerRequest
  from ..QtWebEngineCore import QWebEngineWebAuthUxRequest, QWebEngineHistory
  from . import QQuickWebEngineAction
  from . import QQuickWebEngineAuthenticationDialogRequest
  from . import QQuickWebEngineClientCertificateSelection
  from . import QQuickWebEngineColorDialogRequest
  from . import QQuickWebEngineFileDialogRequest
  from . import QQuickWebEngineFrame
  from . import QQuickWebEngineJavaScriptDialogRequest
  from . import QQuickWebEngineNewWindowRequest, QQuickWebEngineProfile
  from . import QQuickWebEngineScriptCollection, QQuickWebEngineSettings
  from . import QQuickWebEngineTooltipRequest
  from . import QQuickWebEngineTouchSelectionMenuRequest
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QColor = WAIT['QColor']
  QJSValue = WAIT['QJSValue']
  QPointF = WAIT['QPointF']
  QQmlComponent = WAIT['QQmlComponent']
  QQmlWebChannel = WAIT['QQmlWebChannel']
  QQuickWebEngineAuthenticationDialogRequest = WAIT[
      'QQuickWebEngineAuthenticationDialogRequest']
  QQuickWebEngineClientCertificateSelection = WAIT[
      'QQuickWebEngineClientCertificateSelection']
  QQuickWebEngineColorDialogRequest = WAIT[
      'QQuickWebEngineColorDialogRequest']
  QQuickWebEngineFileDialogRequest = WAIT['QQuickWebEngineFileDialogRequest']
  QQuickWebEngineFrame = WAIT['QQuickWebEngineFrame']
  QQuickWebEngineJavaScriptDialogRequest = WAIT[
      'QQuickWebEngineJavaScriptDialogRequest']
  QQuickWebEngineNewWindowRequest = WAIT['QQuickWebEngineNewWindowRequest']
  QQuickWebEngineProfile = WAIT['QQuickWebEngineProfile']
  QQuickWebEngineTooltipRequest = WAIT['QQuickWebEngineTooltipRequest']
  QQuickWebEngineTouchSelectionMenuRequest = WAIT[
      'QQuickWebEngineTouchSelectionMenuRequest']
  QRect = WAIT['QRect']
  QSizeF = WAIT['QSizeF']
  QUrl = WAIT['QUrl']
  QWebEngineCertificateError = WAIT['QWebEngineCertificateError']
  QWebEngineContextMenuRequest = WAIT['QWebEngineContextMenuRequest']
  QWebEngineDesktopMediaRequest = WAIT['QWebEngineDesktopMediaRequest']
  QWebEngineFileSystemAccessRequest = (
      WAIT['QWebEngineFileSystemAccessRequest'])
  QWebEngineFindTextResult = WAIT['QWebEngineFindTextResult']
  QWebEngineFullScreenRequest = WAIT['QWebEngineFullScreenRequest']
  QWebEngineLoadingInfo = WAIT['QWebEngineLoadingInfo']
  QWebEngineNavigationRequest = WAIT['QWebEngineNavigationRequest']
  QWebEngineNewWindowRequest = WAIT['QWebEngineNewWindowRequest']
  QWebEnginePermission = WAIT['QWebEnginePermission']
  QWebEngineQuotaRequest = WAIT['QWebEngineQuotaRequest']
  QWebEngineRegisterProtocolHandlerRequest = (
      WAIT['QWebEngineRegisterProtocolHandlerRequest'])
  QWebEngineWebAuthUxRequest = WAIT['QWebEngineWebAuthUxRequest']

#  The class of None, for a signature that takes None in the place of an
#  object or a function.
NoneType = type(None)


class QQuickWebEngineView(QQuickItem):
  """
  The cute side of Qt's QQuickWebEngineView: the web view of Qt Quick, what
  QML calls a 'WebEngineView'. It shows a page, runs scripts in it and tells
  what the page asks for:

    view = window.findChild(QObject, 'web')
    view.titleChanged.connect(lambda: print(view.title()))
    view.setUrl(QUrl('https://www.qt.io'))
    view.runJavaScript('1 + 1', lambda result: print(result.value()))

  It is built on the cute 'QQuickItem', as Qt's QQuickWebEngineView is built
  on Qt's QQuickItem, and has everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out, by its public
  'QQuickWebEngineDownloadRequest.view()':

    QtWebEngineQuick.initialize()
    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()
    engine.loadData(b'''
      import QtQuick
      import QtWebEngine
      Window {
        visible: true; width: 800; height: 600
        WebEngineView { objectName: 'web'; anchors.fill: parent }
      }
    ''')
    window = engine.rootObjects()[0]

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webengineview.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineView offers QML: the getter of each of
  its 29 properties and the setter of each of the 12 a program sets; its 28
  slots and 3 functions more, in each of their forms; its 52 signals; and its
  13 enumerating classes. A function of Python is taken wherever Qt takes one
  of JavaScript.

  What is left out, and why
  -------------------------

  - The two forms of 'runJavaScript' that take a function of C++, which Qt
    has for its own QWebView: the one with a function of Python does the
    same.
  - What Qt runs itself: 'componentComplete', 'geometryChange' and
    'itemChange' of this class, and its private slot 'lazyInitialize'.

  What to expect
  --------------

  - A view with no profile of its own has Qt's default one, which writes
    into the folders of the user. 'WebEngineProfile { offTheRecord: true }'
    writes nothing.
  - The profile has to stay as long as the view: Qt ended the program at the
    next use of a view whose profile was gone. One Python made stays while a
    view has it, and one that 'deleteLater' is called on goes once no view
    has it any more.
  - A page asks by a signal, as 'javaScriptDialogRequested', and a program
    answers by the request that comes with it: 'request.setAccepted(True)' in
    the function connected, and 'request.dialogAccept(...)' there or later.
    Where no function does so, Qt shows its own dialog. A request that is to
    be answered later is kept by the program until then.
  - What a signal hands over by its address is Qt's, and Qt removes it when
    it needs it no more, the request of 'newWindowRequested' as soon as the
    functions connected have run. The cute object raises 'RuntimeError' from
    then on.
  - Qt removes a view together with the item it is in. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating classes Qt writes inside QQuickWebEngineView.

  class NavigationRequestAction(CuteNum):
    """
    The enum 'QQuickWebEngineView::NavigationRequestAction' of Qt, with the 2
    names Qt gives in it. Qt deprecated it in 6.2.
    """

    AcceptRequest = Kee[int](0)
    IgnoreRequest = Kee[int](255)

  class NavigationType(CuteNum):
    """
    The enum 'QQuickWebEngineView::NavigationType' of Qt, with the 7 names Qt
    gives in it. Qt deprecated it in 6.2.
    """

    LinkClickedNavigation = Kee[int](0)
    TypedNavigation = Kee[int](1)
    FormSubmittedNavigation = Kee[int](2)
    BackForwardNavigation = Kee[int](3)
    ReloadNavigation = Kee[int](4)
    OtherNavigation = Kee[int](5)
    RedirectNavigation = Kee[int](6)

  class LoadStatus(CuteNum):
    """
    The enum 'QQuickWebEngineView::LoadStatus' of Qt, with the 4 names Qt
    gives in it. Qt deprecated it in 6.2.
    """

    LoadStartedStatus = Kee[int](0)
    LoadStoppedStatus = Kee[int](1)
    LoadSucceededStatus = Kee[int](2)
    LoadFailedStatus = Kee[int](3)

  class ErrorDomain(CuteNum):
    """
    The enum 'QQuickWebEngineView::ErrorDomain' of Qt, with the 7 names Qt
    gives in it. Qt deprecated it in 6.2.
    """

    NoErrorDomain = Kee[int](0)
    InternalErrorDomain = Kee[int](1)
    ConnectionErrorDomain = Kee[int](2)
    CertificateErrorDomain = Kee[int](3)
    HttpErrorDomain = Kee[int](4)
    FtpErrorDomain = Kee[int](5)
    DnsErrorDomain = Kee[int](6)

  class NewViewDestination(CuteNum):
    """
    The enum 'QQuickWebEngineView::NewViewDestination' of Qt, with the 4
    names Qt gives in it. Qt deprecated it in 6.2.
    """

    NewViewInWindow = Kee[int](0)
    NewViewInTab = Kee[int](1)
    NewViewInDialog = Kee[int](2)
    NewViewInBackgroundTab = Kee[int](3)

  class Feature(CuteNum):
    """
    The enum 'QQuickWebEngineView::Feature' of Qt, with the 9 names Qt gives
    in it. Qt deprecated it in 6.8.
    """

    MediaAudioCapture = Kee[int](0)
    MediaVideoCapture = Kee[int](1)
    MediaAudioVideoCapture = Kee[int](2)
    Geolocation = Kee[int](3)
    DesktopVideoCapture = Kee[int](4)
    DesktopAudioVideoCapture = Kee[int](5)
    Notifications = Kee[int](6)
    ClipboardReadWrite = Kee[int](7)
    LocalFontsAccess = Kee[int](8)

  class WebAction(CuteNum):
    """
    The enum 'QQuickWebEngineView::WebAction' of Qt, with the 49 names Qt
    gives in it. 'WebActionCount' is how many there are, and no action:
    'action' refuses it.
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

  class JavaScriptConsoleMessageLevel(CuteNum):
    """
    The enum 'QQuickWebEngineView::JavaScriptConsoleMessageLevel' of Qt, with
    the 3 names Qt gives in it.
    """

    InfoMessageLevel = Kee[int](0)
    WarningMessageLevel = Kee[int](1)
    ErrorMessageLevel = Kee[int](2)

  class RenderProcessTerminationStatus(CuteNum):
    """
    The enum 'QQuickWebEngineView::RenderProcessTerminationStatus' of Qt,
    with the 4 names Qt gives in it.
    """

    NormalTerminationStatus = Kee[int](0)
    AbnormalTerminationStatus = Kee[int](1)
    CrashedTerminationStatus = Kee[int](2)
    KilledTerminationStatus = Kee[int](3)

  class FindFlag(CuteFlags):
    """
    The flags enum 'QQuickWebEngineView::FindFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QQuickWebEngineView::FindFlags'.
    """

    FindBackward = 0x1
    FindCaseSensitively = 0x2

  FindFlags = FindFlag

  class PrintedPageSizeId(CuteNum):
    """
    The enum 'QQuickWebEngineView::PrintedPageSizeId' of Qt, with the 125
    names Qt gives in it.
    """

    Letter = Kee[int](0)
    Legal = Kee[int](1)
    Executive = Kee[int](2)
    A0 = Kee[int](3)
    A1 = Kee[int](4)
    A2 = Kee[int](5)
    A3 = Kee[int](6)
    A4 = Kee[int](7)
    A5 = Kee[int](8)
    A6 = Kee[int](9)
    A7 = Kee[int](10)
    A8 = Kee[int](11)
    A9 = Kee[int](12)
    A10 = Kee[int](13)
    B0 = Kee[int](14)
    B1 = Kee[int](15)
    B2 = Kee[int](16)
    B3 = Kee[int](17)
    B4 = Kee[int](18)
    B5 = Kee[int](19)
    B6 = Kee[int](20)
    B7 = Kee[int](21)
    B8 = Kee[int](22)
    B9 = Kee[int](23)
    B10 = Kee[int](24)
    C5E = Kee[int](25)
    Comm10E = Kee[int](26)
    DLE = Kee[int](27)
    Folio = Kee[int](28)
    Ledger = Kee[int](29)
    Tabloid = Kee[int](30)
    Custom = Kee[int](31)
    A3Extra = Kee[int](32)
    A4Extra = Kee[int](33)
    A4Plus = Kee[int](34)
    A4Small = Kee[int](35)
    A5Extra = Kee[int](36)
    B5Extra = Kee[int](37)
    JisB0 = Kee[int](38)
    JisB1 = Kee[int](39)
    JisB2 = Kee[int](40)
    JisB3 = Kee[int](41)
    JisB4 = Kee[int](42)
    JisB5 = Kee[int](43)
    JisB6 = Kee[int](44)
    JisB7 = Kee[int](45)
    JisB8 = Kee[int](46)
    JisB9 = Kee[int](47)
    JisB10 = Kee[int](48)
    AnsiC = Kee[int](49)
    AnsiD = Kee[int](50)
    AnsiE = Kee[int](51)
    LegalExtra = Kee[int](52)
    LetterExtra = Kee[int](53)
    LetterPlus = Kee[int](54)
    LetterSmall = Kee[int](55)
    TabloidExtra = Kee[int](56)
    ArchA = Kee[int](57)
    ArchB = Kee[int](58)
    ArchC = Kee[int](59)
    ArchD = Kee[int](60)
    ArchE = Kee[int](61)
    Imperial7x9 = Kee[int](62)
    Imperial8x10 = Kee[int](63)
    Imperial9x11 = Kee[int](64)
    Imperial9x12 = Kee[int](65)
    Imperial10x11 = Kee[int](66)
    Imperial10x13 = Kee[int](67)
    Imperial10x14 = Kee[int](68)
    Imperial12x11 = Kee[int](69)
    Imperial15x11 = Kee[int](70)
    ExecutiveStandard = Kee[int](71)
    Note = Kee[int](72)
    Quarto = Kee[int](73)
    Statement = Kee[int](74)
    SuperA = Kee[int](75)
    SuperB = Kee[int](76)
    Postcard = Kee[int](77)
    DoublePostcard = Kee[int](78)
    Prc16K = Kee[int](79)
    Prc32K = Kee[int](80)
    Prc32KBig = Kee[int](81)
    FanFoldUS = Kee[int](82)
    FanFoldGerman = Kee[int](83)
    FanFoldGermanLegal = Kee[int](84)
    EnvelopeB4 = Kee[int](85)
    EnvelopeB5 = Kee[int](86)
    EnvelopeB6 = Kee[int](87)
    EnvelopeC0 = Kee[int](88)
    EnvelopeC1 = Kee[int](89)
    EnvelopeC2 = Kee[int](90)
    EnvelopeC3 = Kee[int](91)
    EnvelopeC4 = Kee[int](92)
    EnvelopeC6 = Kee[int](93)
    EnvelopeC65 = Kee[int](94)
    EnvelopeC7 = Kee[int](95)
    Envelope9 = Kee[int](96)
    Envelope11 = Kee[int](97)
    Envelope12 = Kee[int](98)
    Envelope14 = Kee[int](99)
    EnvelopeMonarch = Kee[int](100)
    EnvelopePersonal = Kee[int](101)
    EnvelopeChou3 = Kee[int](102)
    EnvelopeChou4 = Kee[int](103)
    EnvelopeInvite = Kee[int](104)
    EnvelopeItalian = Kee[int](105)
    EnvelopeKaku2 = Kee[int](106)
    EnvelopeKaku3 = Kee[int](107)
    EnvelopePrc1 = Kee[int](108)
    EnvelopePrc2 = Kee[int](109)
    EnvelopePrc3 = Kee[int](110)
    EnvelopePrc4 = Kee[int](111)
    EnvelopePrc5 = Kee[int](112)
    EnvelopePrc6 = Kee[int](113)
    EnvelopePrc7 = Kee[int](114)
    EnvelopePrc8 = Kee[int](115)
    EnvelopePrc9 = Kee[int](116)
    EnvelopePrc10 = Kee[int](117)
    EnvelopeYou4 = Kee[int](118)
    LastPageSize = Kee[int](118)
    AnsiA = Kee[int](0)
    AnsiB = Kee[int](29)
    EnvelopeC5 = Kee[int](25)
    EnvelopeDL = Kee[int](27)
    Envelope10 = Kee[int](26)

  class PrintedPageOrientation(CuteNum):
    """
    The enum 'QQuickWebEngineView::PrintedPageOrientation' of Qt, with the 2
    names Qt gives in it.
    """

    Portrait = Kee[int](0)
    Landscape = Kee[int](1)

  class LifecycleState(CuteNum, scoped=True):
    """
    The enum 'QQuickWebEngineView::LifecycleState' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Active = Kee[int](0)
    Frozen = Kee[int](1)
    Discarded = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineView'
  #  The signals Qt declares in QQuickWebEngineView, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'titleChanged', 'urlChanged', 'iconChanged', 'loadingChanged',
      'loadProgressChanged', 'linkHovered', 'navigationRequested',
      'javaScriptConsoleMessage', 'certificateError', 'fullScreenRequested',
      'isFullScreenChanged', 'featurePermissionRequested',
      'zoomFactorChanged', 'profileChanged', 'webChannelChanged',
      'activeFocusOnPressChanged', 'backgroundColorChanged',
      'renderProcessTerminated', 'windowCloseRequested',
      'contentsSizeChanged', 'scrollPositionChanged', 'audioMutedChanged',
      'recentlyAudibleChanged', 'webChannelWorldChanged',
      'contextMenuRequested', 'authenticationDialogRequested',
      'javaScriptDialogRequested', 'colorDialogRequested',
      'fileDialogRequested', 'pdfPrintingFinished', 'quotaRequested',
      'geometryChangeRequested', 'inspectedViewChanged',
      'devToolsViewChanged', 'registerProtocolHandlerRequested',
      'printRequested', 'selectClientCertificate', 'tooltipRequested',
      'lifecycleStateChanged', 'recommendedStateChanged', 'findTextFinished',
      'renderProcessPidChanged', 'canGoBackChanged', 'canGoForwardChanged',
      'newWindowRequested', 'touchSelectionMenuRequested',
      'touchHandleDelegateChanged', 'fileSystemAccessRequested',
      'webAuthUxRequested', 'desktopMediaRequested', 'printRequestedByFrame',
      'permissionRequested',
  )

  #  A program may use a QQuickWebEngineView and may not make one by its
  #  name: QML makes them, and Qt reads what QML gives it without looking. So
  #  calling the class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWebEngineView::url() const': the address of the
    page.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWebEngineView::url() const
    from ..QtCore import QUrl
    address = self.uglySide.call('ritual_cute_quick_web_view_url')
    return QUrl._cuteOwning(address)

  def icon(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWebEngineView::icon() const': the address of the
    small picture of the page, which an 'Image' of QML shows; empty where it
    has none.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWebEngineView::icon() const
    from ..QtCore import QUrl
    address = self.uglySide.call('ritual_cute_quick_web_view_icon')
    return QUrl._cuteOwning(address)

  def isLoading(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::isLoading() const': whether the
    page is being loaded.
    """
    #  bool QQuickWebEngineView::isLoading() const
    return self.uglySide.call('ritual_cute_quick_web_view_is_loading')

  def loadProgress(self) -> int:
    """
    Calls Qt's 'int QQuickWebEngineView::loadProgress() const': how much of
    the page is loaded, from 0 to 100.
    """
    #  int QQuickWebEngineView::loadProgress() const
    return self.uglySide.call('ritual_cute_quick_web_view_load_progress')

  def title(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineView::title() const': the title of the
    page.
    """
    #  QString QQuickWebEngineView::title() const
    return self.uglySide.call('ritual_cute_quick_web_view_title')

  def canGoBack(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::canGoBack() const': whether there
    is an earlier page to go back to.
    """
    #  bool QQuickWebEngineView::canGoBack() const
    return self.uglySide.call('ritual_cute_quick_web_view_can_go_back')

  def canGoForward(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::canGoForward() const': whether
    there is a later page to go forward to.
    """
    #  bool QQuickWebEngineView::canGoForward() const
    return self.uglySide.call('ritual_cute_quick_web_view_can_go_forward')

  def isFullScreen(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::isFullScreen() const': whether the
    page fills the screen; see the signal 'fullScreenRequested'.
    """
    #  bool QQuickWebEngineView::isFullScreen() const
    return self.uglySide.call('ritual_cute_quick_web_view_is_full_screen')

  def zoomFactor(self) -> float:
    """
    Calls Qt's 'qreal QQuickWebEngineView::zoomFactor() const': how large the
    page is drawn, 1 at first.
    """
    #  qreal QQuickWebEngineView::zoomFactor() const
    return self.uglySide.call('ritual_cute_quick_web_view_zoom_factor')

  def profile(self) -> Optional[QQuickWebEngineProfile]:
    """
    Calls Qt's 'QQuickWebEngineProfile *QQuickWebEngineView::profile()': the
    profile of the view: its cookies, its cache, its settings. A view that
    was given none has Qt's default one, which writes into the folders of the
    user.

    Returns
    -------

    Optional[QQuickWebEngineProfile]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQuickWebEngineProfile *QQuickWebEngineView::profile()
    address = self.uglySide.call('ritual_cute_quick_web_view_profile')
    from . import QQuickWebEngineProfile
    return QQuickWebEngineProfile._cuteAt(address)

  def settings(self) -> Optional[QQuickWebEngineSettings]:
    """
    Calls Qt's 'QQuickWebEngineSettings *QQuickWebEngineView::settings()':
    the settings of this view alone.

    Returns
    -------

    Optional[QQuickWebEngineSettings]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQuickWebEngineSettings *QQuickWebEngineView::settings()
    from . import QQuickWebEngineSettings
    address = self.uglySide.call('ritual_cute_quick_web_view_settings')
    return QQuickWebEngineSettings._cuteAt(address)

  def history(self) -> Optional[QWebEngineHistory]:
    """
    Calls Qt's 'QWebEngineHistory *QQuickWebEngineView::history()': the pages
    shown before this one and after it.

    Returns
    -------

    Optional[QWebEngineHistory]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QWebEngineHistory *QQuickWebEngineView::history()
    address = self.uglySide.call('ritual_cute_quick_web_view_history')
    from ..QtWebEngineCore import QWebEngineHistory
    return QWebEngineHistory._cuteAt(address)

  def webChannel(self) -> Optional[QQmlWebChannel]:
    """
    Calls Qt's 'QQmlWebChannel *QQuickWebEngineView::webChannel()': the
    channel the scripts of the page reach objects of the program by. Qt makes
    one where the view has none.

    Returns
    -------

    Optional[QQmlWebChannel]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQmlWebChannel *QQuickWebEngineView::webChannel()
    address = self.uglySide.call('ritual_cute_quick_web_view_web_channel')
    from ..QtWebChannelQuick import QQmlWebChannel
    return QQmlWebChannel._cuteAt(address)

  def userScripts(self) -> Optional[QQuickWebEngineScriptCollection]:
    """
    Calls Qt's 'QQuickWebEngineScriptCollection
    *QQuickWebEngineView::userScripts()': the scripts that run in each page
    of this view.

    Returns
    -------

    Optional[QQuickWebEngineScriptCollection]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQuickWebEngineScriptCollection *QQuickWebEngineView::userScripts()
    address = self.uglySide.call('ritual_cute_quick_web_view_user_scripts')
    from . import QQuickWebEngineScriptCollection
    return QQuickWebEngineScriptCollection._cuteAt(address)

  def activeFocusOnPress(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::activeFocusOnPress() const':
    whether the view gets the keyboard as it is clicked, as it does at first.
    """
    #  bool QQuickWebEngineView::activeFocusOnPress() const
    return self.uglySide.call(
        'ritual_cute_quick_web_view_active_focus_on_press')

  def backgroundColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickWebEngineView::backgroundColor() const': the
    color behind the page, white at first.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickWebEngineView::backgroundColor() const
    from ..QtGui import QColor
    address = self.uglySide.call(
        'ritual_cute_quick_web_view_background_color')
    return QColor._cuteOwning(address)

  def contentsSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickWebEngineView::contentsSize() const': how large
    the whole page is, what is scrolled out of sight included.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickWebEngineView::contentsSize() const
    from ..QtCore import QSizeF
    address = self.uglySide.call('ritual_cute_quick_web_view_contents_size')
    return QSizeF._cuteOwning(address)

  def scrollPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickWebEngineView::scrollPosition() const': how far
    the page is scrolled.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickWebEngineView::scrollPosition() const
    from ..QtCore import QPointF
    address = self.uglySide.call(
        'ritual_cute_quick_web_view_scroll_position')
    return QPointF._cuteOwning(address)

  def isAudioMuted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::isAudioMuted() const': whether the
    page is kept silent.
    """
    #  bool QQuickWebEngineView::isAudioMuted() const
    return self.uglySide.call('ritual_cute_quick_web_view_is_audio_muted')

  def recentlyAudible(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineView::recentlyAudible() const': whether
    the page played a sound a moment ago.
    """
    #  bool QQuickWebEngineView::recentlyAudible() const
    return self.uglySide.call('ritual_cute_quick_web_view_recently_audible')

  def webChannelWorld(self) -> int:
    """
    Calls Qt's 'uint QQuickWebEngineView::webChannelWorld() const': the world
    of scripts the 'webChannel()' is in, 0 at first, that of the page itself.
    """
    #  uint QQuickWebEngineView::webChannelWorld() const
    return self.uglySide.call('ritual_cute_quick_web_view_web_channel_world')

  def inspectedView(self) -> Optional[QQuickWebEngineView]:
    """
    Calls Qt's 'QQuickWebEngineView *QQuickWebEngineView::inspectedView()':
    the view this one shows the developer tools of, where it shows any.

    Returns
    -------

    Optional[QQuickWebEngineView]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQuickWebEngineView *QQuickWebEngineView::inspectedView()
    address = self.uglySide.call('ritual_cute_quick_web_view_inspected_view')
    return QQuickWebEngineView._cuteAt(address)

  def devToolsView(self) -> Optional[QQuickWebEngineView]:
    """
    Calls Qt's 'QQuickWebEngineView *QQuickWebEngineView::devToolsView()':
    the view that shows the developer tools of this one, where there is one.

    Returns
    -------

    Optional[QQuickWebEngineView]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQuickWebEngineView *QQuickWebEngineView::devToolsView()
    address = self.uglySide.call('ritual_cute_quick_web_view_dev_tools_view')
    return QQuickWebEngineView._cuteAt(address)

  def devToolsId(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineView::devToolsId() const': the name of
    this page in Chrome's protocol for developer tools.
    """
    #  QString QQuickWebEngineView::devToolsId() const
    return self.uglySide.call('ritual_cute_quick_web_view_dev_tools_id')

  def lifecycleState(self) -> QQuickWebEngineView.LifecycleState:
    """
    Calls Qt's 'LifecycleState QQuickWebEngineView::lifecycleState() const':
    whether the page runs, is frozen, or is thrown away until it is shown
    again.

    Returns
    -------

    QQuickWebEngineView.LifecycleState
      The member standing for the number Qt gave back.
    """
    #  LifecycleState QQuickWebEngineView::lifecycleState() const
    number = self.uglySide.call('ritual_cute_quick_web_view_lifecycle_state')
    return QQuickWebEngineView.LifecycleState(number)

  def recommendedState(self) -> QQuickWebEngineView.LifecycleState:
    """
    Calls Qt's 'LifecycleState QQuickWebEngineView::recommendedState()
    const': the state that costs the least and loses nothing the user would
    miss.

    Returns
    -------

    QQuickWebEngineView.LifecycleState
      The member standing for the number Qt gave back.
    """
    #  LifecycleState QQuickWebEngineView::recommendedState() const
    number = self.uglySide.call(
        'ritual_cute_quick_web_view_recommended_state')
    return QQuickWebEngineView.LifecycleState(number)

  def renderProcessPid(self) -> int:
    """
    Calls Qt's 'qint64 QQuickWebEngineView::renderProcessPid() const': the
    number the system gives the process that draws the page; 0 where there is
    none yet.
    """
    #  qint64 QQuickWebEngineView::renderProcessPid() const
    return self.uglySide.call(
        'ritual_cute_quick_web_view_render_process_pid')

  def touchHandleDelegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQuickWebEngineView::touchHandleDelegate()':
    the component of QML the handles at a marked text are made of on a touch
    screen, where Qt's own are not taken.

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt
      gave back no object.
    """
    #  QQmlComponent *QQuickWebEngineView::touchHandleDelegate()
    address = self.uglySide.call(
        'ritual_cute_quick_web_view_touch_handle_delegate')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @overload(WebAction)
  def action(self, action: WebAction) -> Optional[QQuickWebEngineAction]:
    """
    Calls Qt's 'QQuickWebEngineAction *QQuickWebEngineView::action(WebAction
    action)': one action of the page, with its text, its picture and whether
    it can be done now.

    Parameters
    ----------

    action : WebAction
      Passed on as its number.

    Returns
    -------

    Optional[QQuickWebEngineAction]
      The cute object standing for the action, the same one each time. None
      for 'NoWebAction'.

    Raises
    ------

    ValueError
      'WebActionCount', or a number with no name there: Qt ended the
      program.
    """
    QWebEnginePage._checkNamed(action, QQuickWebEngineView.WebActionCount)
    #  QQuickWebEngineAction *QQuickWebEngineView::action(WebAction action)
    address = self.uglySide.call(
        'ritual_cute_quick_web_view_action', action.value)
    from . import QQuickWebEngineAction
    return QQuickWebEngineAction._cuteAt(address)

  def mainFrame(self) -> QQuickWebEngineFrame:
    """
    Calls Qt's 'QQuickWebEngineFrame QQuickWebEngineView::mainFrame()': the
    frame all others of the page are in. It is not valid where the view has
    no page yet, as right after QML made it.

    Returns
    -------

    QQuickWebEngineFrame
      A new cute QQuickWebEngineFrame around the copy Qt gave back. Python
      owns it.
    """
    from . import QQuickWebEngineFrame
    #  QQuickWebEngineFrame QQuickWebEngineView::mainFrame()
    address = self.uglySide.call('ritual_cute_quick_web_view_main_frame')
    return QQuickWebEngineFrame._cuteOwning(address)

  @overload(str)
  def findFrameByName(self, name: str) -> QQuickWebEngineFrame:
    """
    Calls Qt's 'QQuickWebEngineFrame
    QQuickWebEngineView::findFrameByName(const QString &name)': the frame of
    this name.

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQuickWebEngineFrame
      A new cute QQuickWebEngineFrame around the copy Qt gave back. Python
      owns it. 'isValid()' is False where no frame has the name.
    """
    from . import QQuickWebEngineFrame
    #  QQuickWebEngineFrame QQuickWebEngineView::findFrameByName(const
    #      QString &name)
    address = self.uglySide.call(
        'ritual_cute_quick_web_view_find_frame_by_name', name)
    return QQuickWebEngineFrame._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def setUrl(self, value: QUrl) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setUrl(const QUrl &value)': has the
    view load another page. The signal 'urlChanged' is sent where it is
    another one than before.

    Parameters
    ----------

    value : QUrl
      Passed on as a value: Qt takes a copy of the C++ QUrl, which stays
      Python's own.
    """
    #  void QQuickWebEngineView::setUrl(const QUrl &value)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_url', self._valueOf(value))

  @overload(float)
  def setZoomFactor(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setZoomFactor(qreal value)': draws
    the page larger or smaller. The signal 'zoomFactorChanged' is sent where
    it is another one than before.

    Parameters
    ----------

    value : float
      From 0.25 to 5; Qt leaves the size as it is below that and above.
    """
    #  void QQuickWebEngineView::setZoomFactor(qreal value)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_zoom_factor', value)

  @overload(QColor)
  def setBackgroundColor(self, value: QColor) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setBackgroundColor(const QColor
    &value)': sets the color behind the page. The signal
    'backgroundColorChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : QColor
      Passed on as a value: Qt takes a copy of the C++ QColor, which stays
      Python's own.
    """
    #  void QQuickWebEngineView::setBackgroundColor(const QColor &value)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_background_color',
        self._valueOf(value))

  @overload(bool)
  def setAudioMuted(self, value: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setAudioMuted(bool value)': keeps
    the page silent, or lets it be heard again. The signal
    'audioMutedChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : bool
      Whether it is kept silent.
    """
    #  void QQuickWebEngineView::setAudioMuted(bool value)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_audio_muted', value)

  @overload(int)
  def setWebChannelWorld(self, value: int) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setWebChannelWorld(uint value)':
    puts the 'webChannel()' into another world of scripts. The signal
    'webChannelWorldChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : int
      The number of the world, as of QWebEngineScript.ScriptWorldId, from
      0 to 255.

    Raises
    ------

    OverflowError
      'value' is below 0 or above 2 ** 32 - 1.

    ValueError
      'value' is above 255; see 'QWebEngineProfile._checkWorld'. Written
      by hand on 2026-12-20.
    """
    #  void QQuickWebEngineView::setWebChannelWorld(uint value)
    from ..QtWebEngineCore import QWebEngineProfile
    QWebEngineProfile._checkWorld(value)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_web_channel_world', value)

  @overload(QQuickWebEngineProfile)
  def setProfile(self, value: QQuickWebEngineProfile) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setProfile(QQuickWebEngineProfile
    *value)': gives the view another profile, and loads its page anew there.
    The signal 'profileChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : QQuickWebEngineProfile
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the view is gone.
      None is refused: no view is without a profile, and Qt ended the
      program.
    """
    #  void QQuickWebEngineView::setProfile(QQuickWebEngineProfile *value)
    self.uglySide.call(
        'ritual_ZN19QQuickWebEngineView10setProfileEP22QQuickWebEngineProfi'
        'le',
        self._addressOf(value),
    )

  @overload(QQmlWebChannel)
  @overload(NoneType)
  def setWebChannel(self, value: Optional[QQmlWebChannel]) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setWebChannel(QQmlWebChannel
    *value)': has the scripts of the page reach the objects of this channel.
    The signal 'webChannelChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : Optional[QQmlWebChannel]
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the view is gone.
      None takes the channel away, as its removal does.
    """
    #  void QQuickWebEngineView::setWebChannel(QQmlWebChannel *value)
    self.uglySide.call(
        'ritual_ZN19QQuickWebEngineView13setWebChannelEP14QQmlWebChannel',
        self._addressOf(value),
    )

  @overload(THIS)
  @overload(NoneType)
  def setInspectedView(self, value: Optional[QQuickWebEngineView]) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineView::setInspectedView(QQuickWebEngineView *value)': has
    this view show the developer tools of another one. The signal
    'inspectedViewChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : Optional[QQuickWebEngineView]
      Passed on as the address of its C++ object. None is passed on as no
      object: this view is an ordinary one again.
    """
    #  void QQuickWebEngineView::setInspectedView(QQuickWebEngineView *value)
    self.uglySide.call(
        'ritual_ZN19QQuickWebEngineView16setInspectedViewEPS_',
        self._addressOf(value),
    )

  @overload(THIS)
  @overload(NoneType)
  def setDevToolsView(self, value: Optional[QQuickWebEngineView]) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setDevToolsView(QQuickWebEngineView
    *value)': has another view show the developer tools of this one. The
    signal 'devToolsViewChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : Optional[QQuickWebEngineView]
      Passed on as the address of its C++ object. None is passed on as no
      object: no view shows them.
    """
    #  void QQuickWebEngineView::setDevToolsView(QQuickWebEngineView *value)
    self.uglySide.call(
        'ritual_ZN19QQuickWebEngineView15setDevToolsViewEPS_',
        self._addressOf(value),
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setTouchHandleDelegate(self, value: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineView::setTouchHandleDelegate(QQmlComponent *value)': has
    the handles at a marked text made of a component of QML. The signal
    'touchHandleDelegateChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : Optional[QQmlComponent]
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the view is gone.
      None has Qt draw its own, and so does a component that is removed while
      the view has it.
    """
    #  void QQuickWebEngineView::setTouchHandleDelegate(QQmlComponent *value)
    self.uglySide.call(
        'ritual_ZN19QQuickWebEngineView22setTouchHandleDelegateEP13QQmlComp'
        'onent',
        self._addressOf(value),
    )

  @overload(LifecycleState)
  def setLifecycleState(self, state: LifecycleState) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setLifecycleState(LifecycleState
    state)'. Qt leaves the page running where the view is shown, and warns.
    The signal 'lifecycleStateChanged' is sent where it is another one than
    before.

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
    #  void QQuickWebEngineView::setLifecycleState(LifecycleState state)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_lifecycle_state', state.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _answerBy(
      self,
      callback: Union[Callable, QJSValue, None],
      name: str,
      cls: type,
  ) -> QJSValue:
    """
    Gives the function of JavaScript Qt calls with an answer of the page:
    Qt's functions here take no other.

    Parameters
    ----------

    callback : Union[Callable, QJSValue, None]
      What the program gave. A function of Python is called by one of
      JavaScript, made in the engine of this view; see 'WebAnswer'. One of
      JavaScript is given back as it is. None is no function.

    name : str
      The function of the view, for the message, as 'findText'.

    cls : type
      What the function of Python is handed: QVariant, or the class of the
      value that is in it.

    Raises
    ------

    TypeError
      'callback' cannot be called with one argument.

    RuntimeError
      The view is in no engine of QML.
    """
    from ..QtQml import QJSValue, qmlEngine
    from ..QtWebEngineCore import QWebEngineProfile
    from ._web_answer import WebAnswer
    if callback is None:
      return QJSValue()
    if isinstance(callback, QJSValue):
      return callback
    QWebEngineProfile._checkCallback(
        callback, 'callback', 1, 'QQuickWebEngineView::%s' % name)
    engine = qmlEngine(self)
    if engine is None:
      infoSpec = """The answer of '%s' comes by the engine of QML the
      view is in, and this one is in none."""
      raise RuntimeError(' '.join((infoSpec % name).split()))
    return WebAnswer.askedBy(engine, callback, cls)

  def _refusePrinting(self) -> None:
    """
    Refuses to print a page that is discarded, which ended the program.

    Raises
    ------

    RuntimeError
      The 'lifecycleState()' is 'Discarded'.
    """
    states = QQuickWebEngineView.LifecycleState
    if QQuickWebEngineView.lifecycleState(self) is states.Discarded:
      info = """The page of this view is discarded, and cannot be printed
      until it is shown or loaded again."""
      raise RuntimeError(' '.join(info.split()))

  def _printByFile(
      self,
      callback: Union[Callable, QJSValue],
      pageSizeId: PrintedPageSizeId,
      orientation: PrintedPageOrientation,
  ) -> None:
    """
    Prints the page into a file of its own, and hands what is in it to a
    function; see 'printToPdf'.

    Parameters
    ----------

    callback : Union[Callable, QJSValue]
      Called with the document: empty where there is none.

    pageSizeId : PrintedPageSizeId
      The paper.

    orientation : PrintedPageOrientation
      How it lies.
    """
    import shutil
    import tempfile
    import weakref
    from pathlib import Path
    from uuid import uuid4
    from ..QtCore import QByteArray
    from ..QtQml import qmlEngine
    folder = tempfile.mkdtemp(prefix='cutienator_')
    path = Path(folder) / ('%s.pdf' % uuid4().hex)

    def finished(filePath: str, success: bool) -> None:
      """Hands over the document, where the file is the one asked for."""
      if not filePath.endswith(path.name):
        return
      self.pdfPrintingFinished.disconnect(finished)
      document = QByteArray()
      if success:
        document = QByteArray(path.read_bytes())
      remove()
      if isinstance(callback, QJSValue):
        callback.call([qmlEngine(self).toScriptValue(document)])
      else:
        callback(document)

    #  The folder goes as soon as the file is read; where no answer
    #  comes, as the view is gone, with the function that waits for it.
    remove = weakref.finalize(finished, shutil.rmtree, folder, True)
    self.pdfPrintingFinished.connect(finished)
    QQuickWebEngineView.printToPdf(self, str(path), pageSizeId, orientation)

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

  def goBack(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::goBack()': shows the page before
    this one, where there is one.
    """
    #  void QQuickWebEngineView::goBack()
    self.uglySide.call('ritual_cute_quick_web_view_go_back')

  def goForward(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::goForward()': shows the page after
    this one, where there is one.
    """
    #  void QQuickWebEngineView::goForward()
    self.uglySide.call('ritual_cute_quick_web_view_go_forward')

  def reload(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::reload()': loads the page again.
    """
    #  void QQuickWebEngineView::reload()
    self.uglySide.call('ritual_cute_quick_web_view_reload')

  def reloadAndBypassCache(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::reloadAndBypassCache()': loads the
    page again, and nothing of it from the cache.
    """
    #  void QQuickWebEngineView::reloadAndBypassCache()
    self.uglySide.call(
        'ritual_cute_quick_web_view_reload_and_bypass_cache')

  def stop(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::stop()': stops loading the page.
    """
    #  void QQuickWebEngineView::stop()
    self.uglySide.call('ritual_cute_quick_web_view_stop')

  def fullScreenCancelled(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::fullScreenCancelled()': tells the
    page that it no longer fills the screen, as the user left that by the
    window.
    """
    #  void QQuickWebEngineView::fullScreenCancelled()
    self.uglySide.call(
        'ritual_cute_quick_web_view_full_screen_cancelled')

  @overload(str)
  @overload(str, Callable)
  @overload(str, QJSValue)
  @overload(str, NoneType)
  def runJavaScript(
      self,
      script: str,
      callback: Union[Callable, QJSValue, None] = None,
  ) -> None:
    """
    Runs a script in the page and hands its result to a function, as Qt's
    'void QQuickWebEngineView::runJavaScript(const QString &script, const
    QJSValue &callback)' does: 'view.runJavaScript("document.title", lambda
    result: print(result.value()))'. The script runs in the world of the
    number 0, that of the page itself; see the form with 'worldId'.

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    callback : Union[Callable, QJSValue, None]
      Called with the result, a QVariant; see the form with 'worldId'.
      May be left out, as in Qt, or None: the script runs, and nothing
      has its result.
    """
    QQuickWebEngineView.runJavaScript(self, script, 0, callback)

  @overload(str, int)
  @overload(str, int, Callable)
  @overload(str, int, QJSValue)
  @overload(str, int, NoneType)
  def runJavaScript(
      self,
      script: str,
      worldId: int,
      callback: Union[Callable, QJSValue, None] = None,
  ) -> None:
    """
    Runs a script in one world of the page and hands its result to a
    function, as Qt's 'void QQuickWebEngineView::runJavaScript(const QString
    &script, quint32 worldId, const QJSValue &callback)' does.

    Qt returns at once, and calls the function once the script has run, with
    a QVariant: 'result.value()' is the number, the text, the list or the
    dict the script ends with, and None for nothing, as where it raised.
    Python holds the function until then. What it raises is kept by
    'Rituals.keepException' and raised where Python was. A view that goes
    first, or whose page is discarded or loses its process, may call no
    function.

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is: the world of scripts this one runs in, as a
      member of QWebEngineScript.ScriptWorldId.

    callback : Union[Callable, QJSValue, None]
      A function of Python, which is handed the result as a QVariant; or
      one of JavaScript, which is handed it as it is. May be left out, as
      in Qt, or None: the script runs, and nothing has its result.

    Raises
    ------

    TypeError
      'callback' cannot be called with one argument. Nothing reaches C++
      then.

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'. Written
      by hand on 2026-12-20.
    """
    from ..QtCore import QVariant
    from ..QtWebEngineCore import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    answer = self._answerBy(callback, 'runJavaScript', QVariant)
    #  void QQuickWebEngineView::runJavaScript(const QString &script, quint32
    #      worldId, const QJSValue &callback)
    self.uglySide.call(
        'ritual_cute_quick_web_view_run_java_script', script, worldId,
        self._valueOf(answer),
    )

  @overload(str)
  @overload(str, FindFlags)
  @overload(str, FindFlags, Callable)
  @overload(str, FindFlags, QJSValue)
  @overload(str, FindFlags, NoneType)
  def findText(
      self,
      subString: str,
      options: Optional[FindFlags] = None,
      callback: Union[Callable, QJSValue, None] = None,
  ) -> None:
    """
    Searches the page for a text and marks each place it is at, as Qt's 'void
    QQuickWebEngineView::findText(const QString &subString, FindFlags
    options, const QJSValue &callback)' does. The signal 'findTextFinished'
    tells what was found, with a function or without.

    Qt returns at once, and calls the function once the page is searched,
    with how many places there are, an int. Python holds the function until
    then. What it raises is kept by 'Rituals.keepException' and raised where
    Python was. A view that goes first, or whose page is discarded or loses
    its process, may call no function.

    Parameters
    ----------

    subString : str
      Passed on as it is: a QString is made of it for the call. The empty
      text clears what was found.

    options : Optional[FindFlags]
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWebEngineView.FindFlags().

    callback : Union[Callable, QJSValue, None]
      A function of Python, or one of JavaScript. May be left out, as in
      Qt, or None: no function is called.

    Raises
    ------

    TypeError
      'callback' cannot be called with one argument. Nothing reaches C++
      then.
    """
    if options is None:
      options = QQuickWebEngineView.FindFlags()
    answer = self._answerBy(callback, 'findText', int)
    #  void QQuickWebEngineView::findText(const QString &subString, FindFlags
    #      options, const QJSValue &callback)
    self.uglySide.call(
        'ritual_cute_quick_web_view_find_text', subString, options.value,
        self._valueOf(answer),
    )

  @overload(str)
  @overload(str, PrintedPageSizeId)
  @overload(str, PrintedPageSizeId, PrintedPageOrientation)
  def printToPdf(
      self,
      filePath: str,
      pageSizeId: PrintedPageSizeId = PrintedPageSizeId.A4,
      orientation: PrintedPageOrientation = (
          PrintedPageOrientation.Portrait),
  ) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::printToPdf(const QString &filePath,
    PrintedPageSizeId pageSizeId, PrintedPageOrientation orientation)':
    writes the page into a file as a PDF document. The signal
    'pdfPrintingFinished' tells when the file is there.

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    pageSizeId : PrintedPageSizeId
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWebEngineView.A4. 'Custom' has no size of its own.

    orientation : PrintedPageOrientation
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWebEngineView.Portrait.

    Raises
    ------

    RuntimeError
      The page is discarded; see 'setLifecycleState'. Qt ended the
      program.
    """
    self._refusePrinting()
    #  void QQuickWebEngineView::printToPdf(const QString &filePath,
    #      PrintedPageSizeId pageSizeId, PrintedPageOrientation orientation)
    self.uglySide.call(
        'ritual_cute_quick_web_view_print_to_pdf', filePath,
        pageSizeId.value, orientation.value,
    )

  @overload(Callable)
  @overload(Callable, PrintedPageSizeId)
  @overload(Callable, PrintedPageSizeId, PrintedPageOrientation)
  @overload(QJSValue)
  @overload(QJSValue, PrintedPageSizeId)
  @overload(QJSValue, PrintedPageSizeId, PrintedPageOrientation)
  def printToPdf(
      self,
      callback: Union[Callable, QJSValue],
      pageSizeId: PrintedPageSizeId = PrintedPageSizeId.A4,
      orientation: PrintedPageOrientation = (
          PrintedPageOrientation.Portrait),
  ) -> None:
    """
    Prints the page as a PDF document and hands its bytes to a function, as
    Qt's 'void QQuickWebEngineView::printToPdf(const QJSValue &callback,
    PrintedPageSizeId pageSizeId, PrintedPageOrientation orientation)' does:
    'view.printToPdf(lambda pdf: print(pdf.size()))'.

    Qt returns at once, and calls the function once the document is made,
    with a QByteArray of its own. Python holds the function until then. What
    it raises is kept by 'Rituals.keepException' and raised where Python was.
    A view that goes first, or whose page is discarded or loses its process,
    may call no function. The document is empty where the printing failed, as
    while another one of the view still runs, or on 'Custom' paper. None is
    refused: nothing would have the document.

    That function of Qt is not called: it ended the program where a printing
    failed, in QML alone too. A document on A4 paper is asked of the
    'mainFrame()', which fails well. Another one is written into a file of
    its own, read and removed: the signal 'pdfPrintingFinished' tells of that
    file as of any other.

    Parameters
    ----------

    callback : Union[Callable, QJSValue]
      A function of Python, or one of JavaScript, which is handed an
      ArrayBuffer.

    pageSizeId : PrintedPageSizeId
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWebEngineView.A4. 'Custom' has no size of its own.

    orientation : PrintedPageOrientation
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWebEngineView.Portrait.

    Raises
    ------

    TypeError
      'callback' cannot be called with one argument. Nothing reaches C++
      then.

    RuntimeError
      The page is discarded; see 'setLifecycleState'. Qt ended the
      program.
    """
    from ..QtWebEngineCore import QWebEngineProfile
    if not isinstance(callback, QJSValue):
      QWebEngineProfile._checkCallback(
          callback, 'callback', 1, 'QQuickWebEngineView::printToPdf')
    self._refusePrinting()
    paper = (QQuickWebEngineView.A4, QQuickWebEngineView.Portrait)
    frame = QQuickWebEngineView.mainFrame(self)
    if frame.isValid() and (pageSizeId, orientation) == paper:
      frame.printToPdf(callback)
    else:
      self._printByFile(callback, pageSizeId, orientation)

  @overload(str)
  @overload(str, QUrl)
  def loadHtml(self, html: str, baseUrl: Optional[QUrl] = None) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::loadHtml(const QString &html, const
    QUrl &baseUrl)': shows a page of this text.

    Parameters
    ----------

    html : str
      Passed on as it is: a QString is made of it for the call. Qt shows
      no page of more than 2 megabytes this way.

    baseUrl : Optional[QUrl]
      Where the page says it is from, for the addresses in it that are
      not whole. Passed on as a value: Qt reads the C++ QUrl, which stays
      Python's own. May be left out, as in Qt: a new 'QUrl()' is then
      passed on.
    """
    from ..QtCore import QUrl
    if baseUrl is None:
      baseUrl = QUrl()
    #  void QQuickWebEngineView::loadHtml(const QString &html, const QUrl
    #      &baseUrl)
    self.uglySide.call(
        'ritual_cute_quick_web_view_load_html', html, self._valueOf(baseUrl))

  @overload(int)
  def goBackOrForward(self, index: int) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::goBackOrForward(int index)': shows
    an earlier page or a later one.

    Parameters
    ----------

    index : int
      How many pages: below 0 back, above 0 forward. Qt does nothing
      where there are not so many.
    """
    #  void QQuickWebEngineView::goBackOrForward(int index)
    self.uglySide.call(
        'ritual_cute_quick_web_view_go_back_or_forward', index)

  @overload(bool)
  def setActiveFocusOnPress(self, value: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::setActiveFocusOnPress(bool arg)':
    has the view get the keyboard as it is clicked, or not. The signal
    'activeFocusOnPressChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : bool
      Whether it gets the keyboard.
    """
    #  void QQuickWebEngineView::setActiveFocusOnPress(bool arg)
    self.uglySide.call(
        'ritual_cute_quick_web_view_set_active_focus_on_press', value)

  @overload(QUrl, Feature, bool)
  def grantFeaturePermission(
      self,
      securityOrigin: QUrl,
      feature: Feature,
      granted: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::grantFeaturePermission(const QUrl
    &securityOrigin, Feature feature, bool granted)': answers the signal
    'featurePermissionRequested'. Qt deprecated both in 6.8:
    'permissionRequested' takes their place.

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's
      own.

    feature : Feature
      Passed on as its number.

    granted : bool
      Whether the page may.
    """
    #  void QQuickWebEngineView::grantFeaturePermission(const QUrl
    #      &securityOrigin, Feature feature, bool granted)
    self.uglySide.call(
        'ritual_cute_quick_web_view_grant_feature_permission',
        self._valueOf(securityOrigin), feature.value, granted,
    )

  @overload(WebAction)
  def triggerWebAction(self, action: WebAction) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::triggerWebAction(WebAction
    action)': does what the user does by a key or a menu, as
    'view.triggerWebAction(QQuickWebEngineView.SelectAll)'.

    Parameters
    ----------

    action : WebAction
      Passed on as its number.
    """
    #  void QQuickWebEngineView::triggerWebAction(WebAction action)
    self.uglySide.call(
        'ritual_cute_quick_web_view_trigger_web_action', action.value)

  @overload(str)
  def replaceMisspelledWord(self, replacement: str) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::replaceMisspelledWord(const QString
    &replacement)': puts a word in the place of the one that is marked as
    misspelled.

    Parameters
    ----------

    replacement : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickWebEngineView::replaceMisspelledWord(const QString
    #      &replacement)
    self.uglySide.call(
        'ritual_cute_quick_web_view_replace_misspelled_word', replacement)

  @overload(str)
  @overload(str, QWebEngineDownloadRequest.SavePageFormat)
  def save(
      self,
      filePath: str,
      format: QWebEngineDownloadRequest.SavePageFormat = (
          QWebEngineDownloadRequest.SavePageFormat.MimeHtmlSaveFormat),
  ) -> None:
    """
    Calls Qt's 'void QQuickWebEngineView::save(const QString &filePath,
    QWebEngineDownloadRequest::SavePageFormat format) const': saves the page.
    The profile sends 'downloadRequested' for it, with a request that is
    accepted already, and, where a function is connected to that,
    'downloadFinished' once the file is there. One at a time: of two asked
    for at once Qt writes none.

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call. Qt adds
      an ending to a name that has none, as '.html'.

    format : QWebEngineDownloadRequest.SavePageFormat
      Passed on as its number. May be left out, as in Qt: it is then
      QWebEngineDownloadRequest.SavePageFormat.MimeHtmlSaveFormat.

    Raises
    ------

    ValueError
      The number has no name there: Qt ended the program.
    """
    QWebEnginePage._checkNamed(format)
    #  void QQuickWebEngineView::save(const QString &filePath,
    #      QWebEngineDownloadRequest::SavePageFormat format) const
    self.uglySide.call(
        'ritual_cute_quick_web_view_save', filePath, format.value)

  @overload(QWebEngineNewWindowRequest)
  def acceptAsNewWindow(
      self,
      request: QWebEngineNewWindowRequest,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineView::acceptAsNewWindow(QWebEngineNewWindowRequest
    *request)': shows in this view what another view asks a new window for,
    in a function connected to its 'newWindowRequested'.

    Parameters
    ----------

    request : QWebEngineNewWindowRequest
      What the signal handed over, before that function returns: Qt takes
      it back then. Passed on as the address of its C++ object.
    """
    #  void QQuickWebEngineView::acceptAsNewWindow(QWebEngineNewWindowRequest
    #      *request)
    self.uglySide.call(
        'ritual_cute_quick_web_view_accept_as_new_window',
        self._lentAddressOf(request),
    )

  def titleChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::titleChanged()': the signal sent as the
    'title()' is another one.
    """
    Signal.emitThroughMeta(self, 'titleChanged')

  def urlChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::urlChanged()': the signal sent as the
    'url()' is another one.
    """
    Signal.emitThroughMeta(self, 'urlChanged')

  def iconChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::iconChanged()': the signal sent as the
    'icon()' is another one.
    """
    Signal.emitThroughMeta(self, 'iconChanged')

  @overload(QWebEngineLoadingInfo)
  def loadingChanged(self, loadingInfo: QWebEngineLoadingInfo) -> None:
    """
    Qt's 'void QQuickWebEngineView::loadingChanged(const
    QWebEngineLoadingInfo &loadingInfo)': the signal sent as a page begins to
    load, is loaded, is stopped or fails to load.

    Parameters
    ----------

    loadingInfo : QWebEngineLoadingInfo
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'loadingChanged', loadingInfo)

  def loadProgressChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::loadProgressChanged()': the signal sent
    as the 'loadProgress()' is another one.
    """
    Signal.emitThroughMeta(self, 'loadProgressChanged')

  @overload(QUrl)
  def linkHovered(self, hoveredUrl: QUrl) -> None:
    """
    Qt's 'void QQuickWebEngineView::linkHovered(const QUrl &hoveredUrl)': the
    signal sent as the pointer gets onto a link, or leaves one, with an empty
    address.

    Parameters
    ----------

    hoveredUrl : QUrl
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'linkHovered', hoveredUrl)

  @overload(QWebEngineNavigationRequest)
  def navigationRequested(
      self,
      request: QWebEngineNavigationRequest,
  ) -> None:
    """
    Qt's 'void
    QQuickWebEngineView::navigationRequested(QWebEngineNavigationRequest
    *request)': the signal sent as the page is about to go elsewhere, which
    'request.reject()' stops.

    Parameters
    ----------

    request : QWebEngineNavigationRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'navigationRequested', request)

  @overload(JavaScriptConsoleMessageLevel, str, int, str)
  def javaScriptConsoleMessage(
      self,
      level: QQuickWebEngineView.JavaScriptConsoleMessageLevel,
      message: str,
      lineNumber: int,
      sourceID: str,
  ) -> None:
    """
    Qt's 'void javaScriptConsoleMessage(JavaScriptConsoleMessageLevel level,
    const QString &message, int lineNumber, const QString &sourceID)': the
    signal sent as a script of the page writes to its console. Where no
    function is connected, Qt writes a warning or an error to its log.

    Parameters
    ----------

    level : QQuickWebEngineView.JavaScriptConsoleMessageLevel
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.

    lineNumber : int
      Passed on as it is.

    sourceID : str
      Passed on as it is: a QString is made of it for the call.
    """
    Signal.emitThroughMeta(
        self, 'javaScriptConsoleMessage', level, message, lineNumber,
        sourceID)

  @overload(QWebEngineCertificateError)
  def certificateError(self, error: QWebEngineCertificateError) -> None:
    """
    Qt's 'void QQuickWebEngineView::certificateError(const
    QWebEngineCertificateError &error)': the signal sent as the certificate
    of a page is not valid. The page is loaded only where
    'error.acceptCertificate()' is called.

    Parameters
    ----------

    error : QWebEngineCertificateError
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'certificateError', error)

  @overload(QWebEngineFullScreenRequest)
  def fullScreenRequested(
      self,
      request: QWebEngineFullScreenRequest,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::fullScreenRequested(const
    QWebEngineFullScreenRequest &request)': the signal sent as the page wants
    to fill the screen, or to leave that.

    Parameters
    ----------

    request : QWebEngineFullScreenRequest
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'fullScreenRequested', request)

  def isFullScreenChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::isFullScreenChanged()': the signal sent
    as 'isFullScreen()' is another one.
    """
    Signal.emitThroughMeta(self, 'isFullScreenChanged')

  @overload(QUrl, Feature)
  def featurePermissionRequested(
      self,
      securityOrigin: QUrl,
      feature: QQuickWebEngineView.Feature,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::featurePermissionRequested(const QUrl
    &securityOrigin, QQuickWebEngineView::Feature feature)': the signal sent
    as a page asks for something only a user may allow. Qt deprecated it in
    6.8: 'permissionRequested' takes its place.

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt hands a copy on.

    feature : QQuickWebEngineView.Feature
      Passed on as its number.
    """
    Signal.emitThroughMeta(
        self, 'featurePermissionRequested', securityOrigin, feature)

  @overload(float)
  def zoomFactorChanged(self, arg: float) -> None:
    """
    Qt's 'void QQuickWebEngineView::zoomFactorChanged(qreal arg)': the signal
    sent as the 'zoomFactor()' is another one.

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'zoomFactorChanged', arg)

  def profileChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::profileChanged()': the signal sent as
    another profile is set.
    """
    Signal.emitThroughMeta(self, 'profileChanged')

  def webChannelChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::webChannelChanged()': the signal sent as
    another channel is set.
    """
    Signal.emitThroughMeta(self, 'webChannelChanged')

  @overload(bool)
  def activeFocusOnPressChanged(self, arg: bool) -> None:
    """
    Qt's 'void QQuickWebEngineView::activeFocusOnPressChanged(bool arg)': the
    signal sent as 'activeFocusOnPress()' is another one.

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'activeFocusOnPressChanged', arg)

  def backgroundColorChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::backgroundColorChanged()': the signal
    sent as the 'backgroundColor()' is another one.
    """
    Signal.emitThroughMeta(self, 'backgroundColorChanged')

  @overload(RenderProcessTerminationStatus, int)
  def renderProcessTerminated(
      self,
      terminationStatus: QQuickWebEngineView.RenderProcessTerminationStatus,
      exitCode: int,
  ) -> None:
    """
    Qt's 'void renderProcessTerminated(RenderProcessTerminationStatus
    terminationStatus, int exitCode)': the signal sent as the process that
    draws the page is over.

    Parameters
    ----------

    terminationStatus : QQuickWebEngineView.RenderProcessTerminationStatus
      Passed on as its number.

    exitCode : int
      Passed on as it is.
    """
    Signal.emitThroughMeta(
        self, 'renderProcessTerminated', terminationStatus, exitCode)

  def windowCloseRequested(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::windowCloseRequested()': the signal sent
    as a script of the page calls 'window.close()', or the 'RequestClose' of
    'WebAction' is done and the page agrees.
    """
    Signal.emitThroughMeta(self, 'windowCloseRequested')

  @overload(QSizeF)
  def contentsSizeChanged(self, size: QSizeF) -> None:
    """
    Qt's 'void QQuickWebEngineView::contentsSizeChanged(const QSizeF &size)':
    the signal sent as the 'contentsSize()' is another one.

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'contentsSizeChanged', size)

  @overload(QPointF)
  def scrollPositionChanged(self, position: QPointF) -> None:
    """
    Qt's 'void QQuickWebEngineView::scrollPositionChanged(const QPointF
    &position)': the signal sent as the 'scrollPosition()' is another one.

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'scrollPositionChanged', position)

  @overload(bool)
  def audioMutedChanged(self, muted: bool) -> None:
    """
    Qt's 'void QQuickWebEngineView::audioMutedChanged(bool muted)': the
    signal sent as 'isAudioMuted()' is another one.

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'audioMutedChanged', muted)

  @overload(bool)
  def recentlyAudibleChanged(self, recentlyAudible: bool) -> None:
    """
    Qt's 'void QQuickWebEngineView::recentlyAudibleChanged(bool
    recentlyAudible)': the signal sent as 'recentlyAudible()' is another one.

    Parameters
    ----------

    recentlyAudible : bool
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'recentlyAudibleChanged', recentlyAudible)

  @overload(int)
  def webChannelWorldChanged(self, arg: int) -> None:
    """
    Qt's 'void QQuickWebEngineView::webChannelWorldChanged(uint arg)': the
    signal sent as the 'webChannelWorld()' is another one.

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'webChannelWorldChanged', arg)

  @overload(QWebEngineContextMenuRequest)
  def contextMenuRequested(
      self,
      request: QWebEngineContextMenuRequest,
  ) -> None:
    """
    Qt's 'void
    QQuickWebEngineView::contextMenuRequested(QWebEngineContextMenuRequest
    *request)': the signal sent as the user asks for a menu. Qt shows its
    own, where 'request.setAccepted(True)' does not stop it.

    Parameters
    ----------

    request : QWebEngineContextMenuRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'contextMenuRequested', request)

  @overload(QQuickWebEngineAuthenticationDialogRequest)
  def authenticationDialogRequested(
      self,
      request: QQuickWebEngineAuthenticationDialogRequest,
  ) -> None:
    """
    Qt's 'void
    authenticationDialogRequested(QQuickWebEngineAuthenticationDialogRequest
    *request)': the signal sent as a page asks for a name and a password.

    Parameters
    ----------

    request : QQuickWebEngineAuthenticationDialogRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'authenticationDialogRequested', request)

  @overload(QQuickWebEngineJavaScriptDialogRequest)
  def javaScriptDialogRequested(
      self,
      request: QQuickWebEngineJavaScriptDialogRequest,
  ) -> None:
    """
    Qt's 'void
    javaScriptDialogRequested(QQuickWebEngineJavaScriptDialogRequest
    *request)': the signal sent as a script of the page shows a message, or
    asks the user something.

    Parameters
    ----------

    request : QQuickWebEngineJavaScriptDialogRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'javaScriptDialogRequested', request)

  @overload(QQuickWebEngineColorDialogRequest)
  def colorDialogRequested(
      self,
      request: QQuickWebEngineColorDialogRequest,
  ) -> None:
    """
    Qt's 'void colorDialogRequested(QQuickWebEngineColorDialogRequest
    *request)': the signal sent as the page has the user choose a color.

    Parameters
    ----------

    request : QQuickWebEngineColorDialogRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'colorDialogRequested', request)

  @overload(QQuickWebEngineFileDialogRequest)
  def fileDialogRequested(
      self,
      request: QQuickWebEngineFileDialogRequest,
  ) -> None:
    """
    Qt's 'void fileDialogRequested(QQuickWebEngineFileDialogRequest
    *request)': the signal sent as the page has the user choose a file.

    Parameters
    ----------

    request : QQuickWebEngineFileDialogRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'fileDialogRequested', request)

  @overload(str, bool)
  def pdfPrintingFinished(self, filePath: str, success: bool) -> None:
    """
    Qt's 'void QQuickWebEngineView::pdfPrintingFinished(const QString
    &filePath, bool success)': the signal sent as the file of 'printToPdf' is
    written, or could not be.

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    success : bool
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'pdfPrintingFinished', filePath, success)

  @overload(QWebEngineQuotaRequest)
  def quotaRequested(self, request: QWebEngineQuotaRequest) -> None:
    """
    Qt's 'void QQuickWebEngineView::quotaRequested(const
    QWebEngineQuotaRequest &request)': the signal sent as a page asks for
    more room to store things. Qt deprecated it in 6.5 and sends it no more.

    Parameters
    ----------

    request : QWebEngineQuotaRequest
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'quotaRequested', request)

  @overload(QRect, QRect)
  def geometryChangeRequested(
      self,
      geometry: QRect,
      frameGeometry: QRect,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::geometryChangeRequested(const QRect
    &geometry, const QRect &frameGeometry)': the signal sent as a script of
    the page moves its window or makes it larger or smaller.

    Parameters
    ----------

    geometry : QRect
      Passed on as a value: Qt hands a copy on.

    frameGeometry : QRect
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(
        self, 'geometryChangeRequested', geometry, frameGeometry)

  def inspectedViewChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::inspectedViewChanged()': the signal sent
    as the 'inspectedView()' is another one.
    """
    Signal.emitThroughMeta(self, 'inspectedViewChanged')

  def devToolsViewChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::devToolsViewChanged()': the signal sent
    as the 'devToolsView()' is another one.
    """
    Signal.emitThroughMeta(self, 'devToolsViewChanged')

  @overload(QWebEngineRegisterProtocolHandlerRequest)
  def registerProtocolHandlerRequested(
      self,
      request: QWebEngineRegisterProtocolHandlerRequest,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::registerProtocolHandlerRequested(const
    QWebEngineRegisterProtocolHandlerRequest &request)': the signal sent as a
    page offers to open the links of a kind of its own.

    Parameters
    ----------

    request : QWebEngineRegisterProtocolHandlerRequest
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'registerProtocolHandlerRequested', request)

  def printRequested(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::printRequested()': the signal sent as a
    script of the page calls 'window.print()', or the user asks for it.
    """
    Signal.emitThroughMeta(self, 'printRequested')

  @overload(QQuickWebEngineClientCertificateSelection)
  def selectClientCertificate(
      self,
      clientCertSelection: QQuickWebEngineClientCertificateSelection,
  ) -> None:
    """
    Qt's 'void
    selectClientCertificate(QQuickWebEngineClientCertificateSelection
    *clientCertSelection)': the signal sent as a page asks for a certificate
    of the user.

    Parameters
    ----------

    clientCertSelection : QQuickWebEngineClientCertificateSelection
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(
        self, 'selectClientCertificate', clientCertSelection)

  @overload(QQuickWebEngineTooltipRequest)
  def tooltipRequested(self, request: QQuickWebEngineTooltipRequest) -> None:
    """
    Qt's 'void
    QQuickWebEngineView::tooltipRequested(QQuickWebEngineTooltipRequest
    *request)': the signal sent as a short text is to be shown at the
    pointer, or to be hidden.

    Parameters
    ----------

    request : QQuickWebEngineTooltipRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'tooltipRequested', request)

  @overload(LifecycleState)
  def lifecycleStateChanged(
      self,
      state: QQuickWebEngineView.LifecycleState,
  ) -> None:
    """
    Qt's 'void lifecycleStateChanged(LifecycleState state)': the signal sent
    as the 'lifecycleState()' is another one.

    Parameters
    ----------

    state : QQuickWebEngineView.LifecycleState
      Passed on as its number.
    """
    Signal.emitThroughMeta(self, 'lifecycleStateChanged', state)

  @overload(LifecycleState)
  def recommendedStateChanged(
      self,
      state: QQuickWebEngineView.LifecycleState,
  ) -> None:
    """
    Qt's 'void recommendedStateChanged(LifecycleState state)': the signal
    sent as the 'recommendedState()' is another one.

    Parameters
    ----------

    state : QQuickWebEngineView.LifecycleState
      Passed on as its number.
    """
    Signal.emitThroughMeta(self, 'recommendedStateChanged', state)

  @overload(QWebEngineFindTextResult)
  def findTextFinished(self, result: QWebEngineFindTextResult) -> None:
    """
    Qt's 'void QQuickWebEngineView::findTextFinished(const
    QWebEngineFindTextResult &result)': the signal sent as a search of
    'findText' is over.

    Parameters
    ----------

    result : QWebEngineFindTextResult
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'findTextFinished', result)

  @overload(int)
  def renderProcessPidChanged(self, pid: int) -> None:
    """
    Qt's 'void QQuickWebEngineView::renderProcessPidChanged(qint64 pid)': the
    signal sent as the 'renderProcessPid()' is another one.

    Parameters
    ----------

    pid : int
      Passed on as it is.
    """
    Signal.emitThroughMeta(self, 'renderProcessPidChanged', pid)

  def canGoBackChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::canGoBackChanged()': the signal sent as
    'canGoBack()' is another one.
    """
    Signal.emitThroughMeta(self, 'canGoBackChanged')

  def canGoForwardChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::canGoForwardChanged()': the signal sent
    as 'canGoForward()' is another one.
    """
    Signal.emitThroughMeta(self, 'canGoForwardChanged')

  @overload(QQuickWebEngineNewWindowRequest)
  def newWindowRequested(
      self,
      request: QQuickWebEngineNewWindowRequest,
  ) -> None:
    """
    Qt's 'void newWindowRequested(QQuickWebEngineNewWindowRequest *request)':
    the signal sent as the page opens a window or a tab. 'openIn' of the
    request, or 'acceptAsNewWindow' of another view, shows it there; nothing
    is opened where no function does that before it returns.

    Parameters
    ----------

    request : QQuickWebEngineNewWindowRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'newWindowRequested', request)

  @overload(QQuickWebEngineTouchSelectionMenuRequest)
  def touchSelectionMenuRequested(
      self,
      request: QQuickWebEngineTouchSelectionMenuRequest,
  ) -> None:
    """
    Qt's 'void
    touchSelectionMenuRequested(QQuickWebEngineTouchSelectionMenuRequest
    *request)': the signal sent as a text is marked on a touch screen, and
    its menu is to be shown.

    Parameters
    ----------

    request : QQuickWebEngineTouchSelectionMenuRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'touchSelectionMenuRequested', request)

  def touchHandleDelegateChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineView::touchHandleDelegateChanged()': the signal
    sent as the 'touchHandleDelegate()' is another one.
    """
    Signal.emitThroughMeta(self, 'touchHandleDelegateChanged')

  @overload(QWebEngineFileSystemAccessRequest)
  def fileSystemAccessRequested(
      self,
      request: QWebEngineFileSystemAccessRequest,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::fileSystemAccessRequested(const
    QWebEngineFileSystemAccessRequest &request)': the signal sent as a page
    asks to read or write a file or a folder of the user.

    Parameters
    ----------

    request : QWebEngineFileSystemAccessRequest
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'fileSystemAccessRequested', request)

  @overload(QWebEngineWebAuthUxRequest)
  def webAuthUxRequested(self, request: QWebEngineWebAuthUxRequest) -> None:
    """
    Qt's 'void
    QQuickWebEngineView::webAuthUxRequested(QWebEngineWebAuthUxRequest
    *request)': the signal sent as a page has the user sign in with a
    passkey.

    Parameters
    ----------

    request : QWebEngineWebAuthUxRequest
      Passed on as the address of its C++ object.
    """
    Signal.emitThroughMeta(self, 'webAuthUxRequested', request)

  @overload(QWebEngineDesktopMediaRequest)
  def desktopMediaRequested(
      self,
      request: QWebEngineDesktopMediaRequest,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::desktopMediaRequested(const
    QWebEngineDesktopMediaRequest &request)': the signal sent as a page asks
    to see a screen or a window of the user.

    Parameters
    ----------

    request : QWebEngineDesktopMediaRequest
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'desktopMediaRequested', request)

  @overload(QQuickWebEngineFrame)
  def printRequestedByFrame(self, frame: QQuickWebEngineFrame) -> None:
    """
    Qt's 'void
    QQuickWebEngineView::printRequestedByFrame(QQuickWebEngineFrame frame)':
    the signal sent as a script of a frame inside of the page calls
    'window.print()'.

    Parameters
    ----------

    frame : QQuickWebEngineFrame
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'printRequestedByFrame', frame)

  @overload(QWebEnginePermission)
  def permissionRequested(
      self,
      permissionRequest: QWebEnginePermission,
  ) -> None:
    """
    Qt's 'void QQuickWebEngineView::permissionRequested(QWebEnginePermission
    permissionRequest)': the signal sent as a page asks for something only a
    user may allow: 'permissionRequest.grant()' or 'deny()' answers.

    Parameters
    ----------

    permissionRequest : QWebEnginePermission
      Passed on as a value: Qt hands a copy on.
    """
    Signal.emitThroughMeta(self, 'permissionRequested', permissionRequest)
