"""
QtPrivate::ReadWriteExtra binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QtPrivate::ReadWriteExtra to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ReadWriteExtra(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ReadWriteExtra: a plain Python object
  standing in front of one C++ QtPrivate::ReadWriteExtra.

  C++ hands a QtPrivate::ReadWriteExtra around as a copy, so every C++
  QtPrivate::ReadWriteExtra behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::ReadWriteExtra yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::ReadWriteExtra that Python can read are attributes, 4 in all:
  'totalProcessed', 'spanIndex', 'spanOffset', 'numSpans'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ReadWriteExtra::~ReadWriteExtra()': the destructor:
    Python removes its C++ QtPrivate::ReadWriteExtra by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtPrivate::ReadWriteExtra is created at the first use, not by
    'QtPrivate::ReadWriteExtra(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ReadWriteExtra back gives a copy the
    ritual made for Python, in a new cute QtPrivate::ReadWriteExtra.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ReadWriteExtra'

  #  Qt's '~QtPrivate::ReadWriteExtra()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::ReadWriteExtra behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate14ReadWriteExtraD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::ReadWriteExtra, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  totalProcessed = Field()
  spanIndex = Field()
  spanOffset = Field()
  numSpans = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalProcessed.GET
  def _getTotalProcessed(self) -> int:
    """
    Reads Qt's data member 'qint64
    QtPrivate::ReadWriteExtra::totalProcessed'.
    """
    #  reads the data member qint64 QtPrivate::ReadWriteExtra::totalProcessed
    return self.uglySide.call(
        'ritual_get_9QtPrivate14ReadWriteExtra14totalProcessed',
    )

  @spanIndex.GET
  def _getSpanIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtPrivate::ReadWriteExtra::spanIndex'.
    """
    #  reads the data member qsizetype QtPrivate::ReadWriteExtra::spanIndex
    return self.uglySide.call(
        'ritual_get_9QtPrivate14ReadWriteExtra9spanIndex',
    )

  @spanOffset.GET
  def _getSpanOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtPrivate::ReadWriteExtra::spanOffset'.
    """
    #  reads the data member qsizetype QtPrivate::ReadWriteExtra::spanOffset
    return self.uglySide.call(
        'ritual_get_9QtPrivate14ReadWriteExtra10spanOffset',
    )

  @numSpans.GET
  def _getNumSpans(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtPrivate::ReadWriteExtra::numSpans'.
    """
    #  reads the data member qsizetype QtPrivate::ReadWriteExtra::numSpans
    return self.uglySide.call(
        'ritual_get_9QtPrivate14ReadWriteExtra8numSpans',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalProcessed.SET
  def _setTotalProcessed(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QtPrivate::ReadWriteExtra::totalProcessed'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalProcessed', value, int)
    #  writes the data member qint64
    #      QtPrivate::ReadWriteExtra::totalProcessed
    self.uglySide.call(
        'ritual_set_9QtPrivate14ReadWriteExtra14totalProcessed', value,
    )

  @spanIndex.SET
  def _setSpanIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QtPrivate::ReadWriteExtra::spanIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spanIndex', value, int)
    #  writes the data member qsizetype QtPrivate::ReadWriteExtra::spanIndex
    self.uglySide.call(
        'ritual_set_9QtPrivate14ReadWriteExtra9spanIndex', value,
    )

  @spanOffset.SET
  def _setSpanOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QtPrivate::ReadWriteExtra::spanOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spanOffset', value, int)
    #  writes the data member qsizetype QtPrivate::ReadWriteExtra::spanOffset
    self.uglySide.call(
        'ritual_set_9QtPrivate14ReadWriteExtra10spanOffset', value,
    )

  @numSpans.SET
  def _setNumSpans(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QtPrivate::ReadWriteExtra::numSpans'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numSpans', value, int)
    #  writes the data member qsizetype QtPrivate::ReadWriteExtra::numSpans
    self.uglySide.call(
        'ritual_set_9QtPrivate14ReadWriteExtra8numSpans', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ReadWriteExtra:
    """
    Gives a new QtPrivate::ReadWriteExtra made by Qt's copy constructor: a
    C++ QtPrivate::ReadWriteExtra of its own, which Python owns, holding what
    this one holds.
    """
    return ReadWriteExtra(self)

  def __deepcopy__(self, memo: dict) -> ReadWriteExtra:
    """As '__copy__': C++ copies a QtPrivate::ReadWriteExtra whole."""
    return ReadWriteExtra(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ReadWriteExtra::ReadWriteExtra()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-readwriteextra.html#ReadWriteExtra
    """
    #  QtPrivate::ReadWriteExtra::ReadWriteExtra()
    self._noteCreation(ReadWriteExtra, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ReadWriteExtraC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ReadWriteExtra) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ReadWriteExtra::ReadWriteExtra(const
    QtPrivate::ReadWriteExtra &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-readwriteextra.html#ReadWriteExtra

    Parameters
    ----------

    other : ReadWriteExtra
      Passed on as a value: Qt reads the C++ QtPrivate::ReadWriteExtra, which
      stays Python's own.
    """
    #  QtPrivate::ReadWriteExtra::ReadWriteExtra(const
    #      QtPrivate::ReadWriteExtra &other)
    self._noteCreation(ReadWriteExtra, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ReadWriteExtraC1ERKS0_',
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
