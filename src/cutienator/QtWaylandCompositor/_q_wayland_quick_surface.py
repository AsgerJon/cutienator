"""
QWaylandQuickSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandquicksurface.h, Qt 6.12.0. Changes made here
#  are lost, save 'data', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QWaylandSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QWaylandClient, QWaylandCompositor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandClient = WAIT['QWaylandClient']
  QWaylandCompositor = WAIT['QWaylandCompositor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQuickSurface(QWaylandSurface):
  """
  The cute side of Qt's QWaylandQuickSurface: a plain Python object standing
  in front of one C++ QWaylandQuickSurface.

  It is built on the cute 'QWaylandSurface', as Qt's QWaylandQuickSurface is
  built on Qt's QWaylandSurface, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQuickSurface that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'tr', 'd_func',
  'appendFunction', 'countFunction', 'atFunction', 'clearFunction',
  'useTextureAlpha', 'setUseTextureAlpha', 'useTextureAlphaChanged', 'data'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QWaylandQuickSurface that Python can read are attributes, 1 in all:
  'm_children'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQuickSurface::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWaylandQuickSurface::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandQuickSurfacePrivate *QWaylandQuickSurface::d_func()
    const': takes in Python what 'QWaylandQuickSurfacePrivate
    *QWaylandQuickSurface::d_func()' takes.
  - Qt's 'QWaylandQuickSurface::~QWaylandQuickSurface()': the destructor:
    Python never removes a C++ QWaylandQuickSurface.
  - Qt's
    'QWaylandQuickSurface::QWaylandQuickSurface(QWaylandQuickSurfacePrivate
    &dptr)': names 'QWaylandQuickSurfacePrivate', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQuickSurface is created at the first use, not by
    'QWaylandQuickSurface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQuickSurface.
  - Qt tells when it has removed the C++ QWaylandQuickSurface. Every call on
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
    Calls Qt's 'QString QWaylandQuickSurface::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandquicksurface.html#tr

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
    #  QString QWaylandQuickSurface::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN20QWaylandQuickSurface2trEPKcS1_i',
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
    QWaylandQuickSurface::appendFunction(QQmlListProperty<QObject> *list,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#appendFunction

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
    #  void QWaylandQuickSurface::appendFunction(QQmlListProperty<QObject>
    #      *list, QObject *object)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN20QWaylandQuickSurface14appendFunctionEP16QQmlListPropert'
        'yI7QObjectEPS1_',
        list, CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countFunction(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QWaylandQuickSurface::countFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#countFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QWaylandQuickSurface::countFunction(QQmlListProperty<QObject>
    #      *list)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN20QWaylandQuickSurface13countFunctionEP16QQmlListProperty'
        'I7QObjectE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atFunction(list: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QWaylandQuickSurface::atFunction(QQmlListProperty<QObject> *list,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#atFunction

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
    #  QObject *QWaylandQuickSurface::atFunction(QQmlListProperty<QObject>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN20QWaylandQuickSurface10atFunctionEP16QQmlListPropertyI7Q'
        'ObjectEx',
        list, index,
    )
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearFunction(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QWaylandQuickSurface::clearFunction(QQmlListProperty<QObject> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#clearFunction

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QWaylandQuickSurface::clearFunction(QQmlListProperty<QObject>
    #      *list)
    Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN20QWaylandQuickSurface13clearFunctionEP16QQmlListProperty'
        'I7QObjectE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQuickSurface'
  #  The signals Qt declares in QWaylandQuickSurface, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('useTextureAlphaChanged',)

  #  A C++ QWaylandQuickSurface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQuickSurface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandQuickSurface, each read and written by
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
    Reads Qt's data member 'QList<QObject *>
    QWaylandQuickSurface::m_children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QWaylandQuickSurface. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QWaylandQuickSurface::m_children
    address = self.uglySide.call(
        'ritual_get_20QWaylandQuickSurface10m_children',
    )
    return QList[QObject]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandQuickSurface::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQuickSurface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QWaylandQuickSurface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def useTextureAlpha(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQuickSurface::useTextureAlpha() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#useTextureAlpha
    """
    #  bool QWaylandQuickSurface::useTextureAlpha() const
    return self.uglySide.call(
        'ritual_ZNK20QWaylandQuickSurface15useTextureAlphaEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QWaylandQuickSurface::m_children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_children', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QWaylandQuickSurface::m_children
    self.uglySide.call(
        'ritual_set_20QWaylandQuickSurface10m_children',
        self._valueOf(value),
    )

  @overload(bool)
  def setUseTextureAlpha(self, useTextureAlpha: bool) -> None:
    """
    Calls Qt's 'void QWaylandQuickSurface::setUseTextureAlpha(bool
    useTextureAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#setUseTextureAlpha

    Parameters
    ----------

    useTextureAlpha : bool
      Passed on as it is.
    """
    #  void QWaylandQuickSurface::setUseTextureAlpha(bool useTextureAlpha)
    self.uglySide.call(
        'ritual_ZN20QWaylandQuickSurface18setUseTextureAlphaEb',
        useTextureAlpha,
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
    'QWaylandQuickSurface::QWaylandQuickSurface()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#QWaylandQuickSurface
    """
    #  QWaylandQuickSurface::QWaylandQuickSurface()
    self._noteCreation(QWaylandQuickSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN20QWaylandQuickSurfaceC1Ev',
    ))

  @overload(QWaylandCompositor, QWaylandClient, int, int)
  @overload(QWaylandCompositor, NoneType, int, int)
  @overload(NoneType, QWaylandClient, int, int)
  @overload(NoneType, NoneType, int, int)
  def __init__(
      self,
      compositor: Optional[QWaylandCompositor],
      client: Optional[QWaylandClient],
      id: int,
      version: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandQuickSurface::QWaylandQuickSurface(QWaylandCompositor
    *compositor, QWaylandClient *client, quint32 id, int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#QWaylandQuickSurface

    Parameters
    ----------

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    client : Optional[QWaylandClient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : int
      Passed on as it is.

    version : int
      Passed on as it is.
    """
    #  QWaylandQuickSurface::QWaylandQuickSurface(QWaylandCompositor
    #      *compositor, QWaylandClient *client, quint32 id, int version)
    self._noteCreation(QWaylandQuickSurface, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN20QWaylandQuickSurfaceC1EP18QWaylandCompositorP14QWayland'
        'Clientji',
        self._addressOf(compositor), self._addressOf(client), id, version,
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
    Calls Qt's 'QWaylandQuickSurfacePrivate *QWaylandQuickSurface::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandquicksurface.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWaylandQuickSurfacePrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QWaylandQuickSurfacePrivate *QWaylandQuickSurface::d_func()
    return self.uglySide.call('ritual_ZN20QWaylandQuickSurface6d_funcEv')

  def useTextureAlphaChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickSurface::useTextureAlphaChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquicksurface.html#useTextureAlphaChanged
    """
    #  void QWaylandQuickSurface::useTextureAlphaChanged()
    self.uglySide.call(
        'ritual_ZN20QWaylandQuickSurface22useTextureAlphaChangedEv',
    )

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QWaylandQuickSurface::data()': the
    children QML declares inside the surface, which Qt's 'appendFunction',
    'countFunction', 'atFunction' and 'clearFunction' keep. Written by
    hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandquicksurface.html#data

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this surface alive; see
      'QQmlListProperty'.
    """
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QWaylandQuickSurface::data()
    address = self.uglySide.call('ritual_ZN20QWaylandQuickSurface4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWaylandCompositor',
        'ritual_drop_QWaylandQuickSurface__QQmlListProperty_QObject')
