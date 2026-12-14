"""
QProtobufJsonSerializer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufjsonserializer.h, Qt 6.12.0. Changes made here are
#  lost, save 'serializeMessage', 'deserializeMessage', written by hand on
#  2026-12-12, and '__init__', written by hand on 2026-12-14, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from ..cute import WAIT

from ..occult import Rituals
from . import QAbstractProtobufSerializer
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional
  from ..QtCore import QByteArray, QByteArrayView
  from . import QProtobufMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QProtobufMessage = WAIT['QProtobufMessage']


class QProtobufJsonSerializer(QAbstractProtobufSerializer):
  """
  The cute side of Qt's QProtobufJsonSerializer: a plain Python object
  standing in front of one C++ QProtobufJsonSerializer.

  It is built on the cute 'QAbstractProtobufSerializer', as Qt's
  QProtobufJsonSerializer is built on Qt's QAbstractProtobufSerializer, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QProtobufJsonSerializer that has a ritual and that
  Python can call so far, 2 names in all: 'lastError', 'lastErrorString'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProtobufJsonSerializer::~QProtobufJsonSerializer()': the
    destructor: Python never removes a C++ QProtobufJsonSerializer.

  What has no ritual
  ------------------

  6 of the 10 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QProtobufJsonSerializer is created at the first use, not by
    'QProtobufJsonSerializer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProtobufJsonSerializer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufJsonSerializer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def lastError(self) -> QAbstractProtobufSerializer.Error:
    """
    Calls Qt's 'Error QProtobufJsonSerializer::lastError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufjsonserializer.html#lastError

    Returns
    -------

    QAbstractProtobufSerializer.Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractProtobufSerializer.Error(number)' gives.
    """
    #  Error QProtobufJsonSerializer::lastError() const
    return QAbstractProtobufSerializer.Error(self.uglySide.call(
        'ritual_ZNK23QProtobufJsonSerializer9lastErrorEv',
    ))

  @overload(QProtobufMessage)
  @overload(NoneType)
  def serializeMessage(
      self,
      message: Optional[QProtobufMessage],
  ) -> QByteArray:
    """
    Qt's 'QByteArray QProtobufJsonSerializer::serializeMessage(const
    QProtobufMessage *message) const', the abstract method of
    QAbstractProtobufSerializer filled in. Not a gap: Qt declares this
    override private (qprotobufjsonserializer.h:28), and Qt calls its own,
    from 'serialize'. It stands here so that worktoy makes objects of the
    class. Written by hand on 2026-12-12.

    Qt declares QProtobufJsonSerializer final: no class is built on it. Here
    a class of a program built on it that writes 'serializeMessage' anew is
    refused with 'NotImplementedError' as its object is made
    ('CuteMixin._refuseLeftOut'), as no Cute++ class stands behind
    QProtobufJsonSerializer.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html#serializeMessage

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      The message to serialize.

    Raises
    ------

    NotImplementedError
      Always: a call from Python cannot reach Qt's private function. Call
      'serialize', which calls it.
    """
    infoSpec = """Qt declares 'QByteArray
    QProtobufJsonSerializer::serializeMessage(const QProtobufMessage
    *message) const' private: Qt calls its own from 'serialize', which Python
    calls, and no call from Python reaches it."""
    raise NotImplementedError(' '.join(infoSpec.split()))

  @overload(QProtobufMessage, QByteArrayView)
  @overload(NoneType, QByteArrayView)
  def deserializeMessage(
      self,
      message: Optional[QProtobufMessage],
      data: QByteArrayView,
  ) -> bool:
    """
    Qt's 'bool QProtobufJsonSerializer::deserializeMessage(QProtobufMessage
    *message, QByteArrayView data) const', the abstract method of
    QAbstractProtobufSerializer filled in. Not a gap: Qt declares this
    override private (qprotobufjsonserializer.h:29), and Qt calls its own,
    from 'deserialize'. It stands here so that worktoy makes objects of the
    class. Written by hand on 2026-12-12.

    Qt declares QProtobufJsonSerializer final: no class is built on it. Here
    a class of a program built on it that writes 'deserializeMessage' anew is
    refused with 'NotImplementedError' as its object is made
    ('CuteMixin._refuseLeftOut'), as no Cute++ class stands behind
    QProtobufJsonSerializer.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotobufserializer.html

    Parameters
    ----------

    message : Optional[QProtobufMessage]
      The message to fill.

    data : QByteArrayView
      The bytes to read.

    Raises
    ------

    NotImplementedError
      Always: a call from Python cannot reach Qt's private function. Call
      'deserialize', which calls it.
    """
    infoSpec = """Qt declares 'bool
    QProtobufJsonSerializer::deserializeMessage(QProtobufMessage *message,
    QByteArrayView data) const' private: Qt calls its own from 'deserialize',
    which Python calls, and no call from Python reaches it."""
    raise NotImplementedError(' '.join(infoSpec.split()))

  def lastErrorString(self) -> str:
    """
    Calls Qt's 'QString QProtobufJsonSerializer::lastErrorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufjsonserializer.html#lastErrorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProtobufJsonSerializer::lastErrorString() const
    return self.uglySide.call(
        'ritual_ZNK23QProtobufJsonSerializer15lastErrorStringEv',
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
    Calls Qt's 'QProtobufJsonSerializer::QProtobufJsonSerializer()' at
    once, and makes the serializer Python's own: Python removes it when
    the cute object goes. Written by hand on 2026-12-14 (the ledger's
    P44): the class names no '__delete_ritual__', since a serializer Qt
    hands out is Qt's, so one made here was nobody's, and a
    QGrpcSerializationFormat refused it as not Python's own.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufjsonserializer.html
    """
    #  QProtobufJsonSerializer::QProtobufJsonSerializer()
    self._noteCreation(QProtobufJsonSerializer, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN23QProtobufJsonSerializerC1Ev',
    ))
    #  QProtobufJsonSerializer::~QProtobufJsonSerializer()
    self.uglySide.setDeleteRitual(
        'ritual_ZN23QProtobufJsonSerializerD1Ev')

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
