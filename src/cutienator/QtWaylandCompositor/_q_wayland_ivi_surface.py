"""
QWaylandIviSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandivisurface.h, Qt 6.12.0. Changes made here are
#  lost, save 'data', written by hand on 2026-12-07, and '__init__',
#  'initialize', 'createIntegration', written by hand on 2026-12-23, and the
#  base class, what stands on it and 'findIn', by hand on 2026-12-26 (the
#  ledger's P339), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QWaylandShellSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QSize
  from . import QWaylandIviApplication, QWaylandObject
  from . import QWaylandQuickShellIntegration
  from . import QWaylandQuickShellSurfaceItem, QWaylandResource
  from . import QWaylandSurface, QWaylandSurfaceRole
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']
  QWaylandIviApplication = WAIT['QWaylandIviApplication']
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']
  QWaylandResource = WAIT['QWaylandResource']
  QWaylandSurface = WAIT['QWaylandSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandIviSurface(QWaylandShellSurface):
  """
  The cute side of Qt's QWaylandIviSurface: a plain Python object standing in
  front of one C++ QWaylandIviSurface.

  It is built on the cute 'QWaylandShellSurface', as Qt's QWaylandIviSurface
  is built on Qt's QWaylandShellSurface, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandIviSurface that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'tr', 'appendFunction',
  'countFunction', 'atFunction', 'clearFunction', 'initialize', 'surface',
  'iviId', 'interface', 'interfaceName', 'role', 'fromResource',
  'sendConfigure', 'createIntegration', 'surfaceChanged', 'iviIdChanged',
  'data'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandIviSurface::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandIviSurface::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandIviSurface is created by 'QWaylandIviSurface(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandIviSurface.
  - Qt tells when it has removed the C++ QWaylandIviSurface. Every call on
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
    Calls Qt's 'QString QWaylandIviSurface::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#tr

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
    #  QString QWaylandIviSurface::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandIviSurface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  def appendFunction(list: int, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QWaylandIviSurface::appendFunction(QQmlListProperty<QObject> *list,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#appendFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandIviSurface::appendFunction(QQmlListProperty<QObject>
    #      *list, QObject *object)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface14appendFunctionEP16QQmlListPropertyI'
        '7QObjectEPS1_',
        CuteMixin._anAddress(list, True), CuteMixin._addressOf(object),
    )

  @staticmethod
  @overload(int)
  def countFunction(list: int) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandIviSurface::countFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#countFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.
    """
    #  qsizetype QWaylandIviSurface::countFunction(QQmlListProperty<QObject>
    #      *list)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface13countFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        CuteMixin._anAddress(list, True),
    )

  @staticmethod
  @overload(int, int)
  def atFunction(list: int, index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QWaylandIviSurface::atFunction(QQmlListProperty<QObject> *list,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#atFunction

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
    #  QObject *QWaylandIviSurface::atFunction(QQmlListProperty<QObject>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface10atFunctionEP16QQmlListPropertyI7QOb'
        'jectEx',
        CuteMixin._anAddress(list, True), index,
    )
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  def clearFunction(list: int) -> None:
    """
    Calls Qt's 'void
    QWaylandIviSurface::clearFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#clearFunction

    Parameters
    ----------

    list : int
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is.
    """
    #  void QWaylandIviSurface::clearFunction(QQmlListProperty<QObject>
    #      *list)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface13clearFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        CuteMixin._anAddress(list, True),
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandIviSurface::interface()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandIviSurface::interface()
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandIviSurface9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandIviSurface::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandIviSurface::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandIviSurface]:
    """
    Gives the QWaylandIviSurface among the extensions of 'container', or None
    where it has none. Written by hand on 2026-12-26, as the 'findIn' of the
    class template Qt's QWaylandIviSurface is built on (the ledger's P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandIviSurface._findIn(container)

  @staticmethod
  def role() -> Optional[QWaylandSurfaceRole]:
    """
    Calls Qt's 'QWaylandSurfaceRole *QWaylandIviSurface::role()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#role

    Returns
    -------

    Optional[QWaylandSurfaceRole]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurfaceRole *QWaylandIviSurface::role()
    address = Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandIviSurface4roleEv',
    )
    from . import QWaylandSurfaceRole
    return QWaylandSurfaceRole._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def fromResource(resource: Optional[int]) -> Optional[QWaylandIviSurface]:
    """
    Calls Qt's 'QWaylandIviSurface
    *QWaylandIviSurface::fromResource(::wl_resource *resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#fromResource

    Parameters
    ----------

    resource : Optional[int]
      The address of a '::wl_resource', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[QWaylandIviSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandIviSurface *QWaylandIviSurface::fromResource(::wl_resource
    #      *resource)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface12fromResourceEP11wl_resource',
        CuteMixin._anAddress(resource),
    )
    return QWaylandIviSurface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandIviSurface'
  #  The signals Qt declares in QWaylandIviSurface, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('surfaceChanged', 'iviIdChanged')

  #  A C++ QWaylandIviSurface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandIviSurface'

  #  A function Qt calls itself and that cannot be handed to Python: Qt
  #  declares it private here. A class of a program that writes it anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'initialize': (
          'void QWaylandIviSurface::initialize()',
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
    QWaylandIviSurface is built on writes it (the ledger's P339).
    """
    return QWaylandIviSurface.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandIviSurface::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandIviSurface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QWaylandIviSurface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def surface(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandIviSurface::surface() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#surface

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurface *QWaylandIviSurface::surface() const
    address = self.uglySide.call('ritual_ZNK18QWaylandIviSurface7surfaceEv')
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def iviId(self) -> int:
    """
    Calls Qt's 'uint QWaylandIviSurface::iviId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#iviId
    """
    #  uint QWaylandIviSurface::iviId() const
    return self.uglySide.call('ritual_ZNK18QWaylandIviSurface5iviIdEv')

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
    Calls Qt's 'QWaylandIviSurface::QWaylandIviSurface()' at once: Qt watches
    the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#QWaylandIviSurface
    """
    #  QWaylandIviSurface::QWaylandIviSurface()
    self._noteCreation(QWaylandIviSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandIviSurfaceC1Ev',
    ))

  @overload(QWaylandIviApplication, QWaylandSurface, int, QWaylandResource)
  def __init__(
      self,
      application: QWaylandIviApplication,
      surface: QWaylandSurface,
      iviId: int,
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'QWaylandIviSurface::QWaylandIviSurface(QWaylandIviApplication
    *application, QWaylandSurface *surface, uint iviId, const
    QWaylandResource &resource)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#QWaylandIviSurface

    Parameters
    ----------

    application : QWaylandIviApplication
      Passed on as the address of its C++ object.

    surface : QWaylandSurface
      Passed on as the address of its C++ object.

    iviId : int
      Passed on as it is.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  QWaylandIviSurface::QWaylandIviSurface(QWaylandIviApplication
    #      *application, QWaylandSurface *surface, uint iviId, const
    #      QWaylandResource &resource)
    resource._needResource()
    self._noteCreation(QWaylandIviSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurfaceC1EP22QWaylandIviApplicationP15QWayla'
        'ndSurfacejRK16QWaylandResource',
        self._addressOf(application), self._addressOf(surface), iviId,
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

  @overload(QWaylandIviApplication, QWaylandSurface, int, QWaylandResource)
  def initialize(
      self,
      iviApplication: QWaylandIviApplication,
      surface: QWaylandSurface,
      iviId: int,
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'void QWaylandIviSurface::initialize(QWaylandIviApplication
    *iviApplication, QWaylandSurface *surface, uint iviId, const
    QWaylandResource &resource)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#initialize

    Parameters
    ----------

    iviApplication : QWaylandIviApplication
      Passed on as the address of its C++ object.

    surface : QWaylandSurface
      Passed on as the address of its C++ object.

    iviId : int
      Passed on as it is.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  void QWaylandIviSurface::initialize(QWaylandIviApplication
    #      *iviApplication, QWaylandSurface *surface, uint iviId, const
    #      QWaylandResource &resource)
    resource._needResource()
    self.uglySide.call(
        'ritual_ZN18QWaylandIviSurface10initializeEP22QWaylandIviApplicatio'
        'nP15QWaylandSurfacejRK16QWaylandResource',
        self._addressOf(iviApplication), self._addressOf(surface), iviId,
        self._valueOf(resource),
    )

  @overload()
  def initialize(self) -> None:
    """
    Calls Qt's 'void QWaylandIviSurface::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#initialize
    """
    #  void QWaylandIviSurface::initialize()
    self.uglySide.call('ritual_ZN18QWaylandIviSurface10initializeEv')

  @overload(QSize)
  def sendConfigure(self, size: QSize) -> None:
    """
    Calls Qt's 'void QWaylandIviSurface::sendConfigure(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#sendConfigure

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QWaylandIviSurface::sendConfigure(const QSize &size)
    self.uglySide.call(
        'ritual_ZN18QWaylandIviSurface13sendConfigureERK5QSize',
        self._valueOf(size),
    )

  @overload(QWaylandQuickShellSurfaceItem)
  @overload(NoneType)
  def createIntegration(
      self,
      item: Optional[QWaylandQuickShellSurfaceItem],
  ) -> Optional[QWaylandQuickShellIntegration]:
    """
    Calls Qt's 'QWaylandQuickShellIntegration
    *QWaylandIviSurface::createIntegration(QWaylandQuickShellSurfaceItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#createIntegration

    Parameters
    ----------

    item : Optional[QWaylandQuickShellSurfaceItem]
      Passed on as the address of its C++ object. None is refused.

    Returns
    -------

    Optional[QWaylandQuickShellIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    ValueError
      'item' has another shell surface, or none, or is None: Qt takes the
      surface from there.
    """
    #  QWaylandQuickShellIntegration *QWaylandIviSurface::createIntegration(
    #      QWaylandQuickShellSurfaceItem *item)
    shown = None if item is None else item.shellSurface()
    if not isinstance(shown, QWaylandIviSurface):
      info = """The item has no shell surface of this class: Qt calls this
        itself, when 'setShellSurface' gives it one"""
      raise ValueError(' '.join(info.split()))
    ritual = (
        'ritual_ZN18QWaylandIviSurface17createIntegrationEP29QWaylandQuickS'
        'hellSurfaceItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QWaylandIviSurface17createIntegrationEP29QWayland'
          'QuickShellSurfaceItem')
    address = self.uglySide.call(ritual, self._addressOf(item))
    from . import QWaylandQuickShellIntegration
    return QWaylandQuickShellIntegration._cuteAt(address)

  def surfaceChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandIviSurface::surfaceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#surfaceChanged
    """
    #  void QWaylandIviSurface::surfaceChanged()
    self.uglySide.call('ritual_ZN18QWaylandIviSurface14surfaceChangedEv')

  def iviIdChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandIviSurface::iviIdChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#iviIdChanged
    """
    #  void QWaylandIviSurface::iviIdChanged()
    self.uglySide.call('ritual_ZN18QWaylandIviSurface12iviIdChangedEv')

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QWaylandIviSurface::data()': the
    children QML declares inside the surface, which Qt's 'appendFunction',
    'countFunction', 'atFunction' and 'clearFunction' keep. Written by
    hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#data

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this surface alive; see
      'QQmlListProperty'.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QWaylandIviSurface::data()
    address = self.uglySide.call('ritual_ZN18QWaylandIviSurface4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWaylandCompositor',
        'ritual_drop_QWaylandIviSurface__QQmlListProperty_QObject')
