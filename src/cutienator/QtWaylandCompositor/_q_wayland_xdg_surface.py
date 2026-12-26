"""
QWaylandXdgSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandxdgshell.h, Qt 6.12.0. Changes made here are
#  lost, save 'data', written by hand on 2026-12-07, and '__init__',
#  'initialize', written by hand on 2026-12-23, and the base class, what
#  stands on it and 'findIn', by hand on 2026-12-26 (the ledger's P339), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, Qt
from . import QWaylandShellSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QRect
  from . import QWaylandObject, QWaylandQuickShellIntegration
  from . import QWaylandQuickShellSurfaceItem, QWaylandResource
  from . import QWaylandSurface, QWaylandXdgPopup, QWaylandXdgShell
  from . import QWaylandXdgToplevel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']
  QWaylandResource = WAIT['QWaylandResource']
  QWaylandSurface = WAIT['QWaylandSurface']
  QWaylandXdgShell = WAIT['QWaylandXdgShell']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandXdgSurface(QWaylandShellSurface):
  """
  The cute side of Qt's QWaylandXdgSurface: a plain Python object standing in
  front of one C++ QWaylandXdgSurface.

  It is built on the cute 'QWaylandShellSurface', as Qt's QWaylandXdgSurface
  is built on Qt's QWaylandShellSurface, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandXdgSurface that has a ritual and that Python
  can call so far, 23 names in all: 'metaObject', 'tr', 'appendFunction',
  'countFunction', 'atFunction', 'clearFunction', 'initialize', 'windowType',
  'shell', 'surface', 'toplevel', 'popup', 'windowGeometry', 'interface',
  'interfaceName', 'fromResource', 'createIntegration', 'shellChanged',
  'surfaceChanged', 'toplevelCreated', 'popupCreated',
  'windowGeometryChanged', 'data'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandXdgSurface::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandXdgSurface::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandXdgSurface is created by 'QWaylandXdgSurface(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandXdgSurface.
  - Qt tells when it has removed the C++ QWaylandXdgSurface. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'data' is written by hand: it gives a cute 'QQmlListProperty' of
    QObject, which reads as a sequence of Python and holds the surface
    alive; see 'QQmlListProperty'.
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
    Calls Qt's 'QString QWaylandXdgSurface::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#tr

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
    #  QString QWaylandXdgSurface::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandXdgSurface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  def appendFunction(list: int, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QWaylandXdgSurface::appendFunction(QQmlListProperty<QObject> *list,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#appendFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandXdgSurface::appendFunction(QQmlListProperty<QObject>
    #      *list, QObject *object)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface14appendFunctionEP16QQmlListPropertyI'
        '7QObjectEPS1_',
        CuteMixin._anAddress(list, True), CuteMixin._addressOf(object),
    )

  @staticmethod
  @overload(int)
  def countFunction(list: int) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandXdgSurface::countFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#countFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.
    """
    #  qsizetype QWaylandXdgSurface::countFunction(QQmlListProperty<QObject>
    #      *list)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface13countFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        CuteMixin._anAddress(list, True),
    )

  @staticmethod
  @overload(int, int)
  def atFunction(list: int, index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QWaylandXdgSurface::atFunction(QQmlListProperty<QObject> *list,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#atFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QWaylandXdgSurface::atFunction(QQmlListProperty<QObject>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface10atFunctionEP16QQmlListPropertyI7QOb'
        'jectEx',
        CuteMixin._anAddress(list, True), index,
    )
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  def clearFunction(list: int) -> None:
    """
    Calls Qt's 'void
    QWaylandXdgSurface::clearFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#clearFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.
    """
    #  void QWaylandXdgSurface::clearFunction(QQmlListProperty<QObject>
    #      *list)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface13clearFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        CuteMixin._anAddress(list, True),
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandXdgSurface::interface()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandXdgSurface::interface()
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandXdgSurface9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandXdgSurface::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandXdgSurface::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandXdgSurface]:
    """
    Gives the QWaylandXdgSurface among the extensions of 'container', or None
    where it has none. Written by hand on 2026-12-26, as the 'findIn' of the
    class template Qt's QWaylandXdgSurface is built on (the ledger's P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandXdgSurface._findIn(container)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def fromResource(resource: Optional[int]) -> Optional[QWaylandXdgSurface]:
    """
    Calls Qt's 'QWaylandXdgSurface
    *QWaylandXdgSurface::fromResource(::wl_resource *resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#fromResource

    Parameters
    ----------

    resource : Optional[int]
      The address of a '::wl_resource', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[QWaylandXdgSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandXdgSurface *QWaylandXdgSurface::fromResource(::wl_resource
    #      *resource)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurface12fromResourceEP11wl_resource',
        CuteMixin._anAddress(resource),
    )
    return QWaylandXdgSurface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandXdgSurface'
  #  The signals Qt declares in QWaylandXdgSurface, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'shellChanged', 'surfaceChanged', 'toplevelCreated', 'popupCreated',
      'windowGeometryChanged',
  )

  #  A C++ QWaylandXdgSurface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandXdgSurface'

  #  A function Qt calls itself and that cannot be handed to Python: Qt
  #  declares it private here. A class of a program that writes it anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'initialize': (
          'void QWaylandXdgSurface::initialize()',
      ),
  }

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
    QWaylandXdgSurface is built on writes it (the ledger's P339).
    """
    return QWaylandXdgSurface.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandXdgSurface::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandXdgSurface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QWaylandXdgSurface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def windowType(self) -> Qt.WindowType:
    """
    Calls Qt's 'Qt::WindowType QWaylandXdgSurface::windowType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#windowType

    Returns
    -------

    Qt.WindowType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.WindowType(number)'
      gives.
    """
    #  Qt::WindowType QWaylandXdgSurface::windowType() const
    ritual = 'ritual_ZNK18QWaylandXdgSurface10windowTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QWaylandXdgSurface10windowTypeEv'
    return Qt.WindowType(self.uglySide.call(ritual))

  def shell(self) -> Optional[QWaylandXdgShell]:
    """
    Calls Qt's 'QWaylandXdgShell *QWaylandXdgSurface::shell() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#shell

    Returns
    -------

    Optional[QWaylandXdgShell]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandXdgShell *QWaylandXdgSurface::shell() const
    address = self.uglySide.call('ritual_ZNK18QWaylandXdgSurface5shellEv')
    from . import QWaylandXdgShell
    return QWaylandXdgShell._cuteAt(address)

  def surface(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandXdgSurface::surface() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#surface

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurface *QWaylandXdgSurface::surface() const
    address = self.uglySide.call('ritual_ZNK18QWaylandXdgSurface7surfaceEv')
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def toplevel(self) -> Optional[QWaylandXdgToplevel]:
    """
    Calls Qt's 'QWaylandXdgToplevel *QWaylandXdgSurface::toplevel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#toplevel

    Returns
    -------

    Optional[QWaylandXdgToplevel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandXdgToplevel *QWaylandXdgSurface::toplevel() const
    address = self.uglySide.call('ritual_ZNK18QWaylandXdgSurface8toplevelEv')
    from . import QWaylandXdgToplevel
    return QWaylandXdgToplevel._cuteAt(address)

  def popup(self) -> Optional[QWaylandXdgPopup]:
    """
    Calls Qt's 'QWaylandXdgPopup *QWaylandXdgSurface::popup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#popup

    Returns
    -------

    Optional[QWaylandXdgPopup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandXdgPopup *QWaylandXdgSurface::popup() const
    address = self.uglySide.call('ritual_ZNK18QWaylandXdgSurface5popupEv')
    from . import QWaylandXdgPopup
    return QWaylandXdgPopup._cuteAt(address)

  def windowGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QWaylandXdgSurface::windowGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#windowGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QWaylandXdgSurface::windowGeometry() const
    address = self.uglySide.call(
        'ritual_ZNK18QWaylandXdgSurface14windowGeometryEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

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
    Calls Qt's 'QWaylandXdgSurface::QWaylandXdgSurface()' at once: Qt watches
    the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#QWaylandXdgSurface
    """
    #  QWaylandXdgSurface::QWaylandXdgSurface()
    self._noteCreation(QWaylandXdgSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandXdgSurfaceC1Ev',
    ))

  @overload(QWaylandXdgShell, QWaylandSurface, QWaylandResource)
  def __init__(
      self,
      xdgShell: QWaylandXdgShell,
      surface: QWaylandSurface,
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'QWaylandXdgSurface::QWaylandXdgSurface(QWaylandXdgShell
    *xdgShell, QWaylandSurface *surface, const QWaylandResource &resource)'
    at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#QWaylandXdgSurface

    Parameters
    ----------

    xdgShell : QWaylandXdgShell
      Passed on as the address of its C++ object.

    surface : QWaylandSurface
      Passed on as the address of its C++ object.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  QWaylandXdgSurface::QWaylandXdgSurface(QWaylandXdgShell *xdgShell,
    #      QWaylandSurface *surface, const QWaylandResource &resource)
    resource._needResource()
    self._noteCreation(QWaylandXdgSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandXdgSurfaceC1EP16QWaylandXdgShellP15QWaylandSurf'
        'aceRK16QWaylandResource',
        self._addressOf(xdgShell), self._addressOf(surface),
        self._valueOf(resource),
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

  @overload(QWaylandXdgShell, QWaylandSurface, QWaylandResource)
  def initialize(
      self,
      xdgShell: QWaylandXdgShell,
      surface: QWaylandSurface,
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::initialize(QWaylandXdgShell
    *xdgShell, QWaylandSurface *surface, const QWaylandResource &resource)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#initialize

    Parameters
    ----------

    xdgShell : QWaylandXdgShell
      Passed on as the address of its C++ object.

    surface : QWaylandSurface
      Passed on as the address of its C++ object.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  void QWaylandXdgSurface::initialize(QWaylandXdgShell *xdgShell,
    #      QWaylandSurface *surface, const QWaylandResource &resource)
    resource._needResource()
    self.uglySide.call(
        'ritual_ZN18QWaylandXdgSurface10initializeEP16QWaylandXdgShellP15QW'
        'aylandSurfaceRK16QWaylandResource',
        self._addressOf(xdgShell), self._addressOf(surface),
        self._valueOf(resource),
    )

  @overload()
  def initialize(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#initialize
    """
    #  void QWaylandXdgSurface::initialize()
    self.uglySide.call('ritual_ZN18QWaylandXdgSurface10initializeEv')

  @overload(QWaylandQuickShellSurfaceItem)
  @overload(NoneType)
  def createIntegration(
      self,
      item: Optional[QWaylandQuickShellSurfaceItem],
  ) -> Optional[QWaylandQuickShellIntegration]:
    """
    Calls Qt's 'QWaylandQuickShellIntegration
    *QWaylandXdgSurface::createIntegration(QWaylandQuickShellSurfaceItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#createIntegration

    Parameters
    ----------

    item : Optional[QWaylandQuickShellSurfaceItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickShellIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellIntegration *QWaylandXdgSurface::createIntegration(
    #      QWaylandQuickShellSurfaceItem *item)
    ritual = (
        'ritual_ZN18QWaylandXdgSurface17createIntegrationEP29QWaylandQuickS'
        'hellSurfaceItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QWaylandXdgSurface17createIntegrationEP29QWayland'
          'QuickShellSurfaceItem')
    address = self.uglySide.call(ritual, self._addressOf(item))
    from . import QWaylandQuickShellIntegration
    return QWaylandQuickShellIntegration._cuteAt(address)

  def shellChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::shellChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#shellChanged
    """
    #  void QWaylandXdgSurface::shellChanged()
    self.uglySide.call('ritual_ZN18QWaylandXdgSurface12shellChangedEv')

  def surfaceChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::surfaceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#surfaceChanged
    """
    #  void QWaylandXdgSurface::surfaceChanged()
    self.uglySide.call('ritual_ZN18QWaylandXdgSurface14surfaceChangedEv')

  def toplevelCreated(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::toplevelCreated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#toplevelCreated
    """
    #  void QWaylandXdgSurface::toplevelCreated()
    self.uglySide.call('ritual_ZN18QWaylandXdgSurface15toplevelCreatedEv')

  def popupCreated(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::popupCreated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#popupCreated
    """
    #  void QWaylandXdgSurface::popupCreated()
    self.uglySide.call('ritual_ZN18QWaylandXdgSurface12popupCreatedEv')

  def windowGeometryChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandXdgSurface::windowGeometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandxdgsurface.html#windowGeometryChanged
    """
    #  void QWaylandXdgSurface::windowGeometryChanged()
    self.uglySide.call(
        'ritual_ZN18QWaylandXdgSurface21windowGeometryChangedEv',
    )

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QWaylandXdgSurface::data()': the
    children QML declares inside the surface, which Qt's 'appendFunction',
    'countFunction', 'atFunction' and 'clearFunction' keep. Written by
    hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandxdgsurface.html#data

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this surface alive; see
      'QQmlListProperty'.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QWaylandXdgSurface::data()
    address = self.uglySide.call('ritual_ZN18QWaylandXdgSurface4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWaylandCompositor',
        'ritual_drop_QWaylandXdgSurface__QQmlListProperty_QObject')
