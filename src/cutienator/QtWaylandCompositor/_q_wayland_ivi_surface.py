"""
QWaylandIviSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandivisurface.h, Qt 6.12.0. Changes made here are
#  lost, save 'data', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QObject, QSize
  from . import QWaylandIviApplication, QWaylandQuickShellIntegration
  from . import QWaylandQuickShellSurfaceItem, QWaylandResource
  from . import QWaylandSurface, QWaylandSurfaceRole
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QSize = WAIT['QSize']
  QWaylandIviApplication = WAIT['QWaylandIviApplication']
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']
  QWaylandResource = WAIT['QWaylandResource']
  QWaylandSurface = WAIT['QWaylandSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandIviSurface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandIviSurface: a plain Python object standing in
  front of one C++ QWaylandIviSurface.

  What exists
  -----------

  Every function of Qt's QWaylandIviSurface that has a ritual and that Python
  can call so far, 19 names in all: 'metaObject', 'tr', 'd_func',
  'appendFunction', 'countFunction', 'atFunction', 'clearFunction',
  'initialize', 'surface', 'iviId', 'interface', 'interfaceName', 'role',
  'fromResource', 'sendConfigure', 'createIntegration', 'surfaceChanged',
  'iviIdChanged', 'data'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QWaylandIviSurface that Python can
  read are attributes, 1 in all: 'm_children'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandIviSurface::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandIviSurface::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandIviSurfacePrivate *QWaylandIviSurface::d_func()
    const': takes in Python what 'QWaylandIviSurfacePrivate
    *QWaylandIviSurface::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandIviSurface is created at the first use, not by
    'QWaylandIviSurface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandIviSurface.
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
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def appendFunction(list: Optional[int], object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QWaylandIviSurface::appendFunction(QQmlListProperty<QObject> *list,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#appendFunction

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
    #  void QWaylandIviSurface::appendFunction(QQmlListProperty<QObject>
    #      *list, QObject *object)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface14appendFunctionEP16QQmlListPropertyI'
        '7QObjectEPS1_',
        list, CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countFunction(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandIviSurface::countFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#countFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QWaylandIviSurface::countFunction(QQmlListProperty<QObject>
    #      *list)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface13countFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atFunction(list: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QWaylandIviSurface::atFunction(QQmlListProperty<QObject> *list,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#atFunction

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
    #  QObject *QWaylandIviSurface::atFunction(QQmlListProperty<QObject>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface10atFunctionEP16QQmlListPropertyI7QOb'
        'jectEx',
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
    QWaylandIviSurface::clearFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#clearFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QWaylandIviSurface::clearFunction(QQmlListProperty<QObject>
    #      *list)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN18QWaylandIviSurface13clearFunctionEP16QQmlListPropertyI7'
        'QObjectE',
        list,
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
        resource,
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

  #  The functions Qt calls itself that QWaylandIviSurface is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createIntegration': (
          ('_ZN18QWaylandIviSurface17createIntegrationEP29QWaylandQuickShel'
           'lSurfaceItem',
           ('address', 'address',
            'QtWaylandCompositor:QWaylandQuickShellIntegration'),
           (
               ('address', 'address',
                'QtWaylandCompositor:QWaylandQuickShellSurfaceItem'),
           )),
      ),
      'initialize': (
          ('_ZN18QWaylandIviSurface10initializeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandIviSurface, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_children = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *> QWaylandIviSurface::m_children'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandIviSurface. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QObject *> QWaylandIviSurface::m_children
    address = self.uglySide.call(
        'ritual_get_18QWaylandIviSurface10m_children',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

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

  @m_children.SET
  def _setM_children(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QWaylandIviSurface::m_children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_children', value, QList[QObject])
    #  writes the data member QList<QObject *> QWaylandIviSurface::m_children
    self.uglySide.call(
        'ritual_set_18QWaylandIviSurface10m_children', self._valueOf(value),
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
    'QWaylandIviSurface::QWaylandIviSurface()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#QWaylandIviSurface
    """
    #  QWaylandIviSurface::QWaylandIviSurface()
    self._noteCreation(QWaylandIviSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN18QWaylandIviSurfaceC1Ev',
    ))

  @overload(QWaylandIviApplication, QWaylandSurface, int, QWaylandResource)
  @overload(QWaylandIviApplication, NoneType, int, QWaylandResource)
  @overload(NoneType, QWaylandSurface, int, QWaylandResource)
  @overload(NoneType, NoneType, int, QWaylandResource)
  def __init__(
      self,
      application: Optional[QWaylandIviApplication],
      surface: Optional[QWaylandSurface],
      iviId: int,
      resource: QWaylandResource,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandIviSurface::QWaylandIviSurface(QWaylandIviApplication
    *application, QWaylandSurface *surface, uint iviId, const
    QWaylandResource &resource)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandivisurface.html#QWaylandIviSurface

    Parameters
    ----------

    application : Optional[QWaylandIviApplication]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    iviId : int
      Passed on as it is.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  QWaylandIviSurface::QWaylandIviSurface(QWaylandIviApplication
    #      *application, QWaylandSurface *surface, uint iviId, const
    #      QWaylandResource &resource)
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QWaylandIviSurfacePrivate *QWaylandIviSurface::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandivisurface.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWaylandIviSurfacePrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QWaylandIviSurfacePrivate *QWaylandIviSurface::d_func()
    return self.uglySide.call('ritual_ZN18QWaylandIviSurface6d_funcEv')

  @overload(QWaylandIviApplication, QWaylandSurface, int, QWaylandResource)
  @overload(QWaylandIviApplication, NoneType, int, QWaylandResource)
  @overload(NoneType, QWaylandSurface, int, QWaylandResource)
  @overload(NoneType, NoneType, int, QWaylandResource)
  def initialize(
      self,
      iviApplication: Optional[QWaylandIviApplication],
      surface: Optional[QWaylandSurface],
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

    iviApplication : Optional[QWaylandIviApplication]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    iviId : int
      Passed on as it is.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  void QWaylandIviSurface::initialize(QWaylandIviApplication
    #      *iviApplication, QWaylandSurface *surface, uint iviId, const
    #      QWaylandResource &resource)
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
    ritual = 'ritual_ZN18QWaylandIviSurface10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QWaylandIviSurface10initializeEv'
    self.uglySide.call(ritual)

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
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickShellIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellIntegration *QWaylandIviSurface::createIntegration(
    #      QWaylandQuickShellSurfaceItem *item)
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
