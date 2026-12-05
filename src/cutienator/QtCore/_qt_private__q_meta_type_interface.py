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
  QtPrivate::QMetaTypeInterface that Python can read are attributes, 16 in
  all: 'revision', 'alignment', 'size', 'flags', 'metaObjectFn', 'name',
  'defaultCtr', 'copyCtr', 'moveCtr', 'dtor', 'equals', 'lessThan',
  'debugStream', 'dataStreamOut', 'dataStreamIn', 'legacyRegisterOp'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member MetaObjectFn
    QtPrivate::QMetaTypeInterface::metaObjectFn': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member DefaultCtrFn
    QtPrivate::QMetaTypeInterface::defaultCtr': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member CopyCtrFn
    QtPrivate::QMetaTypeInterface::copyCtr': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member MoveCtrFn
    QtPrivate::QMetaTypeInterface::moveCtr': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member DtorFn QtPrivate::QMetaTypeInterface::dtor':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member EqualsFn
    QtPrivate::QMetaTypeInterface::equals': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member LessThanFn
    QtPrivate::QMetaTypeInterface::lessThan': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member DebugStreamFn
    QtPrivate::QMetaTypeInterface::debugStream': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member DataStreamOutFn
    QtPrivate::QMetaTypeInterface::dataStreamOut': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member DataStreamInFn
    QtPrivate::QMetaTypeInterface::dataStreamIn': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member LegacyRegisterOp
    QtPrivate::QMetaTypeInterface::legacyRegisterOp': a data member of a type
    Python has no way to hand over yet.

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
  metaObjectFn = Field()
  name = Field()
  defaultCtr = Field()
  copyCtr = Field()
  moveCtr = Field()
  dtor = Field()
  equals = Field()
  lessThan = Field()
  debugStream = Field()
  dataStreamOut = Field()
  dataStreamIn = Field()
  legacyRegisterOp = Field()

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

  @metaObjectFn.GET
  def _getMetaObjectFn(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::MetaObjectFn
    QtPrivate::QMetaTypeInterface::metaObjectFn'.
    """
    #  reads the data member MetaObjectFn
    #      QtPrivate::QMetaTypeInterface::metaObjectFn
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface12metaObjectFn',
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

  @defaultCtr.GET
  def _getDefaultCtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::DefaultCtrFn
    QtPrivate::QMetaTypeInterface::defaultCtr'.
    """
    #  reads the data member DefaultCtrFn
    #      QtPrivate::QMetaTypeInterface::defaultCtr
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface10defaultCtr',
    )

  @copyCtr.GET
  def _getCopyCtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::CopyCtrFn
    QtPrivate::QMetaTypeInterface::copyCtr'.
    """
    #  reads the data member CopyCtrFn QtPrivate::QMetaTypeInterface::copyCtr
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface7copyCtr',
    )

  @moveCtr.GET
  def _getMoveCtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::MoveCtrFn
    QtPrivate::QMetaTypeInterface::moveCtr'.
    """
    #  reads the data member MoveCtrFn QtPrivate::QMetaTypeInterface::moveCtr
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface7moveCtr',
    )

  @dtor.GET
  def _getDtor(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::DtorFn
    QtPrivate::QMetaTypeInterface::dtor'.
    """
    #  reads the data member DtorFn QtPrivate::QMetaTypeInterface::dtor
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface4dtor',
    )

  @equals.GET
  def _getEquals(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::EqualsFn
    QtPrivate::QMetaTypeInterface::equals'.
    """
    #  reads the data member EqualsFn QtPrivate::QMetaTypeInterface::equals
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface6equals',
    )

  @lessThan.GET
  def _getLessThan(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::LessThanFn
    QtPrivate::QMetaTypeInterface::lessThan'.
    """
    #  reads the data member LessThanFn
    #      QtPrivate::QMetaTypeInterface::lessThan
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface8lessThan',
    )

  @debugStream.GET
  def _getDebugStream(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::DebugStreamFn
    QtPrivate::QMetaTypeInterface::debugStream'.
    """
    #  reads the data member DebugStreamFn
    #      QtPrivate::QMetaTypeInterface::debugStream
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface11debugStream',
    )

  @dataStreamOut.GET
  def _getDataStreamOut(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::DataStreamOutFn
    QtPrivate::QMetaTypeInterface::dataStreamOut'.
    """
    #  reads the data member DataStreamOutFn
    #      QtPrivate::QMetaTypeInterface::dataStreamOut
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface13dataStreamOut',
    )

  @dataStreamIn.GET
  def _getDataStreamIn(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::DataStreamInFn
    QtPrivate::QMetaTypeInterface::dataStreamIn'.
    """
    #  reads the data member DataStreamInFn
    #      QtPrivate::QMetaTypeInterface::dataStreamIn
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface12dataStreamIn',
    )

  @legacyRegisterOp.GET
  def _getLegacyRegisterOp(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::QMetaTypeInterface::LegacyRegisterOp
    QtPrivate::QMetaTypeInterface::legacyRegisterOp'.
    """
    #  reads the data member LegacyRegisterOp
    #      QtPrivate::QMetaTypeInterface::legacyRegisterOp
    return self.uglySide.call(
        'ritual_get_9QtPrivate18QMetaTypeInterface16legacyRegisterOp',
    )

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
    self._noteCreation(QMetaTypeInterface, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18QMetaTypeInterfaceC1Ev',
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
