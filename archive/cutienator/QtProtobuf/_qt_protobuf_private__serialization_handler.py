"""
QtProtobufPrivate::SerializationHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufregistration_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtProtobufPrivate::SerializationHandler to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class SerializationHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtProtobufPrivate::SerializationHandler: a plain
  Python object standing in front of one C++
  QtProtobufPrivate::SerializationHandler.

  C++ hands a QtProtobufPrivate::SerializationHandler around as a copy, so
  every C++ QtProtobufPrivate::SerializationHandler behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtProtobufPrivate::SerializationHandler yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtProtobufPrivate::SerializationHandler that Python can read are
  attributes, 2 in all: 'serializer', 'deserializer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtProtobufPrivate::SerializationHandler::~SerializationHandler()':
    the destructor: Python removes its C++
    QtProtobufPrivate::SerializationHandler by it, and has no other use for
    it.
  - Qt's 'writes the data member Serializer
    QtProtobufPrivate::SerializationHandler::serializer': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member Deserializer
    QtProtobufPrivate::SerializationHandler::deserializer': a data member of
    a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtProtobufPrivate::SerializationHandler is created at the first
    use, not by 'QtProtobufPrivate::SerializationHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtProtobufPrivate::SerializationHandler back gives a
    copy the ritual made for Python, in a new cute
    QtProtobufPrivate::SerializationHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtProtobufPrivate::SerializationHandler'

  #  Qt's '~QtProtobufPrivate::SerializationHandler()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtProtobufPrivate::SerializationHandler behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN17QtProtobufPrivate20SerializationHandlerD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtProtobufPrivate::SerializationHandler, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  serializer = Field()
  deserializer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @serializer.GET
  def _getSerializer(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtProtobufPrivate::Serializer
    QtProtobufPrivate::SerializationHandler::serializer'.
    """
    #  reads the data member Serializer
    #      QtProtobufPrivate::SerializationHandler::serializer
    return self.uglySide.call(
        'ritual_get_17QtProtobufPrivate20SerializationHandler10serializer',
    )

  @deserializer.GET
  def _getDeserializer(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtProtobufPrivate::Deserializer
    QtProtobufPrivate::SerializationHandler::deserializer'.
    """
    #  reads the data member Deserializer
    #      QtProtobufPrivate::SerializationHandler::deserializer
    return self.uglySide.call(
        'ritual_get_17QtProtobufPrivate20SerializationHandler12deserializer',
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

  def __copy__(self) -> SerializationHandler:
    """
    Gives a new QtProtobufPrivate::SerializationHandler made by Qt's copy
    constructor: a C++ QtProtobufPrivate::SerializationHandler of its own,
    which Python owns, holding what this one holds.
    """
    return SerializationHandler(self)

  def __deepcopy__(self, memo: dict) -> SerializationHandler:
    """As '__copy__': C++ copies a QtProtobufPrivate::SerializationHandler whole."""
    return SerializationHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::SerializationHandler::SerializationHandler()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-serializationhandler.html
    """
    #  QtProtobufPrivate::SerializationHandler::SerializationHandler()
    self._noteCreation(SerializationHandler, lambda: Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivate20SerializationHandlerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SerializationHandler) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::SerializationHandler::SerializationHandler(const
    QtProtobufPrivate::SerializationHandler &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-serializationhandler.html

    Parameters
    ----------

    other : SerializationHandler
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::SerializationHandler, which stays Python's own.
    """
    #  QtProtobufPrivate::SerializationHandler::SerializationHandler(const
    #      QtProtobufPrivate::SerializationHandler &other)
    self._noteCreation(SerializationHandler, lambda: Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivate20SerializationHandlerC1ERKS0_',
        self._valueOf(other),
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
