"""
QSharedMemoryWin32 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsharedmemory_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSharedMemoryWin32 to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QNativeIpcKey

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QSharedMemoryWin32(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSharedMemoryWin32: a plain Python object standing in
  front of one C++ QSharedMemoryWin32.

  C++ hands a QSharedMemoryWin32 around as a copy, so every C++
  QSharedMemoryWin32 behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSharedMemoryWin32 that has a ritual and that Python
  can call so far, 2 names in all: 'runtimeSupportCheck', 'supports'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSharedMemoryWin32 that Python can read are attributes, 1 in all: 'hand';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSharedMemoryWin32::~QSharedMemoryWin32()': the destructor: Python
    removes its C++ QSharedMemoryWin32 by it, and has no other use for it.
  - Qt's 'writes the data member Qt::HANDLE QSharedMemoryWin32::hand': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSharedMemoryWin32 is created at the first use, not by
    'QSharedMemoryWin32(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSharedMemoryWin32 back gives a copy the ritual made
    for Python, in a new cute QSharedMemoryWin32.
  - Each name of Qt's QSharedMemoryWin32 that has no cute function yet,
    'attach', 'cleanHandle', 'create', 'detach', 'handle', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def runtimeSupportCheck() -> bool:
    """
    Calls Qt's 'bool QSharedMemoryWin32::runtimeSupportCheck()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsharedmemorywin32.html#runtimeSupportCheck
    """
    #  bool QSharedMemoryWin32::runtimeSupportCheck()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSharedMemoryWin3219runtimeSupportCheckEv',
    )

  @staticmethod
  @overload(QNativeIpcKey.Type)
  def supports(type: QNativeIpcKey.Type) -> bool:
    """
    Calls Qt's 'bool QSharedMemoryWin32::supports(QNativeIpcKey::Type type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedmemorywin32.html#supports

    Parameters
    ----------

    type : QNativeIpcKey.Type
      Passed on as its number.
    """
    #  bool QSharedMemoryWin32::supports(QNativeIpcKey::Type type)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QSharedMemoryWin328supportsEN13QNativeIpcKey4TypeE',
        type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSharedMemoryWin32'

  #  Qt's '~QSharedMemoryWin32()'. Naming it makes this a value class: Python
  #  owns every C++ QSharedMemoryWin32 behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSharedMemoryWin32D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSharedMemoryWin32, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hand = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hand.GET
  def _getHand(self) -> Optional[int]:
    """
    Reads Qt's data member 'Qt::HANDLE QSharedMemoryWin32::hand'.
    """
    #  reads the data member Qt::HANDLE QSharedMemoryWin32::hand
    return self.uglySide.call('ritual_get_18QSharedMemoryWin324hand')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSharedMemoryWin32:
    """
    Gives a new QSharedMemoryWin32 made by Qt's copy constructor: a C++
    QSharedMemoryWin32 of its own, which Python owns, holding what this one
    holds.
    """
    return QSharedMemoryWin32(self)

  def __deepcopy__(self, memo: dict) -> QSharedMemoryWin32:
    """As '__copy__': C++ copies a QSharedMemoryWin32 whole."""
    return QSharedMemoryWin32(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSharedMemoryWin32::QSharedMemoryWin32()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsharedmemorywin32.html#QSharedMemoryWin32
    """
    #  QSharedMemoryWin32::QSharedMemoryWin32()
    self._noteCreation(QSharedMemoryWin32, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSharedMemoryWin32C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSharedMemoryWin32) -> None:
    """
    Notes what was given, for Qt's
    'QSharedMemoryWin32::QSharedMemoryWin32(const QSharedMemoryWin32
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsharedmemorywin32.html#QSharedMemoryWin32

    Parameters
    ----------

    other : QSharedMemoryWin32
      Passed on as a value: Qt reads the C++ QSharedMemoryWin32, which stays
      Python's own.
    """
    #  QSharedMemoryWin32::QSharedMemoryWin32(const QSharedMemoryWin32
    #      &other)
    self._noteCreation(QSharedMemoryWin32, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSharedMemoryWin32C1ERKS_',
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

  @staticmethod
  def attach(*__, **_) -> Never:
    """
    Qt's 'bool QSharedMemoryWin32::attach(QSharedMemoryPrivate *self_,
    QSharedMemory::AccessMode mode)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'FILE_MAP_READ'.
    """
    raise NotImplementedError(
        "'QSharedMemoryWin32.attach' has no cute function yet. Qt's 'bool "
        "QSharedMemoryWin32::attach(QSharedMemoryPrivate *self_, "
        "QSharedMemory::AccessMode mode)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'FILE_MAP_READ'.")

  @staticmethod
  def cleanHandle(*__, **_) -> Never:
    """
    Qt's 'bool QSharedMemoryWin32::cleanHandle(QSharedMemoryPrivate *self_)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'CloseHandle'.
    """
    raise NotImplementedError(
        "'QSharedMemoryWin32.cleanHandle' has no cute function yet. Qt's "
        "'bool QSharedMemoryWin32::cleanHandle(QSharedMemoryPrivate "
        "*self_)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'CloseHandle'.")

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'bool QSharedMemoryWin32::create(QSharedMemoryPrivate *self_,
    qsizetype size)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name 'DWORD'.
    """
    raise NotImplementedError(
        "'QSharedMemoryWin32.create' has no cute function yet. Qt's 'bool "
        "QSharedMemoryWin32::create(QSharedMemoryPrivate *self_, qsizetype "
        "size)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'DWORD'.")

  @staticmethod
  def detach(*__, **_) -> Never:
    """
    Qt's 'bool QSharedMemoryWin32::detach(QSharedMemoryPrivate *self_)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'UnmapViewOfFile'.
    """
    raise NotImplementedError(
        "'QSharedMemoryWin32.detach' has no cute function yet. Qt's 'bool "
        "QSharedMemoryWin32::detach(QSharedMemoryPrivate *self_)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'UnmapViewOfFile'.")

  @staticmethod
  def handle(*__, **_) -> Never:
    """
    Qt's 'Qt::HANDLE QSharedMemoryWin32::handle(QSharedMemoryPrivate
    *self_)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'HANDLE'; did you
    mean 'Qt::HANDLE'?.
    """
    raise NotImplementedError(
        "'QSharedMemoryWin32.handle' has no cute function yet. Qt's "
        "'Qt::HANDLE QSharedMemoryWin32::handle(QSharedMemoryPrivate "
        "*self_)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'HANDLE'; did you mean 'Qt::HANDLE'?.")
