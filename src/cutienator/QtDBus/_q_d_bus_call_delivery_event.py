"""
QDBusCallDeliveryEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusintegrator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusCallDeliveryEvent to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QAbstractMetaCallEvent, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusCallDeliveryEvent(QAbstractMetaCallEvent):
  """
  The cute side of Qt's QDBusCallDeliveryEvent: a plain Python object
  standing in front of one C++ QDBusCallDeliveryEvent.

  It is built on the cute 'QAbstractMetaCallEvent', as Qt's
  QDBusCallDeliveryEvent is built on Qt's QAbstractMetaCallEvent, and has
  everything that class has.

  C++ hands a QDBusCallDeliveryEvent around as a copy, so every C++
  QDBusCallDeliveryEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusCallDeliveryEvent that has a ritual and that
  Python can call so far, 1 name in all: 'placeMetaCall'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QDBusCallDeliveryEvent that Python can read
  are attributes, 4 in all: 'connection', 'message', 'metaTypes', 'id'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusCallDeliveryEvent::~QDBusCallDeliveryEvent()': the destructor:
    Python removes its C++ QDBusCallDeliveryEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 leans on 'QDBusConnectionPrivate.

  What to expect
  --------------

  - The C++ QDBusCallDeliveryEvent is created at the first use, not by
    'QDBusCallDeliveryEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusCallDeliveryEvent back gives a copy the ritual
    made for Python, in a new cute QDBusCallDeliveryEvent.
  - Each name of Qt's QDBusCallDeliveryEvent that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusCallDeliveryEvent'

  #  Qt's '~QDBusCallDeliveryEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QDBusCallDeliveryEvent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QDBusCallDeliveryEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusCallDeliveryEvent, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  connection = Field()
  message = Field()
  metaTypes = Field()
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @connection.GET
  def _getConnection(self) -> QDBusConnection:
    """
    Reads Qt's data member 'QDBusConnection
    QDBusCallDeliveryEvent::connection' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDBusCallDeliveryEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QDBusConnection
    #      QDBusCallDeliveryEvent::connection
    address = self.uglySide.call(
        'ritual_get_22QDBusCallDeliveryEvent10connection',
    )
    from . import QDBusConnection
    return QDBusConnection._cuteInside(address, self)

  @message.GET
  def _getMessage(self) -> QDBusMessage:
    """
    Reads Qt's data member 'QDBusMessage QDBusCallDeliveryEvent::message' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusCallDeliveryEvent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDBusMessage QDBusCallDeliveryEvent::message
    address = self.uglySide.call(
        'ritual_get_22QDBusCallDeliveryEvent7message',
    )
    from . import QDBusMessage
    return QDBusMessage._cuteInside(address, self)

  @metaTypes.GET
  def _getMetaTypes(self) -> QList[QMetaType]:
    """
    Reads Qt's data member 'QList<QMetaType>
    QDBusCallDeliveryEvent::metaTypes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDBusCallDeliveryEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMetaType>
    #      QDBusCallDeliveryEvent::metaTypes
    address = self.uglySide.call(
        'ritual_get_22QDBusCallDeliveryEvent9metaTypes',
    )
    from ..QtCore import QMetaType
    return QList[QMetaType]._cuteInside(address, self)

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QDBusCallDeliveryEvent::id'.
    """
    #  reads the data member int QDBusCallDeliveryEvent::id
    return self.uglySide.call('ritual_get_22QDBusCallDeliveryEvent2id')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @connection.SET
  def _setConnection(self, value: QDBusConnection) -> None:
    """
    Writes Qt's data member 'QDBusConnection
    QDBusCallDeliveryEvent::connection'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDBusConnection
    if not isinstance(value, QDBusConnection):
      raise TypeException('connection', value, QDBusConnection)
    #  writes the data member QDBusConnection
    #      QDBusCallDeliveryEvent::connection
    self.uglySide.call(
        'ritual_set_22QDBusCallDeliveryEvent10connection',
        self._valueOf(value),
    )

  @message.SET
  def _setMessage(self, value: QDBusMessage) -> None:
    """
    Writes Qt's data member 'QDBusMessage QDBusCallDeliveryEvent::message'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDBusMessage
    if not isinstance(value, QDBusMessage):
      raise TypeException('message', value, QDBusMessage)
    #  writes the data member QDBusMessage QDBusCallDeliveryEvent::message
    self.uglySide.call(
        'ritual_set_22QDBusCallDeliveryEvent7message', self._valueOf(value),
    )

  @metaTypes.SET
  def _setMetaTypes(self, value: QList[QMetaType]) -> None:
    """
    Writes Qt's data member 'QList<QMetaType>
    QDBusCallDeliveryEvent::metaTypes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if isinstance(value, (list, tuple)):
      value = QList[QMetaType](value)
    if not isinstance(value, QList[QMetaType]):
      raise TypeException('metaTypes', value, QList[QMetaType])
    #  writes the data member QList<QMetaType>
    #      QDBusCallDeliveryEvent::metaTypes
    self.uglySide.call(
        'ritual_set_22QDBusCallDeliveryEvent9metaTypes',
        self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusCallDeliveryEvent::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QDBusCallDeliveryEvent::id
    self.uglySide.call('ritual_set_22QDBusCallDeliveryEvent2id', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QDBusCallDeliveryEvent::QDBusCallDeliveryEvent(const
      QDBusConnection &c, int id, QObject *sender, const QDBusMessage &msg,
      const QList<QMetaType> &types)': leans on
      'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage const&,
      QList<QMetaType> const&, int)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    - Qt's 'QDBusCallDeliveryEvent::QDBusCallDeliveryEvent(const
      QDBusCallDeliveryEvent &other)': leans on
      'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage const&,
      QList<QMetaType> const&, int)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusCallDeliveryEvent.__init__' has no cute function yet. Qt's "
        "'QDBusCallDeliveryEvent::QDBusCallDeliveryEvent(const "
        "QDBusConnection &c, int id, QObject *sender, const QDBusMessage "
        "&msg, const QList<QMetaType> &types)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'QDBusCallDeliveryEvent::QDBusCallDeliveryEvent(const "
        "QDBusCallDeliveryEvent &other)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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
  def placeMetaCall(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QDBusCallDeliveryEvent::placeMetaCall(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuscalldeliveryevent.html#placeMetaCall

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusCallDeliveryEvent::placeMetaCall(QObject *object)
    self.uglySide.call(
        'ritual_ZN22QDBusCallDeliveryEvent13placeMetaCallEP7QObject',
        self._addressOf(object, 'QObject'),
    )
