"""
QQmlWebChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebChannelQuick/qqmlwebchannel.h, Qt 6.12.0. Changes made here are lost,
#  save 'transports', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlWebChannelAttached
  from ..QtCore import QMetaObject, QObject, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlWebChannel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlWebChannel: a plain Python object standing in
  front of one C++ QQmlWebChannel.

  What exists
  -----------

  Every function of Qt's QQmlWebChannel that has a ritual and that Python can
  call so far, 16 names in all: 'metaObject', 'tr', 'registerObjects',
  'qmlAttachedProperties', 'connectTo', 'disconnectFrom', 'd_func',
  'registeredObjects_append', 'registeredObjects_count',
  'registeredObjects_at', 'registeredObjects_clear', 'transports_append',
  'transports_count', 'transports_at', 'transports_clear', 'transports'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlWebChannel::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQmlWebChannel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQmlWebChannel::qt_qmlMarker_attached()': one of Qt's own
    inner workings.
  - Qt's 'QQmlWebChannel::~QQmlWebChannel()': the destructor: Python never
    removes a C++ QQmlWebChannel.
  - Qt's 'QQmlListProperty<QObject> QQmlWebChannel::registeredObjects()':
    gives a type Python has no way to take yet.
  - Qt's 'const QQmlWebChannelPrivate *QQmlWebChannel::d_func() const': takes
    in Python what 'QQmlWebChannelPrivate *QQmlWebChannel::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 27 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlWebChannel is created at the first use, not by
    'QQmlWebChannel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlWebChannel.
  - Qt tells when it has removed the C++ QQmlWebChannel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'transports' is written by hand: it gives a cute 'QQmlListProperty' of
    QObject, which reads as a sequence of Python and holds the channel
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
    Calls Qt's 'QString QQmlWebChannel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#tr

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
    #  QString QQmlWebChannel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebChannelQuick', 'ritual_ZN14QQmlWebChannel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def qmlAttachedProperties(
      obj: Optional[QObject],
  ) -> Optional[QQmlWebChannelAttached]:
    """
    Calls Qt's 'QQmlWebChannelAttached
    *QQmlWebChannel::qmlAttachedProperties(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#qmlAttachedProperties

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlWebChannelAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlWebChannelAttached *QQmlWebChannel::qmlAttachedProperties(QObject
    #      *obj)
    address = Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel21qmlAttachedPropertiesEP7QObject',
        CuteMixin._addressOf(obj, 'QObject'),
    )
    from . import QQmlWebChannelAttached
    return QQmlWebChannelAttached._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def registeredObjects_append(
      prop: Optional[int],
      item: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlWebChannel::registeredObjects_append(QQmlListProperty<QObject> *prop,
    QObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#registeredObjects_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQmlWebChannel::registeredObjects_append(QQmlListProperty<QObject>
    #      *prop, QObject *item)
    Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel24registeredObjects_appendEP16QQmlListPro'
        'pertyI7QObjectEPS1_',
        prop, CuteMixin._addressOf(item, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def registeredObjects_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQmlWebChannel::registeredObjects_count(QQmlListProperty<QObject>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#registeredObjects_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQmlWebChannel::registeredObjects_count(QQmlListProperty<QObject>
    #      *prop)
    return Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel23registeredObjects_countEP16QQmlListProp'
        'ertyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def registeredObjects_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQmlWebChannel::registeredObjects_at(QQmlListProperty<QObject> *prop,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#registeredObjects_at

    Parameters
    ----------

    prop : Optional[int]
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
    #  QObject
    #      *QQmlWebChannel::registeredObjects_at(QQmlListProperty<QObject>
    #      *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel20registeredObjects_atEP16QQmlListPropert'
        'yI7QObjectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def registeredObjects_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQmlWebChannel::registeredObjects_clear(QQmlListProperty<QObject>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#registeredObjects_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQmlWebChannel::registeredObjects_clear(QQmlListProperty<QObject>
    #      *prop)
    Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel23registeredObjects_clearEP16QQmlListProp'
        'ertyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def transports_append(
      prop: Optional[int],
      item: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlWebChannel::transports_append(QQmlListProperty<QObject> *prop,
    QObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#transports_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlWebChannel::transports_append(QQmlListProperty<QObject>
    #      *prop, QObject *item)
    Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel17transports_appendEP16QQmlListPropertyI7'
        'QObjectEPS1_',
        prop, CuteMixin._addressOf(item, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def transports_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQmlWebChannel::transports_count(QQmlListProperty<QObject> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#transports_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQmlWebChannel::transports_count(QQmlListProperty<QObject>
    #      *prop)
    return Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel16transports_countEP16QQmlListPropertyI7Q'
        'ObjectE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def transports_at(prop: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQmlWebChannel::transports_at(QQmlListProperty<QObject> *prop, qsizetype
    index)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#transports_at

    Parameters
    ----------

    prop : Optional[int]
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
    #  QObject *QQmlWebChannel::transports_at(QQmlListProperty<QObject>
    #      *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel13transports_atEP16QQmlListPropertyI7QObj'
        'ectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def transports_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQmlWebChannel::transports_clear(QQmlListProperty<QObject> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#transports_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQmlWebChannel::transports_clear(QQmlListProperty<QObject> *prop)
    Rituals.callFrom(
        'QtWebChannelQuick',
        'ritual_ZN14QQmlWebChannel16transports_clearEP16QQmlListPropertyI7Q'
        'ObjectE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlWebChannel'

  #  A C++ QQmlWebChannel Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlWebChannel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlWebChannel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlWebChannel::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QQmlWebChannel10metaObjectEv')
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQmlWebChannel::QQmlWebChannel(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#QQmlWebChannel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlWebChannel::QQmlWebChannel(QObject *parent)
    self._noteCreation(QQmlWebChannel, lambda: Rituals.callFrom(
        'QtWebChannelQuick', 'ritual_ZN14QQmlWebChannelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QMap[str, QVariant])
  def registerObjects(self, objects: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QQmlWebChannel::registerObjects(const QVariantMap
    &objects)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlwebchannel.html#registerObjects

    Parameters
    ----------

    objects : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QQmlWebChannel::registerObjects(const QVariantMap &objects)
    self.uglySide.call(
        'ritual_ZN14QQmlWebChannel15registerObjectsERK4QMapI7QString8QVaria'
        'ntE',
        self._valueOf(objects),
    )

  @overload(QObject)
  @overload(NoneType)
  def connectTo(self, transport: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlWebChannel::connectTo(QObject *transport)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#connectTo

    Parameters
    ----------

    transport : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlWebChannel::connectTo(QObject *transport)
    self.uglySide.call(
        'ritual_ZN14QQmlWebChannel9connectToEP7QObject',
        self._addressOf(transport, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def disconnectFrom(self, transport: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlWebChannel::disconnectFrom(QObject *transport)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#disconnectFrom

    Parameters
    ----------

    transport : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlWebChannel::disconnectFrom(QObject *transport)
    self.uglySide.call(
        'ritual_ZN14QQmlWebChannel14disconnectFromEP7QObject',
        self._addressOf(transport, 'QObject'),
    )

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQmlWebChannelPrivate *QQmlWebChannel::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQmlWebChannelPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QQmlWebChannelPrivate *QQmlWebChannel::d_func()
    return self.uglySide.call('ritual_ZN14QQmlWebChannel6d_funcEv')

  def transports(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QQmlWebChannel::transports()':
    the transports the channel is connected to, which Qt's
    'transports_append', 'transports_count', 'transports_at' and
    'transports_clear' keep. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qqmlwebchannel.html#transports

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this channel alive; see
      'QQmlListProperty'.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QQmlWebChannel::transports()
    address = self.uglySide.call('ritual_ZN14QQmlWebChannel10transportsEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWebChannelQuick',
        'ritual_drop_QQmlWebChannel__QQmlListProperty_QObject')
