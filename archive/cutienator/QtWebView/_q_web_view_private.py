"""
QWebViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebView/6.12.0/QtWebView/private/qwebview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QWebViewPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from ..QtGui import QWindow
  from . import QWebView, QWebViewSettingsPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']
  QWebView = WAIT['QWebView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebViewPrivate(QObject):
  """
  The cute side of Qt's QWebViewPrivate: a plain Python object standing in
  front of one C++ QWebViewPrivate.

  It is built on the cute 'QObject', as Qt's QWebViewPrivate is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebViewPrivate that has a ritual and that Python
  can call so far, 20 names in all: 'initialize', 'settings',
  'httpUserAgent', 'setHttpUserAgent', 'setUrl', 'canGoBack', 'canGoForward',
  'title', 'url', 'loadProgress', 'isLoading', 'goBack', 'goForward', 'stop',
  'reload', 'loadHtml', 'setCookie', 'deleteCookie', 'deleteAllCookies',
  'nativeWindow'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QWebViewPrivate that Python can read are attributes, 1
  in all: 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QWebViewPrivate::runJavaScript(const QString &script, const
    std::function<void (const QVariant &)> &resultCallback)': names
    'std::function<void (const QVariant &)>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QWebViewPrivate is created at the first use, not by
    'QWebViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebViewPrivate.
  - Qt tells when it has removed the C++ QWebViewPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWebViewPrivate that has no cute function yet,
    'runJavaScript', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebViewPrivate'

  #  A C++ QWebViewPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebViewPrivate'

  #  The functions Qt calls itself that QWebViewPrivate is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'runJavaScript': (
          'void QWebViewPrivate::runJavaScript(const QString &, const '
          'std::function<void (const QVariant &)> &)',
      ),
  }

  #  The functions Qt calls itself that QWebViewPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initialize': (
          ('_ZN15QWebViewPrivate10initializeEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'settings': (
          ('_ZNK15QWebViewPrivate8settingsEv',
           ('address', 'address', 'QtWebView:QWebViewSettingsPrivate'),
           ()),
      ),
      'httpUserAgent': (
          ('_ZNK15QWebViewPrivate13httpUserAgentEv',
           ('address', 'text', ''),
           ()),
      ),
      'setHttpUserAgent': (
          ('_ZN15QWebViewPrivate16setHttpUserAgentERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setUrl': (
          ('_ZN15QWebViewPrivate6setUrlERK4QUrl',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'canGoBack': (
          ('_ZNK15QWebViewPrivate9canGoBackEv',
           ('bool', 'number', ''),
           ()),
      ),
      'canGoForward': (
          ('_ZNK15QWebViewPrivate12canGoForwardEv',
           ('bool', 'number', ''),
           ()),
      ),
      'title': (
          ('_ZNK15QWebViewPrivate5titleEv',
           ('address', 'text', ''),
           ()),
      ),
      'url': (
          ('_ZNK15QWebViewPrivate3urlEv',
           ('address', 'value', 'QtCore:QUrl'),
           ()),
      ),
      'loadProgress': (
          ('_ZNK15QWebViewPrivate12loadProgressEv',
           ('int', 'number', ''),
           ()),
      ),
      'isLoading': (
          ('_ZNK15QWebViewPrivate9isLoadingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'goBack': (
          ('_ZN15QWebViewPrivate6goBackEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'goForward': (
          ('_ZN15QWebViewPrivate9goForwardEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'stop': (
          ('_ZN15QWebViewPrivate4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reload': (
          ('_ZN15QWebViewPrivate6reloadEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'loadHtml': (
          ('_ZN15QWebViewPrivate8loadHtmlERK7QStringRK4QUrl',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'setCookie': (
          ('_ZN15QWebViewPrivate9setCookieERK7QStringS2_S2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'deleteCookie': (
          ('_ZN15QWebViewPrivate12deleteCookieERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'deleteAllCookies': (
          ('_ZN15QWebViewPrivate16deleteAllCookiesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'nativeWindow': (
          ('_ZNK15QWebViewPrivate12nativeWindowEv',
           ('address', 'address', 'QtGui:QWindow'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QWebView]:
    """
    Reads Qt's data member 'QWebView * QWebViewPrivate::q_ptr'.
    """
    #  reads the data member QWebView * QWebViewPrivate::q_ptr
    address = self.uglySide.call('ritual_get_15QWebViewPrivate5q_ptr')
    from . import QWebView
    return QWebView._cuteAt(address)

  @abstract
  def settings(self) -> Optional[QWebViewSettingsPrivate]:
    """
    Qt's 'QWebViewSettingsPrivate *QWebViewPrivate::settings() const', an
    abstract method: a class built on QWebViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#settings

    Returns
    -------

    Optional[QWebViewSettingsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def httpUserAgent(self) -> str:
    """
    Qt's 'QString QWebViewPrivate::httpUserAgent() const', an abstract
    method: a class built on QWebViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#httpUserAgent

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def canGoBack(self) -> bool:
    """
    Qt's 'bool QWebViewPrivate::canGoBack() const', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#canGoBack
    """

  @abstract
  def canGoForward(self) -> bool:
    """
    Qt's 'bool QWebViewPrivate::canGoForward() const', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#canGoForward
    """

  @abstract
  def title(self) -> str:
    """
    Qt's 'QString QWebViewPrivate::title() const', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def url(self) -> QUrl:
    """
    Qt's 'QUrl QWebViewPrivate::url() const', an abstract method: a class
    built on QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """

  @abstract
  def loadProgress(self) -> int:
    """
    Qt's 'int QWebViewPrivate::loadProgress() const', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#loadProgress
    """

  @abstract
  def isLoading(self) -> bool:
    """
    Qt's 'bool QWebViewPrivate::isLoading() const', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#isLoading
    """

  @abstract
  def nativeWindow(self) -> Optional[QWindow]:
    """
    Qt's 'QWindow *QWebViewPrivate::nativeWindow() const', an abstract
    method: a class built on QWebViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#nativeWindow

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QWebView) -> None:
    """
    Writes Qt's data member 'QWebView * QWebViewPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWebView
    if not isinstance(value, (QWebView, NoneType)):
      raise TypeException('q_ptr', value, QWebView, NoneType)
    #  writes the data member QWebView * QWebViewPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_15QWebViewPrivate5q_ptr', self._addressOf(value),
    )

  @overload(str)
  @abstract
  def setHttpUserAgent(self, httpUserAgent: str) -> None:
    """
    Qt's 'void QWebViewPrivate::setHttpUserAgent(const QString
    &httpUserAgent)', an abstract method: a class built on QWebViewPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebviewprivate.html#setHttpUserAgent

    Parameters
    ----------

    httpUserAgent : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(QUrl)
  @abstract
  def setUrl(self, url: QUrl) -> None:
    """
    Qt's 'void QWebViewPrivate::setUrl(const QUrl &url)', an abstract method:
    a class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#setUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """

  @overload(str, str, str)
  @abstract
  def setCookie(self, domain: str, name: str, value: str) -> None:
    """
    Qt's 'void QWebViewPrivate::setCookie(const QString &domain, const
    QString &name, const QString &value)', an abstract method: a class built
    on QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#setCookie

    Parameters
    ----------

    domain : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWebView)
  @overload(NoneType)
  def __init__(self, view: Optional[QWebView]) -> None:
    """
    Notes what was given, for Qt's 'QWebViewPrivate::QWebViewPrivate(QWebView
    *view)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebviewprivate.html#QWebViewPrivate

    Parameters
    ----------

    view : Optional[QWebView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWebViewPrivate::QWebViewPrivate(QWebView *view)
    self._noteCreation(QWebViewPrivate, lambda: Rituals.callFrom(
        'QtWebView', 'ritual_ZN15QWebViewPrivateC1EP8QWebView',
        self._addressOf(view),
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

  @overload(QObject)
  @overload(NoneType)
  @abstract
  def initialize(self, context: Optional[QObject]) -> None:
    """
    Qt's 'void QWebViewPrivate::initialize(QObject *context)', an abstract
    method: a class built on QWebViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#initialize

    Parameters
    ----------

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def goBack(self) -> None:
    """
    Qt's 'void QWebViewPrivate::goBack()', an abstract method: a class built
    on QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#goBack
    """

  @abstract
  def goForward(self) -> None:
    """
    Qt's 'void QWebViewPrivate::goForward()', an abstract method: a class
    built on QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#goForward
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QWebViewPrivate::stop()', an abstract method: a class built on
    QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#stop
    """

  @abstract
  def reload(self) -> None:
    """
    Qt's 'void QWebViewPrivate::reload()', an abstract method: a class built
    on QWebViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#reload
    """

  @overload(str, QUrl)
  @abstract
  def loadHtml(self, html: str, baseUrl: QUrl) -> None:
    """
    Qt's 'void QWebViewPrivate::loadHtml(const QString &html, const QUrl
    &baseUrl)', an abstract method: a class built on QWebViewPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#loadHtml

    Parameters
    ----------

    html : str
      Passed on as it is: a QString is made of it for the call.

    baseUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """

  @overload(str, str)
  @abstract
  def deleteCookie(self, domain: str, name: str) -> None:
    """
    Qt's 'void QWebViewPrivate::deleteCookie(const QString &domain, const
    QString &name)', an abstract method: a class built on QWebViewPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewprivate.html#deleteCookie

    Parameters
    ----------

    domain : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @abstract
  def deleteAllCookies(self) -> None:
    """
    Qt's 'void QWebViewPrivate::deleteAllCookies()', an abstract method: a
    class built on QWebViewPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebviewprivate.html#deleteAllCookies
    """

  @staticmethod
  def runJavaScript(*__, **_) -> Never:
    """
    Qt's 'void QWebViewPrivate::runJavaScript(const QString &script, const
    std::function<void (const QVariant &)> &resultCallback)': names
    'std::function<void (const QVariant &)>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QWebViewPrivate.runJavaScript' has no cute function yet. Qt's "
        "'void QWebViewPrivate::runJavaScript(const QString &script, const "
        "std::function<void (const QVariant &)> &resultCallback)': names "
        "'std::function<void (const QVariant &)>', which has no cute class "
        "yet.")
