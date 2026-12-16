"""
QQmlWebChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written first by the dev tooling from the records of
#  QtWebChannelQuick/qqmlwebchannel.h, Qt 6.12.0, and kept by hand, whole,
#  since 2026-12-16: it is built on QWebChannel, of a package ClassGenerator
#  does not know this one to need. 'transports' is written by hand, on
#  2026-12-07, and 'registeredObjects', '_guardRegistered' and
#  'qmlAttachedProperties', on 2026-12-16. See bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from ..QtWebChannel import QWebChannel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QMetaObject, QObject, QVariant
  from ..QtQml import QQmlListProperty
  from . import QQmlWebChannelAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlWebChannel(QWebChannel):
  """
  The cute side of Qt's QQmlWebChannel: a plain Python object standing in
  front of one C++ QQmlWebChannel.

  It is built on the cute 'QWebChannel', as Qt's QQmlWebChannel is built on
  Qt's QWebChannel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlWebChannel that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'tr', 'registerObjects',
  'connectTo', 'disconnectFrom', 'transports', 'registeredObjects',
  'qmlAttachedProperties'. It can be made from Python, in 1 way; see
  '__init__'.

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

  What has no ritual
  ------------------

  3 of the 27 functions Qt declares: 1 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlWebChannel is created by 'QQmlWebChannel(...)' at once, as
    Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlWebChannel.
  - Qt tells when it has removed the C++ QQmlWebChannel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'transports' and 'registeredObjects' are written by hand: each gives a
    cute 'QQmlListProperty' of QObject, which reads as a sequence of Python
    and holds the channel alive; see 'QQmlListProperty'.
  - What stands behind 'WebChannel.id' of an object is given by
    'qmlAttachedPropertiesObject(QQmlWebChannel, obj)' of QtQml.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject)
  def qmlAttachedProperties(obj: QObject) -> QQmlWebChannelAttached:
    """
    Calls Qt's 'static QQmlWebChannelAttached
    *QQmlWebChannel::qmlAttachedProperties(QObject *obj)'. Written by hand
    on 2026-12-16.

    It makes another one at each call, and QML does not know it: an 'id' set
    there is not the one of the object. A program calls
    'qmlAttachedPropertiesObject(QQmlWebChannel, obj)' of QtQml, which gives
    the one QML uses.

    Parameters
    ----------

    obj : QObject
      Passed on as the address of its C++ object, which stays whose it is.

    Returns
    -------

    QQmlWebChannelAttached
      The new one, a child of 'obj', which goes together with it.
    """
    from . import QQmlWebChannelAttached
    return QQmlWebChannelAttached._cuteMadeFor(obj)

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlWebChannel'
  #  The package and the name of the class of its attached objects; see
  #  'qmlAttachedPropertiesObject' of QtQml. Written by hand on 2026-12-16.
  __attached_class__ = ('QtWebChannelQuick', 'QQmlWebChannelAttached')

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
    Calls Qt's 'QQmlWebChannel::QQmlWebChannel(QObject *parent)' at once: Qt
    watches the object from then on.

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
        self._addressOf(parent),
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
        self._addressOf(transport),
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
        self._addressOf(transport),
    )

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

  def registeredObjects(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject>
    QQmlWebChannel::registeredObjects()': the objects a web page reaches by
    the name 'WebChannel.id' gives each. Written by hand on 2026-12-16.

    An object gets its name first. One that has no attached object yet Qt
    does not take: it writes a warning and the list stays as it is.

      qmlAttachedPropertiesObject(QQmlWebChannel, page).setId('page')
      channel.registeredObjects().append(page)

    An object that has gone since stays in Qt's list, and 'None' is given in
    its place: Qt itself would read it, which ends the program. The web page
    is told that it went.

    Qt's own words:
    https://doc.qt.io/qt-6/qml-qtwebchannel-webchannel.html
    #registeredObjects-prop

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this channel alive; see
      'QQmlListProperty'. Its 'clear', 'replace' and 'removeLast' raise
      'RuntimeError' where one of its objects has gone.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QQmlWebChannel::registeredObjects()
    address = self.uglySide.call(
        'ritual_cute_qml_web_channel_registered_objects')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWebChannelQuick',
        'ritual_drop_QQmlWebChannel__QQmlListProperty_QObject',
        self._guardRegistered)

  def _guardRegistered(self, name: str, value: Any) -> None:
    """
    Refuses what Qt's 'registeredObjects' would end the program on: Qt's
    'clear', by which it replaces an object and takes the last one out as
    well, reads every object of the list, also one that has gone. Written by
    hand on 2026-12-16.

    Parameters
    ----------

    name : str
      The function of the list about to be called, as 'clear'.

    value : Any
      What it is given, or None.

    Raises
    ------

    RuntimeError
      An object of the list has gone.
    """
    if name == 'append':
      return
    if self.uglySide.call('ritual_cute_qml_web_channel_any_gone'):
      infoSpec = """An object in 'registeredObjects' has gone since it was
      put there, and Qt would read it in '%s'. Take the objects out with
      'clear' before they go."""
      raise RuntimeError(' '.join((infoSpec % name).split()))
