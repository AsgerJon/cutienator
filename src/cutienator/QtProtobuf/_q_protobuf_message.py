"""
QProtobufMessage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufmessage.h, Qt 6.12.0. Changes made here are lost, save
#  'constructByName', written by hand on 2026-12-06, and '_needFields',
#  'serialize', 'deserialize', 'swap' and '__init__', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QByteArrayView, QMetaObject, QVariant
  from . import QAbstractProtobufSerializer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractProtobufSerializer = WAIT['QAbstractProtobufSerializer']
  QByteArrayView = WAIT['QByteArrayView']
  QMetaObject = WAIT['QMetaObject']
  QVariant = WAIT['QVariant']


class QProtobufMessage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProtobufMessage: a plain Python object standing in
  front of one C++ QProtobufMessage.

  C++ hands a QProtobufMessage around as a copy, so every C++
  QProtobufMessage behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QProtobufMessage that has a ritual and that Python
  can call so far, 10 names in all: 'property', 'setProperty',
  'unknownFieldNumbers', 'unknownFieldData', 'serialize', 'deserialize',
  'swap', '__eq__', '__ne__', 'constructByName'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QProtobufMessage::setProperty(QAnyStringView propertyName,
    QVariant &&value)': takes a type Python has no way to hand over yet.
  - Qt's 'QProtobufMessage::~QProtobufMessage()': the destructor: Python
    removes its C++ QProtobufMessage by it, and has no other use for it.
  - Qt's 'QProtobufMessage &QProtobufMessage::operator=(const
    QProtobufMessage &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QProtobufMessage::QProtobufMessage(QProtobufMessage &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QProtobufMessage &QProtobufMessage::operator=(QProtobufMessage
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 25 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QProtobufMessage is created at the first use, not by
    'QProtobufMessage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QProtobufMessage back gives a copy the ritual made
    for Python, in a new cute QProtobufMessage.
  - 'constructByName' is written by hand: Qt's std::unique_ptr of the
    message is held by the cute QProtobufMessage it gives, so the message
    lives as long as that cute object, and goes as Qt's
    QProtobufMessageDeleter removes it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufMessage'

  #  Qt's '~QProtobufMessage()'. Naming it makes this a value class: Python
  #  owns every C++ QProtobufMessage behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QProtobufMessageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def property(self, propertyName: str) -> QVariant:
    """
    Calls Qt's 'QVariant QProtobufMessage::property(QAnyStringView
    propertyName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#property

    Parameters
    ----------

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QProtobufMessage::property(QAnyStringView propertyName) const
    address = self.uglySide.call(
        'ritual_ZNK16QProtobufMessage8propertyE14QAnyStringView',
        propertyName,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def unknownFieldNumbers(self) -> QList[int]:
    """
    Calls Qt's 'QList<qint32> QProtobufMessage::unknownFieldNumbers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessage.html#unknownFieldNumbers

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qint32> QProtobufMessage::unknownFieldNumbers() const
    address = self.uglySide.call(
        'ritual_ZNK16QProtobufMessage19unknownFieldNumbersEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  def unknownFieldData(self, field: int) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QProtobufMessage::unknownFieldData(qint32
    field) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessage.html#unknownFieldData

    Parameters
    ----------

    field : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QProtobufMessage::unknownFieldData(qint32 field)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QProtobufMessage16unknownFieldDataEi', field,
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def _needFields(self) -> None:
    """
    Refuses a message that Qt knows no fields of, whose description a
    serializer reads without a look. Written by hand on 2026-12-23 (the
    ledger's P247).

    Raises
    ------

    RuntimeError
      It was made with none, or with none that can be read: the classes that
      'qtprotobufgen' writes have one.
    """
    if not Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_protobuf_has_fields',
        CuteMixin._valueOf(self, 'QProtobufMessage')):
      infoSpec = """%r has no description of its fields: messages are of the
      classes that Qt's 'qtprotobufgen' writes."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))

  @overload(QAbstractProtobufSerializer)
  def serialize(
      self,
      serializer: QAbstractProtobufSerializer,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QProtobufMessage::serialize(QAbstractProtobufSerializer *serializer)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#serialize

    Parameters
    ----------

    serializer : QAbstractProtobufSerializer
      Passed on as the address of its C++ object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    self._needFields()
    #  QByteArray QProtobufMessage::serialize(QAbstractProtobufSerializer
    #      *serializer) const
    address = self.uglySide.call(
        'ritual_ZNK16QProtobufMessage9serializeEP27QAbstractProtobufSeriali'
        'zer',
        self._addressOf(serializer),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QVariant)
  def setProperty(self, propertyName: str, value: QVariant) -> bool:
    """
    Calls Qt's 'bool QProtobufMessage::setProperty(QAnyStringView
    propertyName, const QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#setProperty

    Parameters
    ----------

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QProtobufMessage::setProperty(QAnyStringView propertyName, const
    #      QVariant &value)
    return self.uglySide.call(
        'ritual_ZN16QProtobufMessage11setPropertyE14QAnyStringViewRK8QVaria'
        'nt',
        propertyName, self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QProtobufMessage:
    """
    Gives a new QProtobufMessage made by Qt's copy constructor: a C++
    QProtobufMessage of its own, which Python owns, holding what this one
    holds.
    """
    return QProtobufMessage(self)

  def __deepcopy__(self, memo: dict) -> QProtobufMessage:
    """As '__copy__': C++ copies a QProtobufMessage whole."""
    return QProtobufMessage(self)

  @overload(THIS)
  def __eq__(self, rhs: QProtobufMessage) -> bool:
    """
    Calls Qt's 'bool operator==(const QProtobufMessage &lhs, const
    QProtobufMessage &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#operator==

    Parameters
    ----------

    rhs : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.
    """
    #  bool operator==(const QProtobufMessage &lhs, const QProtobufMessage
    #      &rhs)
    return Rituals.callFrom(
        'QtProtobuf', 'ritual_ZeqRK16QProtobufMessageS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QProtobufMessage) -> bool:
    """
    Calls Qt's 'bool operator!=(const QProtobufMessage &lhs, const
    QProtobufMessage &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#operator!=

    Parameters
    ----------

    rhs : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.
    """
    #  bool operator!=(const QProtobufMessage &lhs, const QProtobufMessage
    #      &rhs)
    return Rituals.callFrom(
        'QtProtobuf', 'ritual_ZneRK16QProtobufMessageS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QProtobufMessage) -> None:
    """
    Calls Qt's 'QProtobufMessage::QProtobufMessage(const QProtobufMessage
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessage.html#QProtobufMessage

    Parameters
    ----------

    other : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own. The copy is of the class that 'other' is of, with the
      fields of it.

    Raises
    ------

    RuntimeError
      'other' is of a class that Qt cannot copy.
    """
    if not Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_protobuf_can_copy',
        CuteMixin._valueOf(other, 'QProtobufMessage')):
      infoSpec = """%r is of a class that Qt has no way to copy: messages are
      of the classes that Qt's 'qtprotobufgen' writes."""
      raise RuntimeError(' '.join((infoSpec % (other,)).split()))
    #  QProtobufMessage::QProtobufMessage(const QProtobufMessage &other)
    self._noteCreation(QProtobufMessage, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN16QProtobufMessageC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(QAbstractProtobufSerializer, QByteArrayView)
  def deserialize(
      self,
      serializer: QAbstractProtobufSerializer,
      data: QByteArrayView,
  ) -> bool:
    """
    Calls Qt's 'bool
    QProtobufMessage::deserialize(QAbstractProtobufSerializer *serializer,
    QByteArrayView data)'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#deserialize

    Parameters
    ----------

    serializer : QAbstractProtobufSerializer
      Passed on as the address of its C++ object.

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    self._needFields()
    #  bool QProtobufMessage::deserialize(QAbstractProtobufSerializer
    #      *serializer, QByteArrayView data)
    return self.uglySide.call(
        'ritual_ZN16QProtobufMessage11deserializeEP27QAbstractProtobufSeria'
        'lizer14QByteArrayView',
        self._addressOf(serializer), self._valueOf(data),
    )

  @overload(THIS)
  def swap(self, other: QProtobufMessage) -> None:
    """
    Calls Qt's 'void QProtobufMessage::swap(QProtobufMessage &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qprotobufmessage.html#swap

    Parameters
    ----------

    other : QProtobufMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    TypeError
      'other' is of another class of message: each would then be read as
      what it is not.
    """
    if not Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_protobuf_same_class',
        CuteMixin._valueOf(self, 'QProtobufMessage'),
        CuteMixin._valueOf(other, 'QProtobufMessage')):
      info = """Two messages are swapped only where both are of the same
      class of message"""
      raise TypeError(' '.join(info.split()))
    #  void QProtobufMessage::swap(QProtobufMessage &other)
    self.uglySide.call(
        'ritual_ZN16QProtobufMessage4swapERS_', self._valueOf(other),
    )

  @staticmethod
  @overload(str)
  def constructByName(messageType: str) -> Optional[QProtobufMessage]:
    """
    Calls Qt's 'QProtobufMessagePointer
    QProtobufMessage::constructByName(const QString &messageType)', and
    gives the message Qt made as a cute QProtobufMessage, which owns it.
    Written by hand: Qt gives a std::unique_ptr, and in Python the cute
    object itself is what that pointer is in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessage.html#constructByName

    Parameters
    ----------

    messageType : str
      The full name of a message type the program registered: the name
      the .proto file gives it, after the name of its package, as
      'google.protobuf.Timestamp'. Passed on as it is: a QString is made
      of it for the call.

    Returns
    -------

    Optional[QProtobufMessage]
      A new cute QProtobufMessage standing for the message Qt made, of the
      class the protobuf generator wrote for 'messageType'. It holds Qt's
      pointer, so the message lives exactly as long as the cute object,
      and is removed then as Qt's QProtobufMessageDeleter removes it, by
      the QMetaType of its own class. None where Qt knows no message of
      that name; Qt then writes a warning, as in C++.
    """
    #  QProtobufMessagePointer QProtobufMessage::constructByName(const
    #      QString &messageType)
    held = Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN16QProtobufMessage15constructByNameERK7QString',
        messageType,
    )
    tag = 'QProtobufMessage__QProtobufMessagePointer'
    address = Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_protobuf_message_pointer_get', held,
    )
    if address is None:
      Rituals.callFrom('QtProtobuf', 'ritual_drop_%s' % tag, held)
      return None
    cuteSide = QProtobufMessage._cuteAt(address)
    cuteSide._holdShared('QtProtobuf', tag, held)
    return cuteSide
