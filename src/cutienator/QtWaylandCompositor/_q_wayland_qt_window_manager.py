"""
QWaylandQtWindowManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandqtwindowmanager.h, Qt 6.12.0. Changes made
#  here are lost, save the base class, what stands on it and 'findIn', by
#  hand on 2026-12-26 (the ledger's P339), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QWaylandCompositorExtension

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QUrl
  from . import QWaylandClient, QWaylandCompositor, QWaylandObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']
  QWaylandClient = WAIT['QWaylandClient']
  QWaylandCompositor = WAIT['QWaylandCompositor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQtWindowManager(QWaylandCompositorExtension):
  """
  The cute side of Qt's QWaylandQtWindowManager: a plain Python object
  standing in front of one C++ QWaylandQtWindowManager.

  It is built on the cute 'QWaylandCompositorExtension', as Qt's
  QWaylandQtWindowManager is built on Qt's QWaylandCompositorExtension, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQtWindowManager that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr',
  'showIsFullScreen', 'setShowIsFullScreen', 'sendQuitMessage', 'initialize',
  'interface', 'interfaceName', 'showIsFullScreenChanged', 'openUrl'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtWindowManager::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWaylandQtWindowManager::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQtWindowManager is created by
    'QWaylandQtWindowManager(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandQtWindowManager.
  - Qt tells when it has removed the C++ QWaylandQtWindowManager. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QWaylandQtWindowManager::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#tr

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
    #  QString QWaylandQtWindowManager::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN23QWaylandQtWindowManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface
    *QWaylandQtWindowManager::interface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandQtWindowManager::interface()
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN23QWaylandQtWindowManager9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandQtWindowManager::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandQtWindowManager::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN23QWaylandQtWindowManager13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandQtWindowManager]:
    """
    Gives the QWaylandQtWindowManager among the extensions of 'container', or
    None where it has none. Written by hand on 2026-12-26, as the 'findIn' of
    the class template Qt's QWaylandQtWindowManager is built on (the ledger's
    P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandQtWindowManager._findIn(container)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtWindowManager'
  #  The signals Qt declares in QWaylandQtWindowManager, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('showIsFullScreenChanged', 'openUrl')

  #  A C++ QWaylandQtWindowManager Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQtWindowManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def extensionInterface(self) -> Optional[int]:
    """
    Gives the address of the 'wl_interface' the extension is known by, as
    'interface' does. Written by hand on 2026-12-26: the class template Qt's
    QWaylandQtWindowManager is built on writes it (the ledger's P339).
    """
    return QWaylandQtWindowManager.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandQtWindowManager::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtWindowManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QWaylandQtWindowManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def showIsFullScreen(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQtWindowManager::showIsFullScreen() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#showIsFullScreen
    """
    #  bool QWaylandQtWindowManager::showIsFullScreen() const
    return self.uglySide.call(
        'ritual_ZNK23QWaylandQtWindowManager16showIsFullScreenEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setShowIsFullScreen(self, value: bool) -> None:
    """
    Calls Qt's 'void QWaylandQtWindowManager::setShowIsFullScreen(bool
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#setShowIsFullScreen

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QWaylandQtWindowManager::setShowIsFullScreen(bool value)
    self.uglySide.call(
        'ritual_ZN23QWaylandQtWindowManager19setShowIsFullScreenEb', value,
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
    Calls Qt's 'QWaylandQtWindowManager::QWaylandQtWindowManager()' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html
    """
    #  QWaylandQtWindowManager::QWaylandQtWindowManager()
    self._noteCreation(QWaylandQtWindowManager, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN23QWaylandQtWindowManagerC1Ev',
    ))

  @overload(QWaylandCompositor)
  @overload(NoneType)
  def __init__(self, compositor: Optional[QWaylandCompositor]) -> None:
    """
    Calls Qt's
    'QWaylandQtWindowManager::QWaylandQtWindowManager(QWaylandCompositor
    *compositor)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html

    Parameters
    ----------

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWaylandQtWindowManager::QWaylandQtWindowManager(QWaylandCompositor
    #      *compositor)
    self._noteCreation(QWaylandQtWindowManager, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN23QWaylandQtWindowManagerC1EP18QWaylandCompositor',
        self._addressOf(compositor),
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

  @overload(QWaylandClient)
  def sendQuitMessage(self, client: QWaylandClient) -> None:
    """
    Calls Qt's 'void QWaylandQtWindowManager::sendQuitMessage(QWaylandClient
    *client)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#sendQuitMessage

    Parameters
    ----------

    client : QWaylandClient
      Passed on as the address of its C++ object.
    """
    #  void QWaylandQtWindowManager::sendQuitMessage(QWaylandClient *client)
    self.uglySide.call(
        'ritual_ZN23QWaylandQtWindowManager15sendQuitMessageEP14QWaylandCli'
        'ent',
        self._addressOf(client),
    )

  def initialize(self) -> None:
    """
    Calls Qt's 'void QWaylandQtWindowManager::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#initialize
    """
    #  void QWaylandQtWindowManager::initialize()
    ritual = 'ritual_ZN23QWaylandQtWindowManager10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QWaylandQtWindowManager10initializeEv'
    self.uglySide.call(ritual)

  def showIsFullScreenChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtWindowManager::showIsFullScreenChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html
    """
    #  void QWaylandQtWindowManager::showIsFullScreenChanged()
    self.uglySide.call(
        'ritual_ZN23QWaylandQtWindowManager23showIsFullScreenChangedEv',
    )

  @overload(QWaylandClient, QUrl)
  @overload(NoneType, QUrl)
  def openUrl(self, client: Optional[QWaylandClient], url: QUrl) -> None:
    """
    Calls Qt's 'void QWaylandQtWindowManager::openUrl(QWaylandClient *client,
    const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtwindowmanager.html#openUrl

    Parameters
    ----------

    client : Optional[QWaylandClient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWaylandQtWindowManager::openUrl(QWaylandClient *client, const
    #      QUrl &url)
    self.uglySide.call(
        'ritual_ZN23QWaylandQtWindowManager7openUrlEP14QWaylandClientRK4QUr'
        'l',
        self._addressOf(client), self._valueOf(url),
    )
