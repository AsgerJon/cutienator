"""
QWaylandQtShellSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made here
#  are lost, save 'data', '__doc__', written by hand on 2026-12-14, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QWaylandQtShell
  from ..QtCore import QByteArray, QMargins, QMetaObject, QObject, QPoint
  from ..QtCore import QRect, QSize
  from ..QtWaylandCompositor import QWaylandQuickShellIntegration
  from ..QtWaylandCompositor import QWaylandQuickShellSurfaceItem
  from ..QtWaylandCompositor import QWaylandResource, QWaylandSurface
  from ..QtWaylandCompositor import QWaylandSurfaceRole
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMargins = WAIT['QMargins']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QWaylandQtShell = WAIT['QWaylandQtShell']
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']
  QWaylandResource = WAIT['QWaylandResource']
  QWaylandSurface = WAIT['QWaylandSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQtShellSurface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandQtShellSurface: a plain Python object
  standing in front of one C++ QWaylandQtShellSurface.

  What exists
  -----------

  Every function of Qt's QWaylandQtShellSurface that has a ritual and that
  Python can call so far, 53 names in all: 'metaObject', 'tr',
  'appendFunction', 'countFunction', 'atFunction', 'clearFunction',
  'initialize', 'surface', 'interface', 'interfaceName', 'role',
  'fromResource', 'windowGeometry', 'setWindowPosition', 'windowPosition',
  'requestWindowGeometry', 'minimumSize', 'maximumSize', 'setFrameMargins',
  'frameMarginLeft', 'setFrameMarginLeft', 'frameMarginRight',
  'setFrameMarginRight', 'frameMarginTop', 'setFrameMarginTop',
  'frameMarginBottom', 'setFrameMarginBottom', 'positionAutomatic', 'active',
  'setActive', 'windowTitle', 'windowFlags', 'sendClose', 'windowState',
  'createIntegration', 'capabilities', 'setCapabilities', 'surfaceChanged',
  'windowFlagsChanged', 'windowStateChanged', 'windowGeometryChanged',
  'minimumSizeChanged', 'maximumSizeChanged', 'positionAutomaticChanged',
  'startMove', 'startResize', 'windowTitleChanged', 'frameMarginChanged',
  'raiseRequested', 'lowerRequested', 'activeChanged', 'capabilitiesChanged',
  'data'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtShellSurface::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWaylandQtShellSurface::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QObject> QWaylandQtShellSurface::data()': gives a
    type Python has no way to take yet.

  What has no ritual
  ------------------

  8 of the 65 functions Qt declares: 7 not a gap; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QWaylandQtShellSurface is created at the first use, not by
    'QWaylandQtShellSurface(...)': Python never removes it, and what its
    destructor undoes would last for good. Qt reads what it was handed as
    that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQtShellSurface.
  - Each name of Qt's QWaylandQtShellSurface that has no cute function yet,
    'setWindowState', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - 'data' is written by hand: it gives a cute 'QQmlListProperty' of
    QObject, which reads as a sequence of Python and holds the surface
    alive; see 'QQmlListProperty'.
  """

  #  The enums Qt writes inside QWaylandQtShellSurface, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CapabilityFlag(CuteFlags):
    """
    The flags enum 'QWaylandQtShellSurface::CapabilityFlag' of Qt, with the 2
    names Qt gives in it. Qt names the type of its combinations
    'QWaylandQtShellSurface::CapabilityFlags'.
    """

    InteractiveMove = 0x1
    InteractiveResize = 0x2

  CapabilityFlags = CapabilityFlag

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
    Calls Qt's 'QString QWaylandQtShellSurface::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#tr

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
    #  QString QWaylandQtShellSurface::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def appendFunction(list: Optional[int], object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellSurface::appendFunction(QQmlListProperty<QObject> *list,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#appendFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellSurface::appendFunction(QQmlListProperty<QObject>
    #      *list, QObject *object)
    Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface14appendFunctionEP16QQmlListPrope'
        'rtyI7QObjectEPS1_',
        list, CuteMixin._addressOf(object),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countFunction(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandQtShellSurface::countFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#countFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QWaylandQtShellSurface::countFunction(QQmlListProperty<QObject>
    #      *list)
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface13countFunctionEP16QQmlListProper'
        'tyI7QObjectE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atFunction(list: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QWaylandQtShellSurface::atFunction(QQmlListProperty<QObject> *list,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#atFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QWaylandQtShellSurface::atFunction(QQmlListProperty<QObject>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface10atFunctionEP16QQmlListPropertyI'
        '7QObjectEx',
        list, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearFunction(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellSurface::clearFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#clearFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QWaylandQtShellSurface::clearFunction(QQmlListProperty<QObject>
    #      *list)
    Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface13clearFunctionEP16QQmlListProper'
        'tyI7QObjectE',
        list,
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const wl_interface *QWaylandQtShellSurface::interface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const wl_interface *', as a number; None
      when Qt gave back no address.
    """
    #  const wl_interface *QWaylandQtShellSurface::interface()
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandQtShellSurface::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandQtShellSurface::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def role() -> Optional[QWaylandSurfaceRole]:
    """
    Calls Qt's 'QWaylandSurfaceRole *QWaylandQtShellSurface::role()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#role

    Returns
    -------

    Optional[QWaylandSurfaceRole]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurfaceRole *QWaylandQtShellSurface::role()
    address = Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface4roleEv',
    )
    from ..QtWaylandCompositor import QWaylandSurfaceRole
    return QWaylandSurfaceRole._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def fromResource(
      resource: Optional[int],
  ) -> Optional[QWaylandQtShellSurface]:
    """
    Calls Qt's 'QWaylandQtShellSurface
    *QWaylandQtShellSurface::fromResource(::wl_resource *resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#fromResource

    Parameters
    ----------

    resource : Optional[int]
      The address of a '::wl_resource', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[QWaylandQtShellSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQtShellSurface
    #      *QWaylandQtShellSurface::fromResource(::wl_resource *resource)
    address = Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurface12fromResourceEP11wl_resource',
        resource,
    )
    return QWaylandQtShellSurface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtShellSurface'
  #  The signals Qt declares in QWaylandQtShellSurface, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'surfaceChanged', 'windowFlagsChanged', 'windowStateChanged',
      'windowGeometryChanged', 'minimumSizeChanged', 'maximumSizeChanged',
      'positionAutomaticChanged', 'startMove', 'startResize',
      'windowTitleChanged', 'frameMarginChanged', 'raiseRequested',
      'lowerRequested', 'activeChanged', 'capabilitiesChanged',
  )

  #  A C++ QWaylandQtShellSurface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQtShellSurface'

  #  The functions Qt calls itself that QWaylandQtShellSurface is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'initialize': (
          'void QWaylandQtShellSurface::initialize()',
      ),
  }

  #  The functions Qt calls itself that QWaylandQtShellSurface is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createIntegration': (
          ('_ZN22QWaylandQtShellSurface17createIntegrationEP29QWaylandQuick'
           'ShellSurfaceItem',
           ('address', 'address',
            'QtWaylandCompositor:QWaylandQuickShellIntegration'),
           (
               ('address', 'address',
                'QtWaylandCompositor:QWaylandQuickShellSurfaceItem'),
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
    Calls Qt's 'const QMetaObject *QWaylandQtShellSurface::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtShellSurface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def surface(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandQtShellSurface::surface() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#surface

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurface *QWaylandQtShellSurface::surface() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface7surfaceEv',
    )
    from ..QtWaylandCompositor import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def windowGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QWaylandQtShellSurface::windowGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QWaylandQtShellSurface::windowGeometry() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface14windowGeometryEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def windowPosition(self) -> QPoint:
    """
    Calls Qt's 'QPoint QWaylandQtShellSurface::windowPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QWaylandQtShellSurface::windowPosition() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface14windowPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QWaylandQtShellSurface::minimumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWaylandQtShellSurface::minimumSize() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface11minimumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def maximumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QWaylandQtShellSurface::maximumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#maximumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWaylandQtShellSurface::maximumSize() const
    address = self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface11maximumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def frameMarginLeft(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellSurface::frameMarginLeft() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#frameMarginLeft
    """
    #  int QWaylandQtShellSurface::frameMarginLeft() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface15frameMarginLeftEv',
    )

  def frameMarginRight(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellSurface::frameMarginRight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#frameMarginRight
    """
    #  int QWaylandQtShellSurface::frameMarginRight() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface16frameMarginRightEv',
    )

  def frameMarginTop(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellSurface::frameMarginTop() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#frameMarginTop
    """
    #  int QWaylandQtShellSurface::frameMarginTop() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface14frameMarginTopEv',
    )

  def frameMarginBottom(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellSurface::frameMarginBottom() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#frameMarginBottom
    """
    #  int QWaylandQtShellSurface::frameMarginBottom() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface17frameMarginBottomEv',
    )

  def positionAutomatic(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQtShellSurface::positionAutomatic() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#positionAutomatic
    """
    #  bool QWaylandQtShellSurface::positionAutomatic() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface17positionAutomaticEv',
    )

  def active(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQtShellSurface::active() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#active
    """
    #  bool QWaylandQtShellSurface::active() const
    return self.uglySide.call('ritual_ZNK22QWaylandQtShellSurface6activeEv')

  def windowTitle(self) -> str:
    """
    Calls Qt's 'QString QWaylandQtShellSurface::windowTitle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowTitle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWaylandQtShellSurface::windowTitle() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface11windowTitleEv',
    )

  def windowFlags(self) -> int:
    """
    Calls Qt's 'uint QWaylandQtShellSurface::windowFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowFlags
    """
    #  uint QWaylandQtShellSurface::windowFlags() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface11windowFlagsEv',
    )

  def windowState(self) -> int:
    """
    Calls Qt's 'uint QWaylandQtShellSurface::windowState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowState
    """
    #  uint QWaylandQtShellSurface::windowState() const
    return self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface11windowStateEv',
    )

  def capabilities(self) -> CapabilityFlags:
    """
    Calls Qt's 'CapabilityFlags QWaylandQtShellSurface::capabilities()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#capabilities

    Returns
    -------

    CapabilityFlags
      The value standing for the combination Qt gave back.
    """
    #  CapabilityFlags QWaylandQtShellSurface::capabilities() const
    return QWaylandQtShellSurface.CapabilityFlags(self.uglySide.call(
        'ritual_ZNK22QWaylandQtShellSurface12capabilitiesEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPoint)
  def setWindowPosition(self, position: QPoint) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setWindowPosition(const QPoint
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setWindowPosition

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QWaylandQtShellSurface::setWindowPosition(const QPoint &position)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface17setWindowPositionERK6QPoint',
        self._valueOf(position),
    )

  @overload(QMargins)
  def setFrameMargins(self, margins: QMargins) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setFrameMargins(const QMargins
    &margins)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setFrameMargins

    Parameters
    ----------

    margins : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """
    #  void QWaylandQtShellSurface::setFrameMargins(const QMargins &margins)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface15setFrameMarginsERK8QMargins',
        self._valueOf(margins),
    )

  @overload(int)
  def setFrameMarginLeft(self, left: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setFrameMarginLeft(int left)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setFrameMarginLeft

    Parameters
    ----------

    left : int
      Passed on as it is.
    """
    #  void QWaylandQtShellSurface::setFrameMarginLeft(int left)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18setFrameMarginLeftEi', left,
    )

  @overload(int)
  def setFrameMarginRight(self, right: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setFrameMarginRight(int right)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setFrameMarginRight

    Parameters
    ----------

    right : int
      Passed on as it is.
    """
    #  void QWaylandQtShellSurface::setFrameMarginRight(int right)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface19setFrameMarginRightEi', right,
    )

  @overload(int)
  def setFrameMarginTop(self, top: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setFrameMarginTop(int top)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setFrameMarginTop

    Parameters
    ----------

    top : int
      Passed on as it is.
    """
    #  void QWaylandQtShellSurface::setFrameMarginTop(int top)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface17setFrameMarginTopEi', top,
    )

  @overload(int)
  def setFrameMarginBottom(self, bottom: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setFrameMarginBottom(int
    bottom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setFrameMarginBottom

    Parameters
    ----------

    bottom : int
      Passed on as it is.
    """
    #  void QWaylandQtShellSurface::setFrameMarginBottom(int bottom)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface20setFrameMarginBottomEi', bottom,
    )

  @overload(bool)
  def setActive(self, active: bool) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setActive(bool active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QWaylandQtShellSurface::setActive(bool active)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface9setActiveEb', active,
    )

  @overload(CapabilityFlags)
  def setCapabilities(self, capabilities: CapabilityFlags) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::setCapabilities(CapabilityFlags
    capabilities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#setCapabilities

    Parameters
    ----------

    capabilities : CapabilityFlags
      Passed on as its number.
    """
    #  void QWaylandQtShellSurface::setCapabilities(CapabilityFlags
    #      capabilities)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface15setCapabilitiesE6QFlagsINS_14Ca'
        'pabilityFlagEE',
        capabilities.value,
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
    'QWaylandQtShellSurface::QWaylandQtShellSurface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#QWaylandQtShellSurface
    """
    #  QWaylandQtShellSurface::QWaylandQtShellSurface()
    self._noteCreation(QWaylandQtShellSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurfaceC1Ev',
    ))

  @overload(QWaylandQtShell, QWaylandSurface, QWaylandResource)
  @overload(QWaylandQtShell, NoneType, QWaylandResource)
  @overload(NoneType, QWaylandSurface, QWaylandResource)
  @overload(NoneType, NoneType, QWaylandResource)
  def __init__(
      self,
      application: Optional[QWaylandQtShell],
      surface: Optional[QWaylandSurface],
      resource: QWaylandResource,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandQtShellSurface::QWaylandQtShellSurface(QWaylandQtShell
    *application, QWaylandSurface *surface, const QWaylandResource
    &resource)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#QWaylandQtShellSurface

    Parameters
    ----------

    application : Optional[QWaylandQtShell]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  QWaylandQtShellSurface::QWaylandQtShellSurface(QWaylandQtShell
    #      *application, QWaylandSurface *surface, const QWaylandResource
    #      &resource)
    self._noteCreation(QWaylandQtShellSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN22QWaylandQtShellSurfaceC1EP15QWaylandQtShellP15QWaylandS'
        'urfaceRK16QWaylandResource',
        self._addressOf(application), self._addressOf(surface),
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

  @overload(QWaylandQtShell, QWaylandSurface, QWaylandResource)
  @overload(QWaylandQtShell, NoneType, QWaylandResource)
  @overload(NoneType, QWaylandSurface, QWaylandResource)
  @overload(NoneType, NoneType, QWaylandResource)
  def initialize(
      self,
      qtShell: Optional[QWaylandQtShell],
      surface: Optional[QWaylandSurface],
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::initialize(QWaylandQtShell
    *qtShell, QWaylandSurface *surface, const QWaylandResource &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#initialize

    Parameters
    ----------

    qtShell : Optional[QWaylandQtShell]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  void QWaylandQtShellSurface::initialize(QWaylandQtShell *qtShell,
    #      QWaylandSurface *surface, const QWaylandResource &resource)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface10initializeEP15QWaylandQtShellP1'
        '5QWaylandSurfaceRK16QWaylandResource',
        self._addressOf(qtShell), self._addressOf(surface),
        self._valueOf(resource),
    )

  @overload(int, QRect)
  def requestWindowGeometry(
      self,
      windowState: int,
      windowGeometry: QRect,
  ) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::requestWindowGeometry(uint
    windowState, const QRect &windowGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#requestWindowGeometry

    Parameters
    ----------

    windowState : int
      Passed on as it is.

    windowGeometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWaylandQtShellSurface::requestWindowGeometry(uint windowState,
    #      const QRect &windowGeometry)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface21requestWindowGeometryEjRK5QRect',
        windowState, self._valueOf(windowGeometry),
    )

  def sendClose(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::sendClose()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#sendClose
    """
    #  void QWaylandQtShellSurface::sendClose()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface9sendCloseEv')

  @overload(QWaylandQuickShellSurfaceItem)
  @overload(NoneType)
  def createIntegration(
      self,
      item: Optional[QWaylandQuickShellSurfaceItem],
  ) -> Optional[QWaylandQuickShellIntegration]:
    """
    Calls Qt's 'QWaylandQuickShellIntegration
    *QWaylandQtShellSurface::createIntegration(QWaylandQuickShellSurfaceItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#createIntegration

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
    #  QWaylandQuickShellIntegration
    #      *QWaylandQtShellSurface::createIntegration(
    #      QWaylandQuickShellSurfaceItem *item)
    ritual = (
        'ritual_ZN22QWaylandQtShellSurface17createIntegrationEP29QWaylandQu'
        'ickShellSurfaceItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QWaylandQtShellSurface17createIntegrationEP29QWay'
          'landQuickShellSurfaceItem')
    address = self.uglySide.call(ritual, self._addressOf(item))
    from ..QtWaylandCompositor import QWaylandQuickShellIntegration
    return QWaylandQuickShellIntegration._cuteAt(address)

  def surfaceChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::surfaceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#surfaceChanged
    """
    #  void QWaylandQtShellSurface::surfaceChanged()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface14surfaceChangedEv')

  def windowFlagsChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::windowFlagsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowFlagsChanged
    """
    #  void QWaylandQtShellSurface::windowFlagsChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18windowFlagsChangedEv',
    )

  def windowStateChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::windowStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowStateChanged
    """
    #  void QWaylandQtShellSurface::windowStateChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18windowStateChangedEv',
    )

  def windowGeometryChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::windowGeometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowGeometryChanged
    """
    #  void QWaylandQtShellSurface::windowGeometryChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface21windowGeometryChangedEv',
    )

  def minimumSizeChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::minimumSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#minimumSizeChanged
    """
    #  void QWaylandQtShellSurface::minimumSizeChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18minimumSizeChangedEv',
    )

  def maximumSizeChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::maximumSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#maximumSizeChanged
    """
    #  void QWaylandQtShellSurface::maximumSizeChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18maximumSizeChangedEv',
    )

  def positionAutomaticChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::positionAutomaticChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html
    """
    #  void QWaylandQtShellSurface::positionAutomaticChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface24positionAutomaticChangedEv',
    )

  def startMove(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::startMove()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#startMove
    """
    #  void QWaylandQtShellSurface::startMove()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface9startMoveEv')

  @overload(Qt.Edges)
  def startResize(self, edges: Qt.Edges) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::startResize(Qt::Edges edges)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#startResize

    Parameters
    ----------

    edges : Qt.Edges
      Passed on as its number.
    """
    #  void QWaylandQtShellSurface::startResize(Qt::Edges edges)
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface11startResizeE6QFlagsIN2Qt4EdgeEE',
        edges.value,
    )

  def windowTitleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::windowTitleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#windowTitleChanged
    """
    #  void QWaylandQtShellSurface::windowTitleChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18windowTitleChangedEv',
    )

  def frameMarginChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::frameMarginChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#frameMarginChanged
    """
    #  void QWaylandQtShellSurface::frameMarginChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface18frameMarginChangedEv',
    )

  def raiseRequested(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::raiseRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#raiseRequested
    """
    #  void QWaylandQtShellSurface::raiseRequested()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface14raiseRequestedEv')

  def lowerRequested(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::lowerRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#lowerRequested
    """
    #  void QWaylandQtShellSurface::lowerRequested()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface14lowerRequestedEv')

  def activeChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::activeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#activeChanged
    """
    #  void QWaylandQtShellSurface::activeChanged()
    self.uglySide.call('ritual_ZN22QWaylandQtShellSurface13activeChangedEv')

  def capabilitiesChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellSurface::capabilitiesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellsurface.html#capabilitiesChanged
    """
    #  void QWaylandQtShellSurface::capabilitiesChanged()
    self.uglySide.call(
        'ritual_ZN22QWaylandQtShellSurface19capabilitiesChangedEv',
    )

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QWaylandQtShellSurface::data()':
    the children QML declares inside the surface, which Qt's
    'appendFunction', 'countFunction', 'atFunction' and 'clearFunction' keep.
    Written by hand on 2026-12-14, as that of QWaylandXdgSurface, on rituals
    the ritual file had all along: until then a stub.

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this surface alive; see
      'QQmlListProperty'.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QWaylandQtShellSurface::data()
    address = self.uglySide.call('ritual_ZN22QWaylandQtShellSurface4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWaylandCompositorQtShell',
        'ritual_drop_QWaylandQtShellSurface__QQmlListProperty_QObject')

  @staticmethod
  def setWindowState(*__, **_) -> Never:
    """
    Qt's 'void QWaylandQtShellSurface::setWindowState(uint windowState)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWaylandQtShellSurface.setWindowState' has no cute function yet. "
        "Qt's 'void QWaylandQtShellSurface::setWindowState(uint "
        "windowState)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
