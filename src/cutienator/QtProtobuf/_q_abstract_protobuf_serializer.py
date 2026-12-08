"""
QAbstractProtobufSerializer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qabstractprotobufserializer.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QByteArrayView
  from . import QProtobufMessage
else:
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
  'lastError', 'lastErrorString'. None can be made from Python: one comes out
  of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractProtobufSerializer::~QAbstractProtobufSerializer()': the
    destructor: Python never removes a C++ QAbstractProtobufSerializer.

  What has no ritual
  ------------------

  7 of the 12 functions Qt declares: 4 forbidden; 2 not a gap; 1 the class is
  abstract, so C++ cannot make one, and the Cute++ class does not fill in
  every function it leaves open.

  What to expect
  --------------

  - The C++ QAbstractProtobufSerializer is created at the first use, not by
    'QAbstractProtobufSerializer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractProtobufSerializer.
  - Each name of Qt's QAbstractProtobufSerializer that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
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
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'serializeMessage': (
          'QByteArray QAbstractProtobufSerializer::serializeMessage(const '
          'QProtobufMessage *) const',
      ),
      'deserializeMessage': (
          'bool '
          'QAbstractProtobufSerializer::deserializeMessage(QProtobufMessage'
          ' *, QByteArrayView) const',
      ),
  }

  #  The functions Qt calls itself that QAbstractProtobufSerializer is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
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
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QProtobufMessage)
  @overload(NoneType)
  def serialize(self, message: Optional[QProtobufMessage]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QAbstractProtobufSerializer::serialize(const
    QProtobufMessage *message) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#serialize

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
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
  @overload(NoneType, QByteArrayView)
  def deserialize(
      self,
      message: Optional[QProtobufMessage],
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

    message : Optional[QProtobufMessage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QAbstractProtobufSerializer::deserialize(QProtobufMessage
    #      *message, QByteArrayView data) const
    return self.uglySide.call(
        'ritual_ZNK27QAbstractProtobufSerializer11deserializeEP16QProtobufM'
        'essage14QByteArrayView',
        self._addressOf(message), self._valueOf(data),
    )

  @abstract
  def lastError(self) -> Error:
    """
    Qt's 'Error QAbstractProtobufSerializer::lastError() const', an abstract
    method: a class built on QAbstractProtobufSerializer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#lastError

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """

  @abstract
  def lastErrorString(self) -> str:
    """
    Qt's 'QString QAbstractProtobufSerializer::lastErrorString() const', an
    abstract method: a class built on QAbstractProtobufSerializer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#lastErrorString

    Returns
    -------

    str
      The text Qt gave back.
    """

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAbstractProtobufSerializer::QAbstractProtobufSerializer()': the
    class is abstract, so C++ cannot make one, and the Cute++ class does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAbstractProtobufSerializer.__init__' has no cute function yet. "
        "Qt's 'QAbstractProtobufSerializer::QAbstractProtobufSerializer()': "
        "the class is abstract, so C++ cannot make one, and the Cute++ "
        "class does not fill in every function it leaves open.")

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
