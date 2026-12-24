"""
QWebEngineView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineWidgets/qwebengineview.h, Qt 6.12.0. Changes made here are
#  lost, save 'findText', written by hand on 2026-12-06, and 'forPage',
#  'printToPdf', 'pageAction', 'setPage' and 'print', written by hand on
#  2026-12-16, and 'createStandardContextMenu', written by hand on
#  2026-12-24, and 'settings', written by hand on 2026-12-24, and '__init__',
#  written by hand on 2026-12-24, and '__parts_are_its_own__', written by
#  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QWidget
from ..QtWebEngineCore import QWebEnginePage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QMetaObject, QSize, QUrl
  from ..QtGui import QAction, QCloseEvent, QContextMenuEvent
  from ..QtGui import QDragEnterEvent, QDragLeaveEvent, QDragMoveEvent
  from ..QtGui import QDropEvent, QHideEvent, QIcon, QPageLayout, QPageRanges
  from ..QtGui import QShowEvent
  from ..QtWidgets import QMenu
  from ..QtWebEngineCore import QWebEngineContextMenuRequest, QWebEngineFrame
  from ..QtWebEngineCore import QWebEngineHistory, QWebEngineHttpRequest
  from ..QtWebEngineCore import QWebEngineProfile, QWebEngineSettings
  from ..QtPrintSupport import QPrinter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCloseEvent = WAIT['QCloseEvent']
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QDragEnterEvent = WAIT['QDragEnterEvent']
  QDragLeaveEvent = WAIT['QDragLeaveEvent']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QDropEvent = WAIT['QDropEvent']
  QEvent = WAIT['QEvent']
  QHideEvent = WAIT['QHideEvent']
  QIcon = WAIT['QIcon']
  QPageLayout = WAIT['QPageLayout']
  QPageRanges = WAIT['QPageRanges']
  QPrinter = WAIT['QPrinter']
  QShowEvent = WAIT['QShowEvent']
  QUrl = WAIT['QUrl']
  QWebEngineFrame = WAIT['QWebEngineFrame']
  QWebEngineHttpRequest = WAIT['QWebEngineHttpRequest']
  QWebEngineProfile = WAIT['QWebEngineProfile']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineView(QWidget):
  """
  The cute side of Qt's QWebEngineView: a plain Python object standing in
  front of one C++ QWebEngineView.

  It is built on the cute 'QWidget', as Qt's QWebEngineView is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEngineView that has a ritual and that Python can
  call so far, 54 names in all: 'metaObject', 'tr', 'forPage', 'page',
  'setPage', 'load', 'setHtml', 'setContent', 'history', 'title', 'setUrl',
  'url', 'iconUrl', 'icon', 'hasSelection', 'selectedText', 'pageAction',
  'triggerPageAction', 'zoomFactor', 'setZoomFactor', 'sizeHint', 'settings',
  'createStandardContextMenu', 'lastContextMenuRequest', 'printToPdf',
  'print', 'stop', 'back', 'forward', 'reload', 'loadStarted',
  'loadProgress', 'loadFinished', 'titleChanged', 'selectionChanged',
  'urlChanged', 'iconUrlChanged', 'iconChanged', 'renderProcessTerminated',
  'pdfPrintingFinished', 'printRequested', 'printRequestedByFrame',
  'printFinished', 'createWindow', 'contextMenuEvent', 'event', 'showEvent',
  'hideEvent', 'closeEvent', 'dragEnterEvent', 'dragLeaveEvent',
  'dragMoveEvent', 'dropEvent', 'findText'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEngineView::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWebEngineView::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QWebEngineView::~QWebEngineView()': the destructor: Python never
    removes a C++ QWebEngineView.

  What has no ritual
  ------------------

  4 of the 68 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineView is created at the first use, not by
    'QWebEngineView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWebEngineView.
  - Qt tells when it has removed the C++ QWebEngineView. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's 'findText', taking a std::function, is written by hand: it takes
    any function of Python, called with the result, a
    QWebEngineFindTextResult, as 'view.findText("cute",
    QWebEnginePage.FindFlags(), lambda result: ...)', and Python holds it as
    long as Qt keeps it. So does 'printToPdf', which hands a QByteArray to
    it: 'view.printToPdf(lambda pdf: ...)'.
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
    Calls Qt's 'QString QWebEngineView::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#tr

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
    #  QString QWebEngineView::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebEngineWidgets', 'ritual_ZN14QWebEngineView2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QWebEnginePage)
  @overload(NoneType)
  def forPage(page: Optional[QWebEnginePage]) -> Optional[QWebEngineView]:
    """
    Calls Qt's 'QWebEngineView *QWebEngineView::forPage(const QWebEnginePage
    *page)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#forPage

    Parameters
    ----------

    page : Optional[QWebEnginePage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWebEngineView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineView *QWebEngineView::forPage(const QWebEnginePage *page)
    address = Rituals.callFrom(
        'QtWebEngineWidgets',
        'ritual_ZN14QWebEngineView7forPageEPK14QWebEnginePage',
        CuteMixin._lentAddressOf(page),
    )
    return QWebEngineView._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineView'
  #  Its layout, and the widget that shows the page, are its own; by hand on
  #  2026-12-24 (the ledger's P272), see 'QWidget._insideOf'.
  __parts_are_its_own__ = True
  #  The signals Qt declares in QWebEngineView, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'loadStarted', 'loadProgress', 'loadFinished', 'titleChanged',
      'selectionChanged', 'urlChanged', 'iconUrlChanged', 'iconChanged',
      'renderProcessTerminated', 'pdfPrintingFinished', 'printRequested',
      'printRequestedByFrame', 'printFinished',
  )

  #  A C++ QWebEngineView Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebEngineView'

  #  The functions Qt calls itself that QWebEngineView is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createWindow': (
          ('_ZN14QWebEngineView12createWindowEN14QWebEnginePage13WebWindowT'
           'ypeE',
           ('address', 'address', 'QtWebEngineWidgets:QWebEngineView'),
           (
               ('int', 'enum',
                'QtWebEngineCore:QWebEnginePage.WebWindowType'),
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
    Calls Qt's 'const QMetaObject *QWebEngineView::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEngineView::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def page(self) -> Optional[QWebEnginePage]:
    """
    Calls Qt's 'QWebEnginePage *QWebEngineView::page() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#page

    Returns
    -------

    Optional[QWebEnginePage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEnginePage *QWebEngineView::page() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView4pageEv')
    return QWebEnginePage._cuteAt(address)

  def history(self) -> Optional[QWebEngineHistory]:
    """
    Calls Qt's 'QWebEngineHistory *QWebEngineView::history() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#history

    Returns
    -------

    Optional[QWebEngineHistory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineHistory *QWebEngineView::history() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView7historyEv')
    from ..QtWebEngineCore import QWebEngineHistory
    return QWebEngineHistory._cuteAt(address)

  def title(self) -> str:
    """
    Calls Qt's 'QString QWebEngineView::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineView::title() const
    return self.uglySide.call('ritual_ZNK14QWebEngineView5titleEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineView::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineView::url() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def iconUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineView::iconUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#iconUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineView::iconUrl() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView7iconUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def icon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QWebEngineView::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QWebEngineView::icon() const
    address = self.uglySide.call('ritual_ZNK14QWebEngineView4iconEv')
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def hasSelection(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineView::hasSelection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#hasSelection
    """
    #  bool QWebEngineView::hasSelection() const
    return self.uglySide.call('ritual_ZNK14QWebEngineView12hasSelectionEv')

  def selectedText(self) -> str:
    """
    Calls Qt's 'QString QWebEngineView::selectedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#selectedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineView::selectedText() const
    return self.uglySide.call('ritual_ZNK14QWebEngineView12selectedTextEv')

  @overload(QWebEnginePage.WebAction)
  def pageAction(
      self,
      action: QWebEnginePage.WebAction,
  ) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QWebEngineView::pageAction(QWebEnginePage::WebAction
    action) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#pageAction

    Parameters
    ----------

    action : QWebEnginePage.WebAction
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
    if action is QWebEnginePage.NoWebAction:
      #  What 'QWebEnginePage.action' answers; Qt ended the program here.
      return None
    #  QAction *QWebEngineView::pageAction(QWebEnginePage::WebAction action)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEngineView10pageActionEN14QWebEnginePage9WebAction'
        'E',
        action.value,
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def zoomFactor(self) -> float:
    """
    Calls Qt's 'qreal QWebEngineView::zoomFactor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#zoomFactor
    """
    #  qreal QWebEngineView::zoomFactor() const
    return self.uglySide.call('ritual_ZNK14QWebEngineView10zoomFactorEv')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QWebEngineView::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWebEngineView::sizeHint() const
    ritual = 'ritual_ZNK14QWebEngineView8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QWebEngineView8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def settings(self) -> Optional[QWebEngineSettings]:
    """
    Calls Qt's 'QWebEngineSettings *QWebEngineView::settings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#settings

    Returns
    -------

    Optional[QWebEngineSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineSettings *QWebEngineView::settings() const
    #  As in Qt they are those of its page, and go with that.
    from ..QtWebEngineCore import QWebEnginePage
    return QWebEnginePage.settings(QWebEngineView.page(self))

  def lastContextMenuRequest(self) -> Optional[QWebEngineContextMenuRequest]:
    """
    Calls Qt's 'QWebEngineContextMenuRequest
    *QWebEngineView::lastContextMenuRequest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#lastContextMenuRequest

    Returns
    -------

    Optional[QWebEngineContextMenuRequest]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineContextMenuRequest *QWebEngineView::lastContextMenuRequest()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QWebEngineView22lastContextMenuRequestEv',
    )
    from ..QtWebEngineCore import QWebEngineContextMenuRequest
    return QWebEngineContextMenuRequest._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWebEnginePage)
  @overload(NoneType)
  def setPage(self, page: Optional[QWebEnginePage]) -> None:
    """
    Calls Qt's 'void QWebEngineView::setPage(QWebEnginePage *page)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#setPage

    Parameters
    ----------

    page : Optional[QWebEnginePage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      The page is discarded; see 'QWebEnginePage.setLifecycleState'. Qt
      ended the program.
    """
    if page is not None:
      page._refuseDiscarded('shown by another view')
    #  void QWebEngineView::setPage(QWebEnginePage *page)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView7setPageEP14QWebEnginePage',
        self._addressOf(page),
    )

  @overload(str)
  @overload(str, QUrl)
  def setHtml(self, html: str, baseUrl: Optional[QUrl] = None) -> None:
    """
    Calls Qt's 'void QWebEngineView::setHtml(const QString &html, const QUrl
    &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#setHtml

    Parameters
    ----------

    html : str
      Passed on as it is: a QString is made of it for the call.

    baseUrl : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  void QWebEngineView::setHtml(const QString &html, const QUrl &baseUrl)
    if baseUrl is None:
      from ..QtCore import QUrl
      baseUrl = QUrl()
    self.uglySide.call(
        'ritual_ZN14QWebEngineView7setHtmlERK7QStringRK4QUrl',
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
    Calls Qt's 'void QWebEngineView::setContent(const QByteArray &data, const
    QString &mimeType, const QUrl &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#setContent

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
    #  void QWebEngineView::setContent(const QByteArray &data, const QString
    #      &mimeType, const QUrl &baseUrl)
    if baseUrl is None:
      from ..QtCore import QUrl
      baseUrl = QUrl()
    self.uglySide.call(
        'ritual_ZN14QWebEngineView10setContentERK10QByteArrayRK7QStringRK4Q'
        'Url',
        self._valueOf(data), mimeType, self._valueOf(baseUrl),
    )

  @overload(QUrl)
  def setUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineView::setUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#setUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineView::setUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView6setUrlERK4QUrl', self._valueOf(url),
    )

  @overload(float)
  def setZoomFactor(self, factor: float) -> None:
    """
    Calls Qt's 'void QWebEngineView::setZoomFactor(qreal factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#setZoomFactor

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QWebEngineView::setZoomFactor(qreal factor)
    self.uglySide.call('ritual_ZN14QWebEngineView13setZoomFactorEd', factor)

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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Calls Qt's 'QWebEngineView::QWebEngineView(QWidget *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#QWebEngineView

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineView::QWebEngineView(QWidget *parent)
    self._noteCreation(QWebEngineView, lambda: Rituals.callFrom(
        'QtWebEngineWidgets', 'ritual_ZN14QWebEngineViewC1EP7QWidget',
        self._addressOf(parent),
    ))

  @overload(QWebEngineProfile)
  @overload(QWebEngineProfile, QWidget)
  @overload(QWebEngineProfile, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      profile: Optional[QWebEngineProfile],
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'QWebEngineView::QWebEngineView(QWebEngineProfile *profile,
    QWidget *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#QWebEngineView

    Parameters
    ----------

    profile : Optional[QWebEngineProfile]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineView::QWebEngineView(QWebEngineProfile *profile, QWidget
    #      *parent)
    self._noteCreation(QWebEngineView, lambda: Rituals.callFrom(
        'QtWebEngineWidgets',
        'ritual_ZN14QWebEngineViewC1EP17QWebEngineProfileP7QWidget',
        self._addressOf(profile), self._addressOf(parent),
    ))
    #  The profile stays while the page of the view has it; by hand on
    #  2026-12-24 (the ledger's P272).
    Rituals.callFrom(
        'QtWebEngineCore', 'ritual_cute_note_page_of_view',
        self.uglySide.call('ritual_ZNK14QWebEngineView4pageEv'),
        profile is None)

  @overload(QWebEnginePage)
  @overload(QWebEnginePage, QWidget)
  @overload(QWebEnginePage, NoneType)
  def __init__(
      self,
      page: Optional[QWebEnginePage],
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'QWebEngineView::QWebEngineView(QWebEnginePage *page, QWidget
    *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#QWebEngineView

    Parameters
    ----------

    page : Optional[QWebEnginePage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineView::QWebEngineView(QWebEnginePage *page, QWidget *parent)
    self._noteCreation(QWebEngineView, lambda: Rituals.callFrom(
        'QtWebEngineWidgets',
        'ritual_ZN14QWebEngineViewC1EP14QWebEnginePageP7QWidget',
        self._addressOf(page), self._addressOf(parent),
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
  def load(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineView::load(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#load

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineView::load(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView4loadERK4QUrl', self._valueOf(url),
    )

  @overload(QWebEngineHttpRequest)
  def load(self, request: QWebEngineHttpRequest) -> None:
    """
    Calls Qt's 'void QWebEngineView::load(const QWebEngineHttpRequest
    &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#load

    Parameters
    ----------

    request : QWebEngineHttpRequest
      Passed on as a value: Qt reads the C++ QWebEngineHttpRequest, which
      stays Python's own.
    """
    #  void QWebEngineView::load(const QWebEngineHttpRequest &request)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView4loadERK21QWebEngineHttpRequest',
        self._valueOf(request),
    )

  @overload(QWebEnginePage.WebAction)
  @overload(QWebEnginePage.WebAction, bool)
  def triggerPageAction(
      self,
      action: QWebEnginePage.WebAction,
      checked: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineView::triggerPageAction(QWebEnginePage::WebAction action, bool
    checked)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#triggerPageAction

    Parameters
    ----------

    action : QWebEnginePage.WebAction
      Passed on as its number.

    checked : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QWebEngineView::triggerPageAction(QWebEnginePage::WebAction
    #      action, bool checked)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView17triggerPageActionEN14QWebEnginePage9Web'
        'ActionEb',
        action.value, checked,
    )

  def createStandardContextMenu(self) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QWebEngineView::createStandardContextMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#createStandardContextMenu

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    RuntimeError
      Nobody has asked for a menu yet, as by a right click: Qt reads what was
      clicked on without a look, which ended the program.
    """
    if QWebEngineView.lastContextMenuRequest(self) is None:
      infoSpec = """The menu is made for what was clicked on, and nobody has
      asked for one yet: 'lastContextMenuRequest()' is None. Call it in
      'contextMenuEvent'."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  QMenu *QWebEngineView::createStandardContextMenu()
    address = self.uglySide.call(
        'ritual_ZN14QWebEngineView25createStandardContextMenuEv',
    )
    from ..QtWidgets import QMenu
    return QMenu._cuteAt(address)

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
    Calls Qt's 'void QWebEngineView::printToPdf(const QString &filePath,
    const QPageLayout &layout, const QPageRanges &ranges)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#printToPdf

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
      The page is discarded; see 'QWebEnginePage.setLifecycleState'. Qt
      ended the program.
    """
    QWebEngineView.page(self)._refuseDiscarded()
    #  void QWebEngineView::printToPdf(const QString &filePath, const
    #      QPageLayout &layout, const QPageRanges &ranges)
    if layout is None:
      layout = QWebEnginePage._paperOfQt()
    if ranges is None:
      from ..QtGui import QPageRanges
      ranges = QPageRanges()
    self.uglySide.call(
        'ritual_ZN14QWebEngineView10printToPdfERK7QStringRK11QPageLayoutRK1'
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
    Python, as Qt's 'void QWebEngineView::printToPdf(const
    std::function<void (const QByteArray &)> &resultCallback, const
    QPageLayout &layout, const QPageRanges &ranges)' does with a function of
    C++: 'view.printToPdf(lambda pdf: print(pdf.size()))'. Written by hand
    on 2026-12-16, on the hand ritual
    'ritual_cute_web_engine_view_print_to_pdf'.

    Qt returns at once, and calls the function when the document is made,
    with a QByteArray of Python's own: empty where the printing failed, as
    with a layout that is not valid, or while another printing of the page
    still runs. A view that goes before it is made calls no function.
    Python holds the function until Qt lets go of it, after that call. What
    it raises is kept by 'Rituals.keepException' and raised where Python
    was. None is refused: nothing would have the document.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#printToPdf-1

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
      The page is discarded; see 'QWebEnginePage.setLifecycleState'. Qt
      ended the program.
    """
    from ..QtCore import QByteArray
    from ..QtGui import QPageRanges
    from ..QtWebEngineCore import QWebEngineProfile
    QWebEngineView.page(self)._refuseDiscarded()
    if layout is None:
      layout = QWebEnginePage._paperOfQt()
    if ranges is None:
      ranges = QPageRanges()
    address = self._valueOf(self)
    paper, pages = self._valueOf(layout), self._valueOf(ranges)
    QWebEngineProfile._keepForResult(
        resultCallback, 'QWebEngineView::printToPdf', QByteArray,
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineWidgets', 'ritual_cute_web_engine_view_print_to_pdf',
            address, call, drop, key, paper, pages), self)

  @overload(QPrinter)
  def print(self, printer: QPrinter) -> None:
    """
    Calls Qt's 'void QWebEngineView::print(QPrinter *printer)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#print

    Parameters
    ----------

    printer : QPrinter
      Passed on as the address of its C++ object. None is refused: Qt ended
      the program.

    Raises
    ------

    RuntimeError
      The page is discarded; see 'QWebEnginePage.setLifecycleState'. Qt
      ended the program.
    """
    QWebEngineView.page(self)._refuseDiscarded()
    #  void QWebEngineView::print(QPrinter *printer)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView5printEP8QPrinter',
        self._addressOf(printer),
    )

  def stop(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#stop
    """
    #  void QWebEngineView::stop()
    self.uglySide.call('ritual_ZN14QWebEngineView4stopEv')

  def back(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::back()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#back
    """
    #  void QWebEngineView::back()
    self.uglySide.call('ritual_ZN14QWebEngineView4backEv')

  def forward(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::forward()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#forward
    """
    #  void QWebEngineView::forward()
    self.uglySide.call('ritual_ZN14QWebEngineView7forwardEv')

  def reload(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::reload()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#reload
    """
    #  void QWebEngineView::reload()
    self.uglySide.call('ritual_ZN14QWebEngineView6reloadEv')

  def loadStarted(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::loadStarted()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#loadStarted
    """
    #  void QWebEngineView::loadStarted()
    self.uglySide.call('ritual_ZN14QWebEngineView11loadStartedEv')

  @overload(int)
  def loadProgress(self, progress: int) -> None:
    """
    Calls Qt's 'void QWebEngineView::loadProgress(int progress)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#loadProgress

    Parameters
    ----------

    progress : int
      Passed on as it is.
    """
    #  void QWebEngineView::loadProgress(int progress)
    self.uglySide.call('ritual_ZN14QWebEngineView12loadProgressEi', progress)

  @overload(bool)
  def loadFinished(self, a0: bool) -> None:
    """
    Calls Qt's 'void QWebEngineView::loadFinished(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#loadFinished

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QWebEngineView::loadFinished(bool a0)
    self.uglySide.call('ritual_ZN14QWebEngineView12loadFinishedEb', a0)

  @overload(str)
  def titleChanged(self, title: str) -> None:
    """
    Calls Qt's 'void QWebEngineView::titleChanged(const QString &title)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#titleChanged

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineView::titleChanged(const QString &title)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView12titleChangedERK7QString', title,
    )

  def selectionChanged(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::selectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#selectionChanged
    """
    #  void QWebEngineView::selectionChanged()
    self.uglySide.call('ritual_ZN14QWebEngineView16selectionChangedEv')

  @overload(QUrl)
  def urlChanged(self, a0: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineView::urlChanged(const QUrl &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#urlChanged

    Parameters
    ----------

    a0 : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineView::urlChanged(const QUrl &a0)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView10urlChangedERK4QUrl', self._valueOf(a0),
    )

  @overload(QUrl)
  def iconUrlChanged(self, a0: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineView::iconUrlChanged(const QUrl &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#iconUrlChanged

    Parameters
    ----------

    a0 : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineView::iconUrlChanged(const QUrl &a0)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView14iconUrlChangedERK4QUrl',
        self._valueOf(a0),
    )

  @overload(QIcon)
  def iconChanged(self, a0: QIcon) -> None:
    """
    Calls Qt's 'void QWebEngineView::iconChanged(const QIcon &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#iconChanged

    Parameters
    ----------

    a0 : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QWebEngineView::iconChanged(const QIcon &a0)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView11iconChangedERK5QIcon', self._valueOf(a0),
    )

  @overload(QWebEnginePage.RenderProcessTerminationStatus, int)
  def renderProcessTerminated(
      self,
      terminationStatus: QWebEnginePage.RenderProcessTerminationStatus,
      exitCode: int,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineView::renderProcessTerminated(QWebEnginePage::
    RenderProcessTerminationStatus terminationStatus, int exitCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#renderProcessTerminated

    Parameters
    ----------

    terminationStatus : QWebEnginePage.RenderProcessTerminationStatus
      Passed on as its number.

    exitCode : int
      Passed on as it is.
    """
    #  void QWebEngineView::renderProcessTerminated(QWebEnginePage::
    #      RenderProcessTerminationStatus terminationStatus, int exitCode)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView23renderProcessTerminatedEN14QWebEnginePa'
        'ge30RenderProcessTerminationStatusEi',
        terminationStatus.value, exitCode,
    )

  @overload(str, bool)
  def pdfPrintingFinished(self, filePath: str, success: bool) -> None:
    """
    Calls Qt's 'void QWebEngineView::pdfPrintingFinished(const QString
    &filePath, bool success)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#pdfPrintingFinished

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    success : bool
      Passed on as it is.
    """
    #  void QWebEngineView::pdfPrintingFinished(const QString &filePath, bool
    #      success)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView19pdfPrintingFinishedERK7QStringb',
        filePath, success,
    )

  def printRequested(self) -> None:
    """
    Calls Qt's 'void QWebEngineView::printRequested()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#printRequested
    """
    #  void QWebEngineView::printRequested()
    self.uglySide.call('ritual_ZN14QWebEngineView14printRequestedEv')

  @overload(QWebEngineFrame)
  def printRequestedByFrame(self, frame: QWebEngineFrame) -> None:
    """
    Calls Qt's 'void QWebEngineView::printRequestedByFrame(QWebEngineFrame
    frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#printRequestedByFrame

    Parameters
    ----------

    frame : QWebEngineFrame
      Passed on as a value: Qt reads the C++ QWebEngineFrame, which stays
      Python's own.
    """
    #  void QWebEngineView::printRequestedByFrame(QWebEngineFrame frame)
    self.uglySide.call(
        'ritual_ZN14QWebEngineView21printRequestedByFrameE15QWebEngineFrame',
        self._valueOf(frame),
    )

  @overload(bool)
  def printFinished(self, success: bool) -> None:
    """
    Calls Qt's 'void QWebEngineView::printFinished(bool success)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#printFinished

    Parameters
    ----------

    success : bool
      Passed on as it is.
    """
    #  void QWebEngineView::printFinished(bool success)
    self.uglySide.call('ritual_ZN14QWebEngineView13printFinishedEb', success)

  @overload(QWebEnginePage.WebWindowType)
  def createWindow(
      self,
      type: QWebEnginePage.WebWindowType,
  ) -> Optional[QWebEngineView]:
    """
    Calls Qt's 'QWebEngineView
    *QWebEngineView::createWindow(QWebEnginePage::WebWindowType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#createWindow

    Parameters
    ----------

    type : QWebEnginePage.WebWindowType
      Passed on as its number.

    Returns
    -------

    Optional[QWebEngineView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineView
    #      *QWebEngineView::createWindow(QWebEnginePage::WebWindowType type)
    ritual = (
        'ritual_ZN14QWebEngineView12createWindowEN14QWebEnginePage13WebWind'
        'owTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEngineView12createWindowEN14QWebEnginePage13W'
          'ebWindowTypeE')
    address = self.uglySide.call(ritual, type.value)
    return QWebEngineView._cuteAt(address)

  @overload(QContextMenuEvent)
  def contextMenuEvent(self, event: QContextMenuEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::contextMenuEvent(QContextMenuEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineview.html#contextMenuEvent

    Parameters
    ----------

    event : QContextMenuEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::contextMenuEvent(QContextMenuEvent *a0)
    ritual = (
        'ritual_ZN14QWebEngineView16contextMenuEventEP17QContextMenuEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEngineView16contextMenuEventEP17QContextMenuE'
          'vent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QEvent)
  def event(self, ev: QEvent) -> bool:
    """
    Calls Qt's 'bool QWebEngineView::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#event

    Parameters
    ----------

    ev : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QWebEngineView::event(QEvent *a0)
    ritual = 'ritual_ZN14QWebEngineView5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEngineView5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QShowEvent)
  @overload(NoneType)
  def showEvent(self, event: Optional[QShowEvent]) -> None:
    """
    Calls Qt's 'void QWebEngineView::showEvent(QShowEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#showEvent

    Parameters
    ----------

    event : Optional[QShowEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineView::showEvent(QShowEvent *a0)
    self._needEvent(event)
    ritual = 'ritual_ZN14QWebEngineView9showEventEP10QShowEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEngineView9showEventEP10QShowEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QHideEvent)
  @overload(NoneType)
  def hideEvent(self, event: Optional[QHideEvent]) -> None:
    """
    Calls Qt's 'void QWebEngineView::hideEvent(QHideEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#hideEvent

    Parameters
    ----------

    event : Optional[QHideEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineView::hideEvent(QHideEvent *a0)
    self._needEvent(event)
    ritual = 'ritual_ZN14QWebEngineView9hideEventEP10QHideEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEngineView9hideEventEP10QHideEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QCloseEvent)
  def closeEvent(self, event: QCloseEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::closeEvent(QCloseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#closeEvent

    Parameters
    ----------

    event : QCloseEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::closeEvent(QCloseEvent *a0)
    ritual = 'ritual_ZN14QWebEngineView10closeEventEP11QCloseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEngineView10closeEventEP11QCloseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QDragEnterEvent)
  def dragEnterEvent(self, e: QDragEnterEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::dragEnterEvent(QDragEnterEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#dragEnterEvent

    Parameters
    ----------

    e : QDragEnterEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::dragEnterEvent(QDragEnterEvent *e)
    ritual = 'ritual_ZN14QWebEngineView14dragEnterEventEP15QDragEnterEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEngineView14dragEnterEventEP15QDragEnterEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragLeaveEvent)
  def dragLeaveEvent(self, e: QDragLeaveEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::dragLeaveEvent(QDragLeaveEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#dragLeaveEvent

    Parameters
    ----------

    e : QDragLeaveEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::dragLeaveEvent(QDragLeaveEvent *e)
    ritual = 'ritual_ZN14QWebEngineView14dragLeaveEventEP15QDragLeaveEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEngineView14dragLeaveEventEP15QDragLeaveEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragMoveEvent)
  def dragMoveEvent(self, e: QDragMoveEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::dragMoveEvent(QDragMoveEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#dragMoveEvent

    Parameters
    ----------

    e : QDragMoveEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::dragMoveEvent(QDragMoveEvent *e)
    ritual = 'ritual_ZN14QWebEngineView13dragMoveEventEP14QDragMoveEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWebEngineView13dragMoveEventEP14QDragMoveEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDropEvent)
  def dropEvent(self, e: QDropEvent) -> None:
    """
    Calls Qt's 'void QWebEngineView::dropEvent(QDropEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#dropEvent

    Parameters
    ----------

    e : QDropEvent
      Passed on as the address of its C++ object.
    """
    #  void QWebEngineView::dropEvent(QDropEvent *e)
    ritual = 'ritual_ZN14QWebEngineView9dropEventEP10QDropEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWebEngineView9dropEventEP10QDropEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(str)
  @overload(str, QWebEnginePage.FindFlags)
  @overload(str, QWebEnginePage.FindFlags, object)
  def findText(
      self,
      subString: str,
      options: QWebEnginePage.FindFlags = QWebEnginePage.FindFlags(),
      resultCallback: Optional[Callable] = None,
  ) -> None:
    """
    Searches the page for a text, and hands a function of Python the
    result, as Qt's 'void QWebEngineView::findText(const QString
    &subString, QWebEnginePage::FindFlags options, const std::function<void
    (const QWebEngineFindTextResult &)> &resultCallback)' does with a
    function of C++: 'view.findText("cute", QWebEnginePage.FindFlags(),
    lambda result: print(result.numberOfMatches()))'. Written by hand: a
    ritual written by hand runs Qt's function with a functor of C++ that
    calls the function of Python.

    Qt returns at once, and calls the function once the search has
    ended, with Python's own copy of the result, a
    QWebEngineFindTextResult. What the function raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt; while an exception is kept, the function is not called. Qt keeps
    the function until it has called it, or until it lets go of the
    search, and Python holds it exactly as long.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineview.html#findText

    Parameters
    ----------

    subString : str
      Passed on as it is: a QString is made of it for the call. An empty
      one ends the search, as Qt says.

    options : QWebEnginePage.FindFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QWebEnginePage.FindFlags().

    resultCallback : Optional[Callable]
      Called with the result. May be left out, as in Qt, or None: Qt then
      hands the result to nothing.

    Raises
    ------

    TypeException
      'resultCallback' is neither None nor anything Python can call.

    TypeError
      'resultCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    import itertools
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    #  void QWebEngineView::findText(const QString &subString,
    #      QWebEnginePage::FindFlags options, const std::function<void (const
    #      QWebEngineFindTextResult &)> &resultCallback)
    ritual = 'ritual_cute_web_engine_view_find_text'
    if resultCallback is None:
      self.uglySide.call(ritual, subString, options.value, None, None, None)
      return
    if not callable(resultCallback):
      raise TypeException('resultCallback', resultCallback, Callable)
    try:
      signature = inspect.signature(resultCallback)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind(None)
      except TypeError as typeError:
        infoSpec = """Qt's 'QWebEngineView::findText' takes a function it
        calls with the result, and %r cannot be called so: %s."""
        info = infoSpec % (resultCallback, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__find_text_functions__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function of each call by its key, the two functions of C
      #  every such functor calls, and the next key.
      waiting = dict()

      def call(key: int, result: int) -> None:
        """Hands a function of Python the result of its search, for Qt."""
        from ..QtWebEngineCore import QWebEngineFindTextResult
        try:
          if Rituals.hasKeptException():
            #  No copy either: removing one would raise the exception.
            return
          #  QWebEngineFindTextResult::QWebEngineFindTextResult(const
          #      QWebEngineFindTextResult &other)
          given = QWebEngineFindTextResult._cuteOwning(Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN24QWebEngineFindTextResultC1ERKS_', result))
          waiting[key](given)
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of a function Qt lets go of."""
        waiting.pop(key, None)

      callShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
      dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (
          waiting, callShape(call), dropShape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__find_text_functions__', state)
    #  Asked before the function is held: asking runs a ritual, which
    #  raises 'RuntimeError' for a view Qt removed, or an exception kept,
    #  and Qt then takes nothing.
    address = self.uglySide.getAddress()
    waiting, call, drop, keys = state
    key = next(keys)
    waiting[key] = resultCallback
    try:
      Rituals.callFrom(
          'QtWebEngineWidgets', ritual, address, subString, options.value,
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. What
      #  else is raised is raised after Qt took the functor, as an
      #  exception kept, and Qt lets go of it by 'drop'.
      waiting.pop(key, None)
      raise
