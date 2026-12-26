"""
QWaylandXdgShell binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandxdgshell.h, Qt 6.12.0. Changes made here are
#  lost, save the base class, what stands on it and 'findIn', by hand on
#  2026-12-26 (the ledger's P339), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QWaylandShell

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QWaylandClient, QWaylandCompositor, QWaylandObject
  from . import QWaylandXdgPopup, QWaylandXdgSurface, QWaylandXdgToplevel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandClient = WAIT['QWaylandClient']
  QWaylandCompositor = WAIT['QWaylandCompositor']
  QWaylandXdgPopup = WAIT['QWaylandXdgPopup']
  QWaylandXdgSurface = WAIT['QWaylandXdgSurface']
  QWaylandXdgToplevel = WAIT['QWaylandXdgToplevel']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandXdgShell(QWaylandShell):
  """
  The cute side of Qt's QWaylandXdgShell: a plain Python object standing in
  front of one C++ QWaylandXdgShell.

  It is built on the cute 'QWaylandShell', as Qt's QWaylandXdgShell is built
  on Qt's QWaylandShell, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandXdgShell that has a ritual and that Python
  can call so far, 10 names in all: 'metaObject', 'tr', 'initialize',
  'interface', 'interfaceName', 'ping', 'xdgSurfaceCreated',
  'toplevelCreated', 'popupCreated', 'pong'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandXdgShell::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandXdgShell::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 20 functions Qt declares: 6 not a gap.

  What to expect
  --------------

  - The C++ QWaylandXdgShell is created by 'QWaylandXdgShell(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandXdgShell.
  - Qt tells when it has removed the C++ QWaylandXdgShell. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QWaylandXdgShell::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#tr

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
    #  QString QWaylandXdgShell::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN16QWaylandXdgShell2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandXdgShell::interface()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandXdgShell::interface()
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN16QWaylandXdgShell9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandXdgShell::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgshell.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandXdgShell::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN16QWaylandXdgShell13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandXdgShell]:
    """
    Gives the QWaylandXdgShell among the extensions of 'container', or None
    where it has none. Written by hand on 2026-12-26, as the 'findIn' of the
    class template Qt's QWaylandXdgShell is built on (the ledger's P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandXdgShell._findIn(container)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandXdgShell'
  #  The signals Qt declares in QWaylandXdgShell, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'xdgSurfaceCreated', 'toplevelCreated', 'popupCreated', 'pong',
  )

  #  A C++ QWaylandXdgShell Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandXdgShell'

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
    QWaylandXdgShell is built on writes it (the ledger's P339).
    """
    return QWaylandXdgShell.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandXdgShell::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandXdgShell::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QWaylandXdgShell10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QWaylandXdgShell::QWaylandXdgShell()' at once: Qt watches the
    object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgshell.html#QWaylandXdgShell
    """
    #  QWaylandXdgShell::QWaylandXdgShell()
    self._noteCreation(QWaylandXdgShell, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN16QWaylandXdgShellC1Ev',
    ))

  @overload(QWaylandCompositor)
  @overload(NoneType)
  def __init__(self, compositor: Optional[QWaylandCompositor]) -> None:
    """
    Calls Qt's 'QWaylandXdgShell::QWaylandXdgShell(QWaylandCompositor
    *compositor)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgshell.html#QWaylandXdgShell

    Parameters
    ----------

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWaylandXdgShell::QWaylandXdgShell(QWaylandCompositor *compositor)
    self._noteCreation(QWaylandXdgShell, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN16QWaylandXdgShellC1EP18QWaylandCompositor',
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgShell::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#initialize
    """
    #  void QWaylandXdgShell::initialize()
    ritual = 'ritual_ZN16QWaylandXdgShell10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QWaylandXdgShell10initializeEv'
    self.uglySide.call(ritual)

  @overload(QWaylandClient)
  def ping(self, client: QWaylandClient) -> int:
    """
    Calls Qt's 'uint QWaylandXdgShell::ping(QWaylandClient *client)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#ping

    Parameters
    ----------

    client : QWaylandClient
      Passed on as the address of its C++ object.
    """
    #  uint QWaylandXdgShell::ping(QWaylandClient *client)
    return self.uglySide.call(
        'ritual_ZN16QWaylandXdgShell4pingEP14QWaylandClient',
        self._addressOf(client),
    )

  @overload(QWaylandXdgSurface)
  @overload(NoneType)
  def xdgSurfaceCreated(
      self,
      xdgSurface: Optional[QWaylandXdgSurface],
  ) -> None:
    """
    Calls Qt's 'void QWaylandXdgShell::xdgSurfaceCreated(QWaylandXdgSurface
    *xdgSurface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgshell.html#xdgSurfaceCreated

    Parameters
    ----------

    xdgSurface : Optional[QWaylandXdgSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandXdgShell::xdgSurfaceCreated(QWaylandXdgSurface
    #      *xdgSurface)
    self.uglySide.call(
        'ritual_ZN16QWaylandXdgShell17xdgSurfaceCreatedEP18QWaylandXdgSurfa'
        'ce',
        self._addressOf(xdgSurface),
    )

  @overload(QWaylandXdgToplevel, QWaylandXdgSurface)
  @overload(QWaylandXdgToplevel, NoneType)
  @overload(NoneType, QWaylandXdgSurface)
  @overload(NoneType, NoneType)
  def toplevelCreated(
      self,
      toplevel: Optional[QWaylandXdgToplevel],
      xdgSurface: Optional[QWaylandXdgSurface],
  ) -> None:
    """
    Calls Qt's 'void QWaylandXdgShell::toplevelCreated(QWaylandXdgToplevel
    *toplevel, QWaylandXdgSurface *xdgSurface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgshell.html#toplevelCreated

    Parameters
    ----------

    toplevel : Optional[QWaylandXdgToplevel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    xdgSurface : Optional[QWaylandXdgSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandXdgShell::toplevelCreated(QWaylandXdgToplevel *toplevel,
    #      QWaylandXdgSurface *xdgSurface)
    self.uglySide.call(
        'ritual_ZN16QWaylandXdgShell15toplevelCreatedEP19QWaylandXdgTopleve'
        'lP18QWaylandXdgSurface',
        self._addressOf(toplevel), self._addressOf(xdgSurface),
    )

  @overload(QWaylandXdgPopup, QWaylandXdgSurface)
  @overload(QWaylandXdgPopup, NoneType)
  @overload(NoneType, QWaylandXdgSurface)
  @overload(NoneType, NoneType)
  def popupCreated(
      self,
      popup: Optional[QWaylandXdgPopup],
      xdgSurface: Optional[QWaylandXdgSurface],
  ) -> None:
    """
    Calls Qt's 'void QWaylandXdgShell::popupCreated(QWaylandXdgPopup *popup,
    QWaylandXdgSurface *xdgSurface)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#popupCreated

    Parameters
    ----------

    popup : Optional[QWaylandXdgPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    xdgSurface : Optional[QWaylandXdgSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandXdgShell::popupCreated(QWaylandXdgPopup *popup,
    #      QWaylandXdgSurface *xdgSurface)
    self.uglySide.call(
        'ritual_ZN16QWaylandXdgShell12popupCreatedEP16QWaylandXdgPopupP18QW'
        'aylandXdgSurface',
        self._addressOf(popup), self._addressOf(xdgSurface),
    )

  @overload(int)
  def pong(self, serial: int) -> None:
    """
    Calls Qt's 'void QWaylandXdgShell::pong(uint serial)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgshell.html#pong

    Parameters
    ----------

    serial : int
      Passed on as it is.
    """
    #  void QWaylandXdgShell::pong(uint serial)
    self.uglySide.call('ritual_ZN16QWaylandXdgShell4pongEj', serial)
