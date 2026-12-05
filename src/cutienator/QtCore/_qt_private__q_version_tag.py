"""
QtPrivate::QVersionTag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qversiontagging.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QVersionTag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QVersionTag: a plain Python object
  standing in front of one C++ QtPrivate::QVersionTag.

  C++ hands a QtPrivate::QVersionTag around as a copy, so every C++
  QtPrivate::QVersionTag behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QVersionTag yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QtPrivate::QVersionTag
  that Python can read are attributes, 2 in all: 'symbol', 'version'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QVersionTag::~QVersionTag()': the destructor: Python
    removes its C++ QtPrivate::QVersionTag by it, and has no other use for
    it.
  - Qt's 'writes the data member const void *
    QtPrivate::QVersionTag::symbol': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::QVersionTag is created at the first use, not by
    'QtPrivate::QVersionTag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QVersionTag back gives a copy the ritual
    made for Python, in a new cute QtPrivate::QVersionTag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QVersionTag'

  #  Qt's '~QtPrivate::QVersionTag()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::QVersionTag behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate11QVersionTagD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QVersionTag, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  symbol = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @symbol.GET
  def _getSymbol(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QtPrivate::QVersionTag::symbol'.
    """
    #  reads the data member const void * QtPrivate::QVersionTag::symbol
    return self.uglySide.call('ritual_get_9QtPrivate11QVersionTag6symbol')

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'quintptr QtPrivate::QVersionTag::version'.
    """
    #  reads the data member quintptr QtPrivate::QVersionTag::version
    return self.uglySide.call('ritual_get_9QtPrivate11QVersionTag7version')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QtPrivate::QVersionTag::version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member quintptr QtPrivate::QVersionTag::version
    self.uglySide.call('ritual_set_9QtPrivate11QVersionTag7version', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVersionTag:
    """
    Gives a new QtPrivate::QVersionTag made by Qt's copy constructor: a C++
    QtPrivate::QVersionTag of its own, which Python owns, holding what this
    one holds.
    """
    return QVersionTag(self)

  def __deepcopy__(self, memo: dict) -> QVersionTag:
    """As '__copy__': C++ copies a QtPrivate::QVersionTag whole."""
    return QVersionTag(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QVersionTag) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::QVersionTag::QVersionTag(const
    QtPrivate::QVersionTag &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qversiontag.html#QVersionTag

    Parameters
    ----------

    other : QVersionTag
      Passed on as a value: Qt reads the C++ QtPrivate::QVersionTag, which
      stays Python's own.
    """
    #  QtPrivate::QVersionTag::QVersionTag(const QtPrivate::QVersionTag
    #      &other)
    self._noteCreation(QVersionTag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate11QVersionTagC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(object, int)
  def __init__(self, sym: object, currentVersion: int) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::QVersionTag::QVersionTag(const
    void *sym, int currentVersion)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qversiontag.html#QVersionTag

    Parameters
    ----------

    sym : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    currentVersion : int
      Passed on as it is.
    """
    #  QtPrivate::QVersionTag::QVersionTag(const void *sym, int
    #      currentVersion)
    sym = self._memoryOf(sym, None, False)
    self._noteCreation(QVersionTag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate11QVersionTagC1EPKvi',
        sym[0], currentVersion,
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
