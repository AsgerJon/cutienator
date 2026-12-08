"""
QProtobufSerializerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufserializer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QProtobufSerializerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtProtobuf, QAbstractProtobufSerializer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QProtobufSerializerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProtobufSerializerPrivate: a plain Python object
  standing in front of one C++ QProtobufSerializerPrivate.

  What exists
  -----------

  Every function of Qt's QProtobufSerializerPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'clearError'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QProtobufSerializerPrivate that Python can
  read are attributes, 3 in all: 'lastError', 'lastErrorString',
  'preserveUnknownFields'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  8 of the 9 functions Qt declares: 4 forbidden; 2 a template; 1 leans on
  'QProtobufDeserializerImpl; 1 leans on 'QtProtobufSerializerHelpers.

  What to expect
  --------------

  - The C++ QProtobufSerializerPrivate is created at the first use, not by
    'QProtobufSerializerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProtobufSerializerPrivate.
  - Each name of Qt's QProtobufSerializerPrivate that has no cute function
    yet, '__init__', 'serializeNonPackedWrapper', 'serializeWrapper', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QProtobufSerializerPrivate, each a class in
  #  here as in C++.

  class ProtobufSerializationHandler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QProtobufSerializerPrivate::ProtobufSerializationHandler: a plain Python
    object standing in front of one C++
    QProtobufSerializerPrivate::ProtobufSerializationHandler.

    C++ hands a QProtobufSerializerPrivate::ProtobufSerializationHandler
    around as a copy, so every C++
    QProtobufSerializerPrivate::ProtobufSerializationHandler behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QProtobufSerializerPrivate::ProtobufSerializationHandler yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QProtobufSerializerPrivate::ProtobufSerializationHandler that Python can
    read are attributes, 5 in all: 'metaType', 'serializer', 'deserializer',
    'isPresent', 'wireType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QProtobufSerializerPrivate::ProtobufSerializationHandler::
      ~ProtobufSerializationHandler()': the destructor: Python removes its
      C++ QProtobufSerializerPrivate::ProtobufSerializationHandler by it, and
      has no other use for it.
    - Qt's 'writes the data member Serializer
      QProtobufSerializerPrivate::ProtobufSerializationHandler::serializer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member Deserializer
      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      deserializer': a data member of a type Python has no way to hand over
      yet.
    - Qt's 'writes the data member ProtobufFieldPresenceChecker::Function
      QProtobufSerializerPrivate::ProtobufSerializationHandler::isPresent': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QProtobufSerializerPrivate::ProtobufSerializationHandler is
      created at the first use, not by
      'QProtobufSerializerPrivate::ProtobufSerializationHandler(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QProtobufSerializerPrivate::ProtobufSerializationHandler back gives a
      copy the ritual made for Python, in a new cute
      QProtobufSerializerPrivate::ProtobufSerializationHandler.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QProtobufSerializerPrivate::ProtobufSerializationHandler'

    #  Qt's '~QProtobufSerializerPrivate::ProtobufSerializationHandler()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QProtobufSerializerPrivate::ProtobufSerializationHandler behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN26QProtobufSerializerPrivate28ProtobufSerializationHandlerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QProtobufSerializerPrivate::ProtobufSerializationHandler, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    metaType = Field()
    serializer = Field()
    deserializer = Field()
    isPresent = Field()
    wireType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaType.GET
    def _getMetaType(self) -> QMetaType:
      """
      Reads Qt's data member 'QMetaType
      QProtobufSerializerPrivate::ProtobufSerializationHandler::metaType' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QProtobufSerializerPrivate::ProtobufSerializationHandler. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMetaType
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      metaType
      address = self.uglySide.call(
          'ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler8metaType',
      )
      from ..QtCore import QMetaType
      return QMetaType._cuteInside(address, self)

    @serializer.GET
    def _getSerializer(self) -> Optional[int]:
      """
      Reads Qt's data member 'QProtobufSerializerPrivate::Serializer
      QProtobufSerializerPrivate::ProtobufSerializationHandler::serializer'.
      """
      #  reads the data member Serializer
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      serializer
      return self.uglySide.call(
          'ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler10serializer',
      )

    @deserializer.GET
    def _getDeserializer(self) -> Optional[int]:
      """
      Reads Qt's data member 'QProtobufSerializerPrivate::Deserializer
      QProtobufSerializerPrivate::ProtobufSerializationHandler::deserializer'.
      """
      #  reads the data member Deserializer
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      deserializer
      return self.uglySide.call(
          'ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler12deserializer',
      )

    @isPresent.GET
    def _getIsPresent(self) -> Optional[int]:
      """
      Reads Qt's data member 'ProtobufFieldPresenceChecker::Function
      QProtobufSerializerPrivate::ProtobufSerializationHandler::isPresent'.
      """
      #  reads the data member ProtobufFieldPresenceChecker::Function
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      isPresent
      return self.uglySide.call(
          'ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler9isPresent',
      )

    @wireType.GET
    def _getWireType(self) -> QtProtobuf.WireTypes:
      """
      Reads Qt's data member 'QtProtobuf::WireTypes
      QProtobufSerializerPrivate::ProtobufSerializationHandler::wireType'.
      """
      #  reads the data member QtProtobuf::WireTypes
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      wireType
      return QtProtobuf.WireTypes(self.uglySide.call(
          'ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler8wireType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaType.SET
    def _setMetaType(self, value: QMetaType) -> None:
      """
      Writes Qt's data member 'QMetaType
      QProtobufSerializerPrivate::ProtobufSerializationHandler::metaType'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaType
      if not isinstance(value, QMetaType):
        raise TypeException('metaType', value, QMetaType)
      #  writes the data member QMetaType
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      metaType
      self.uglySide.call(
          'ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler8metaType',
          self._valueOf(value),
      )

    @wireType.SET
    def _setWireType(self, value: QtProtobuf.WireTypes) -> None:
      """
      Writes Qt's data member 'QtProtobuf::WireTypes
      QProtobufSerializerPrivate::ProtobufSerializationHandler::wireType'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtProtobuf.WireTypes):
        raise TypeException('wireType', value, QtProtobuf.WireTypes)
      #  writes the data member QtProtobuf::WireTypes
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      wireType
      self.uglySide.call(
          'ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHa'
          'ndler8wireType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ProtobufSerializationHandler:
      """
      Gives a new QProtobufSerializerPrivate::ProtobufSerializationHandler
      made by Qt's copy constructor: a C++
      QProtobufSerializerPrivate::ProtobufSerializationHandler of its own,
      which Python owns, holding what this one holds.
      """
      return QProtobufSerializerPrivate.ProtobufSerializationHandler(self)

    def __deepcopy__(self, memo: dict) -> ProtobufSerializationHandler:
      """As '__copy__': C++ copies a QProtobufSerializerPrivate::ProtobufSerializationHandler whole."""
      return QProtobufSerializerPrivate.ProtobufSerializationHandler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QProtobufSerializerPrivate::ProtobufSerializationHandler::
      ProtobufSerializationHandler()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprotobufserializerprivate-protobufserializationhandler.html
      """
      #  QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      ProtobufSerializationHandler()
      self._noteCreation(
          QProtobufSerializerPrivate.ProtobufSerializationHandler,
          lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN26QProtobufSerializerPrivate28ProtobufSerialization'
              'HandlerC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QProtobufSerializerPrivate.ProtobufSerializationHandler,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QProtobufSerializerPrivate::ProtobufSerializationHandler::
      ProtobufSerializationHandler(const
      QProtobufSerializerPrivate::ProtobufSerializationHandler &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qprotobufserializerprivate-protobufserializationhandler.html

      Parameters
      ----------

      other : QProtobufSerializerPrivate.ProtobufSerializationHandler
        Passed on as a value: Qt reads the C++
        QProtobufSerializerPrivate::ProtobufSerializationHandler, which stays
        Python's own.
      """
      #  QProtobufSerializerPrivate::ProtobufSerializationHandler::
      #      ProtobufSerializationHandler(const
      #      QProtobufSerializerPrivate::ProtobufSerializationHandler &other)
      self._noteCreation(
          QProtobufSerializerPrivate.ProtobufSerializationHandler,
          lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN26QProtobufSerializerPrivate28ProtobufSerialization'
              'HandlerC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufSerializerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QProtobufSerializerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lastError = Field()
  lastErrorString = Field()
  preserveUnknownFields = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastError.GET
  def _getLastError(self) -> QAbstractProtobufSerializer.Error:
    """
    Reads Qt's data member 'QAbstractProtobufSerializer::Error
    QProtobufSerializerPrivate::lastError'.
    """
    #  reads the data member QAbstractProtobufSerializer::Error
    #      QProtobufSerializerPrivate::lastError
    return QAbstractProtobufSerializer.Error(self.uglySide.call(
        'ritual_get_26QProtobufSerializerPrivate9lastError',
    ))

  @lastErrorString.GET
  def _getLastErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QProtobufSerializerPrivate::lastErrorString'.
    """
    #  reads the data member QString
    #      QProtobufSerializerPrivate::lastErrorString
    return self.uglySide.call(
        'ritual_get_26QProtobufSerializerPrivate15lastErrorString',
    )

  @preserveUnknownFields.GET
  def _getPreserveUnknownFields(self) -> bool:
    """
    Reads Qt's data member 'bool
    QProtobufSerializerPrivate::preserveUnknownFields'.
    """
    #  reads the data member bool
    #      QProtobufSerializerPrivate::preserveUnknownFields
    return self.uglySide.call(
        'ritual_get_26QProtobufSerializerPrivate21preserveUnknownFields',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastError.SET
  def _setLastError(self, value: QAbstractProtobufSerializer.Error) -> None:
    """
    Writes Qt's data member 'QAbstractProtobufSerializer::Error
    QProtobufSerializerPrivate::lastError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractProtobufSerializer.Error):
      raise TypeException(
          'lastError', value, QAbstractProtobufSerializer.Error)
    #  writes the data member QAbstractProtobufSerializer::Error
    #      QProtobufSerializerPrivate::lastError
    self.uglySide.call(
        'ritual_set_26QProtobufSerializerPrivate9lastError', value.value,
    )

  @lastErrorString.SET
  def _setLastErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QProtobufSerializerPrivate::lastErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lastErrorString', value, str)
    #  writes the data member QString
    #      QProtobufSerializerPrivate::lastErrorString
    self.uglySide.call(
        'ritual_set_26QProtobufSerializerPrivate15lastErrorString', value,
    )

  @preserveUnknownFields.SET
  def _setPreserveUnknownFields(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QProtobufSerializerPrivate::preserveUnknownFields'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preserveUnknownFields', value, bool)
    #  writes the data member bool
    #      QProtobufSerializerPrivate::preserveUnknownFields
    self.uglySide.call(
        'ritual_set_26QProtobufSerializerPrivate21preserveUnknownFields',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QProtobufSerializerPrivate::QProtobufSerializerPrivate()': leans on
    'QProtobufDeserializerImpl::nextFieldIndex(QProtobufMessage*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QProtobufSerializerPrivate.__init__' has no cute function yet. "
        "Qt's 'QProtobufSerializerPrivate::QProtobufSerializerPrivate()': "
        "leans on "
        "'QProtobufDeserializerImpl::nextFieldIndex(QProtobufMessage*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def clearError(self) -> None:
    """
    Calls Qt's 'void QProtobufSerializerPrivate::clearError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufserializerprivate.html#clearError
    """
    #  void QProtobufSerializerPrivate::clearError()
    self.uglySide.call('ritual_ZN26QProtobufSerializerPrivate10clearErrorEv')

  @staticmethod
  def serializeNonPackedWrapper(*__, **_) -> Never:
    """
    Qt's 'QProtobufSerializerPrivate::serializeNonPackedWrapper': a template:
    a pattern and no single function.
    """
    raise NotImplementedError(
        "'QProtobufSerializerPrivate.serializeNonPackedWrapper' has no cute "
        "function yet. Qt's "
        "'QProtobufSerializerPrivate::serializeNonPackedWrapper': a "
        "template: a pattern and no single function.")

  @staticmethod
  def serializeWrapper(*__, **_) -> Never:
    """
    Qt's 'QProtobufSerializerPrivate::serializeWrapper': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QProtobufSerializerPrivate.serializeWrapper' has no cute function "
        "yet. Qt's 'QProtobufSerializerPrivate::serializeWrapper': a "
        "template: a pattern and no single function.")
