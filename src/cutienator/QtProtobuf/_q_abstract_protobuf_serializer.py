"""
QAbstractProtobufSerializer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qabstractprotobufserializer.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '__virtual_functions__' (with 'serializeMessage'
#  and 'deserializeMessage'), 'serializeMessage', 'deserializeMessage',
#  written by hand on 2026-12-12 (the object made at once and owned by
#  Python, written anew that day), and 'serialize', 'deserialize', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#  Taken out by hand on 2026-12-12: '__virtual_left_out__', which held the
#  functions serializeMessage and deserializeMessage alone, now among the
#  virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView
  from . import QProtobufMessage
else:
  QByteArray = WAIT['QByteArray']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractProtobufSerializer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractProtobufSerializer: a plain Python object
  standing in front of one C++ QAbstractProtobufSerializer.

  What exists
  -----------

  Every function of Qt's QAbstractProtobufSerializer that has a ritual and
  that Python can call so far, 4 names in all: 'serialize', 'deserialize',
  'lastError', 'lastErrorString'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractProtobufSerializer::~QAbstractProtobufSerializer()': the
    destructor: Python removes by it a QAbstractProtobufSerializer a class of
    a program made, and has no other use for it.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractProtobufSerializer of a class of a program is created
    at once by its '__init__'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes a C++ QAbstractProtobufSerializer Qt hands out.
    One a class of a program makes is Python's own, removed when its cute
    object goes, until it is handed to Qt: 'QGrpcSerializationFormat(
    suffix, serializer)' takes it over in a shared pointer, which removes
    it; handed by its address, as to 'QProtobufMessage.serialize', Python
    never removes it after. Written by hand on 2026-12-12.
  - A class of a program built on QAbstractProtobufSerializer writes its
    four abstract methods, which worktoy holds it to: 'lastError',
    'lastErrorString', and 'serializeMessage' and 'deserializeMessage',
    which Qt declares private, '= 0', and calls from its public 'serialize'
    and 'deserialize'. No ritual calls those two, and the C++ object, of
    the Cute++ class, runs what the class wrote. Keep the object for as
    long as Qt may call it. QProtobufSerializer and
    QProtobufJsonSerializer, where Qt writes those two in private, each
    have a 'serializeMessage' and a 'deserializeMessage' standing for Qt's
    own, so worktoy makes them. Written by hand on 2026-12-12.
  """

  #  The enums Qt writes inside QAbstractProtobufSerializer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Error(CuteNum, scoped=True):
    """
    The enum 'QAbstractProtobufSerializer::Error' of Qt, with the 5 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    InvalidHeader = Kee[int](1)
    UnknownType = Kee[int](2)
    UnexpectedEndOfStream = Kee[int](3)
    InvalidFormat = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractProtobufSerializer'

  #  A C++ QAbstractProtobufSerializer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractProtobufSerializer'

  #  The functions Qt calls itself that QAbstractProtobufSerializer is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes. 'serializeMessage' and
  #  'deserializeMessage' written by hand on 2026-12-12: Qt declares them
  #  private, and the Cute++ class takes them over all the same, as C++ lets
  #  a class built on another do.
  __virtual_functions__ = {
      'lastError': (
          ('_ZNK27QAbstractProtobufSerializer9lastErrorEv',
           ('int', 'enum', 'QtProtobuf:QAbstractProtobufSerializer.Error'),
           ()),
      ),
      'lastErrorString': (
          ('_ZNK27QAbstractProtobufSerializer15lastErrorStringEv',
           ('address', 'text', ''),
           ()),
      ),
      'serializeMessage': (
          ('_ZNK27QAbstractProtobufSerializer16serializeMessageEPK16QProtob'
           'ufMessage',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('address', 'address', 'QtProtobuf:QProtobufMessage'),
           )),
      ),
      'deserializeMessage': (
          ('_ZNK27QAbstractProtobufSerializer18deserializeMessageEP16QProto'
           'bufMessage14QByteArrayView',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtProtobuf:QProtobufMessage'),
               ('address', 'value', 'QtCore:QByteArrayView'),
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

  @overload(QProtobufMessage)
  def serialize(self, message: QProtobufMessage) -> QByteArray:
    """
    Calls Qt's 'QByteArray QAbstractProtobufSerializer::serialize(const
    QProtobufMessage *message) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#serialize

    Parameters
    ----------

    message : QProtobufMessage
      Passed on as the address of its C++ object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    message._needFields()
    #  QByteArray QAbstractProtobufSerializer::serialize(const
    #      QProtobufMessage *message) const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractProtobufSerializer9serializeEPK16QProtobufMes'
        'sage',
        self._addressOf(message),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QProtobufMessage, QByteArrayView)
  def deserialize(
      self,
      message: QProtobufMessage,
      data: QByteArrayView,
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractProtobufSerializer::deserialize(QProtobufMessage *message,
    QByteArrayView data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#deserialize

    Parameters
    ----------

    message : QProtobufMessage
      Passed on as the address of its C++ object.

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    message._needFields()
    #  bool QAbstractProtobufSerializer::deserialize(QProtobufMessage
    #      *message, QByteArrayView data) const
    return self.uglySide.call(
        'ritual_ZNK27QAbstractProtobufSerializer11deserializeEP16QProtobufM'
        'essage14QByteArrayView',
        self._addressOf(message), self._valueOf(data),
    )

  @AbstractCute
  def lastError(self) -> Error:
    """
    Qt's 'Error QAbstractProtobufSerializer::lastError() const', an abstract
    method: a class built on QAbstractProtobufSerializer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#lastError

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractProtobufSerializer, as 'super().lastError()': Qt has no
      'lastError' of its own to run.
    """
    #  Error QAbstractProtobufSerializer::lastError() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractProtobufSerializer has no 'lastError' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QAbstractProtobufSerializer.Error(self.uglySide.call(
        'ritual_ZNK27QAbstractProtobufSerializer9lastErrorEv',
    ))

  @overload(QProtobufMessage)
  @overload(NoneType)
  @AbstractCute
  def serializeMessage(
      self,
      message: Optional[QProtobufMessage],
  ) -> QByteArray:
    """
    Qt's 'QByteArray QAbstractProtobufSerializer::serializeMessage(const
    QProtobufMessage *message) const', an abstract method Qt declares
    private: a class built on QAbstractProtobufSerializer writes it, and Qt's
    'serialize' calls what it wrote. worktoy's '@abstract' makes no object
    of a class that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#serializeMessage

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      The message to serialize, which Qt says is never None.

    Returns
    -------

    QByteArray
      The bytes of the message. Qt copies them.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """Qt declares 'serializeMessage' private: Qt alone
    calls it, on the class that wrote it, and '%s' has none of
    Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @overload(QProtobufMessage, QByteArrayView)
  @overload(NoneType, QByteArrayView)
  @AbstractCute
  def deserializeMessage(
      self,
      message: Optional[QProtobufMessage],
      data: QByteArrayView,
  ) -> bool:
    """
    Qt's 'bool QAbstractProtobufSerializer::deserializeMessage(
    QProtobufMessage *message, QByteArrayView data) const', an abstract
    method Qt declares private: a class built on QAbstractProtobufSerializer
    writes it, and Qt's 'deserialize' calls what it wrote, once it has made
    the message empty. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      The message to fill, which Qt says is never None.

    data : QByteArrayView
      The bytes to read: Qt's own view, read for the call alone. Keep a
      copy, as 'data.toByteArray()', not the view.

    Returns
    -------

    bool
      Whether the bytes were read.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """Qt declares 'deserializeMessage' private: Qt alone
    calls it, on the class that wrote it, and '%s' has none of
    Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @AbstractCute
  def lastErrorString(self) -> str:
    """
    Qt's 'QString QAbstractProtobufSerializer::lastErrorString() const', an
    abstract method: a class built on QAbstractProtobufSerializer writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#lastErrorString

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractProtobufSerializer, as 'super().lastErrorString()': Qt has no
      'lastErrorString' of its own to run.
    """
    #  QString QAbstractProtobufSerializer::lastErrorString() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractProtobufSerializer has no
      'lastErrorString' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QAbstractProtobufSerializer15lastErrorStringEv',
    )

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
    Makes a QAbstractProtobufSerializer of a class of a program by Qt's
    'QAbstractProtobufSerializer::QAbstractProtobufSerializer()'. Written by
    hand on 2026-12-12, on the ritual RitualGenerator writes, which makes
    the C++ object of the Cute++ class: it fills in the four functions Qt
    leaves open.

    The class is abstract: worktoy refuses 'QAbstractProtobufSerializer()'
    itself, and a class that leaves any of 'lastError', 'lastErrorString',
    'serializeMessage' and 'deserializeMessage' unwritten, with
    'MissingImplementation'.

    The C++ object is made at once, and is Python's own: removed by Qt's
    virtual destructor when the cute object goes, until a shared pointer
    takes it over, as 'QGrpcSerializationFormat(suffix, serializer)' makes
    one, and removes it in its time. Handed to Qt by its address, as to
    'QProtobufMessage.serialize', Python lets go of it for good, as of any
    object handed so. Keep the cute object for as long as Qt may call it:
    once it is gone, a call of Qt finds nothing the class wrote to run.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html
    """
    #  QAbstractProtobufSerializer::QAbstractProtobufSerializer()
    self._noteCreation(QAbstractProtobufSerializer, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN27QAbstractProtobufSerializerC1Ev'))
    #  Made at once and made Python's own here: the class names no
    #  '__delete_ritual__', since a serializer Qt hands out is Qt's.
    #  QAbstractProtobufSerializer::~QAbstractProtobufSerializer()
    self.uglySide.setDeleteRitual(
        'ritual_ZN27QAbstractProtobufSerializerD1Ev')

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
