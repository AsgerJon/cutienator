"""
QtPrivate::QMetaTypeInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QMetaTypeInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QMetaTypeInterface: a plain Python object
  standing in front of one C++ QtPrivate::QMetaTypeInterface.

  What exists
  -----------

  No function of Qt's QtPrivate::QMetaTypeInterface yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::QMetaTypeInterface that Python can read are attributes, 5 in
  all: 'revision', 'alignment', 'size', 'flags', 'name'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'reads the data member MetaObjectFn
    QtPrivate::QMetaTypeInterface::metaObjectFn': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member DefaultCtrFn
    QtPrivate::QMetaTypeInterface::defaultCtr': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member CopyCtrFn
    QtPrivate::QMetaTypeInterface::copyCtr': gives a type Python has no way
    to take yet.
  - Qt's 'reads the data member MoveCtrFn
    QtPrivate::QMetaTypeInterface::moveCtr': gives a type Python has no way
    to take yet.
  - Qt's 'reads the data member DtorFn QtPrivate::QMetaTypeInterface::dtor':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member EqualsFn
    QtPrivate::QMetaTypeInterface::equals': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member LessThanFn
    QtPrivate::QMetaTypeInterface::lessThan': gives a type Python has no way
    to take yet.
  - Qt's 'reads the data member DebugStreamFn
    QtPrivate::QMetaTypeInterface::debugStream': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member DataStreamOutFn
    QtPrivate::QMetaTypeInterface::dataStreamOut': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member DataStreamInFn
    QtPrivate::QMetaTypeInterface::dataStreamIn': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member LegacyRegisterOp
    QtPrivate::QMetaTypeInterface::legacyRegisterOp': gives a type Python has
    no way to take yet.

  What to expect
  --------------

  - The C++ QtPrivate::QMetaTypeInterface is created at the first use, not by
    'QtPrivate::QMetaTypeInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QMetaTypeInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QMetaTypeInterface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QMetaTypeInterface, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  revision = Field()
  alignment = Field()
  size = Field()
  flags = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @revision.GET
  def _getRevision(self) -> int:
    """
    Reads Qt's data member 'ushort QtPrivate::QMetaTypeInterface::revision'.
    """
    #  reads the data member ushort QtPrivate::QMetaTypeInterface::revision
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface8revision',
    )

  @alignment.GET
  def _getAlignment(self) -> int:
    """
    Reads Qt's data member 'ushort QtPrivate::QMetaTypeInterface::alignment'.
    """
    #  reads the data member ushort QtPrivate::QMetaTypeInterface::alignment
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface9alignment',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'uint QtPrivate::QMetaTypeInterface::size'.
    """
    #  reads the data member uint QtPrivate::QMetaTypeInterface::size
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface4size',
    )

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'uint QtPrivate::QMetaTypeInterface::flags'.
    """
    #  reads the data member uint QtPrivate::QMetaTypeInterface::flags
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface5flags',
    )

  @name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QtPrivate::QMetaTypeInterface::name'.
    """
    #  reads the data member const char * QtPrivate::QMetaTypeInterface::name
    chars = self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface4name',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @revision.SET
  def _setRevision(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QtPrivate::QMetaTypeInterface::revision'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('revision', value, int)
    #  writes the data member ushort QtPrivate::QMetaTypeInterface::revision
    self.uglySide.call(
        'ritual_set_9QtPrivate18QMetaTypeInterface8revision', value,
    )

  @alignment.SET
  def _setAlignment(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QtPrivate::QMetaTypeInterface::alignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alignment', value, int)
    #  writes the data member ushort QtPrivate::QMetaTypeInterface::alignment
    self.uglySide.call(
        'ritual_set_9QtPrivate18QMetaTypeInterface9alignment', value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QtPrivate::QMetaTypeInterface::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member uint QtPrivate::QMetaTypeInterface::size
    self.uglySide.call(
        'ritual_set_9QtPrivate18QMetaTypeInterface4size', value,
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QtPrivate::QMetaTypeInterface::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member uint QtPrivate::QMetaTypeInterface::flags
    self.uglySide.call(
        'ritual_set_9QtPrivate18QMetaTypeInterface5flags', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QtPrivate::QMetaTypeInterface::name'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member const char *
    #      QtPrivate::QMetaTypeInterface::name
    self.uglySide.call(
        'ritual_set_9QtPrivate18QMetaTypeInterface4name',
        self._bytesOf(value),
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
    'QtPrivate::QMetaTypeInterface::QMetaTypeInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmetatypeinterface.html
    """
    #  QtPrivate::QMetaTypeInterface::QMetaTypeInterface()
    self._noteCreation(QMetaTypeInterface, lambda: Rituals.call(
        'ritual_ZN9QtPrivate18QMetaTypeInterfaceC1Ev',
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
