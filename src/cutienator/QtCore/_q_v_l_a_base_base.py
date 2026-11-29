"""
QVLABaseBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qvarlengtharray.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QVLABaseBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVLABaseBase: a plain Python object standing in front
  of one C++ QVLABaseBase.

  What exists
  -----------

  Every function of Qt's QVLABaseBase that has a ritual and that Python can
  call so far, 4 names in all: 'verify', 'capacity', 'size', 'empty'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QVLABaseBase that Python can read are attributes, 2 in all: 'a', 's'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVLABaseBase::~QVLABaseBase()': the destructor: Python never
    removes a C++ QVLABaseBase.
  - Qt's 'QVLABaseBase::QVLABaseBase(QVLABaseBase &&a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVLABaseBase &QVLABaseBase::operator=(const QVLABaseBase &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVLABaseBase &QVLABaseBase::operator=(QVLABaseBase &&a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'reads the data member void * QVLABaseBase::ptr': gives 'void',
    which has no cute class yet.

  What to expect
  --------------

  - The C++ QVLABaseBase is created at the first use, not by
    'QVLABaseBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVLABaseBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVLABaseBase'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVLABaseBase, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  a = Field()
  s = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @a.GET
  def _getA(self) -> int:
    """
    Reads Qt's data member 'qsizetype QVLABaseBase::a'.
    """
    #  reads the data member qsizetype QVLABaseBase::a
    return self.uglySide.call('ritual_get_12QVLABaseBase1a')

  @s.GET
  def _getS(self) -> int:
    """
    Reads Qt's data member 'qsizetype QVLABaseBase::s'.
    """
    #  reads the data member qsizetype QVLABaseBase::s
    return self.uglySide.call('ritual_get_12QVLABaseBase1s')

  def capacity(self) -> int:
    """
    Calls Qt's 'size_type QVLABaseBase::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#capacity
    """
    #  size_type QVLABaseBase::capacity() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase8capacityEv')

  def size(self) -> int:
    """
    Calls Qt's 'size_type QVLABaseBase::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#size
    """
    #  size_type QVLABaseBase::size() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase4sizeEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QVLABaseBase::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#empty
    """
    #  bool QVLABaseBase::empty() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase5emptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @a.SET
  def _setA(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QVLABaseBase::a'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('a', value, int)
    #  writes the data member qsizetype QVLABaseBase::a
    self.uglySide.call('ritual_set_12QVLABaseBase1a', value)

  @s.SET
  def _setS(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QVLABaseBase::s'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('s', value, int)
    #  writes the data member qsizetype QVLABaseBase::s
    self.uglySide.call('ritual_set_12QVLABaseBase1s', value)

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
    Notes what was given, for Qt's 'QVLABaseBase::QVLABaseBase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#QVLABaseBase
    """
    #  QVLABaseBase::QVLABaseBase()
    self._noteCreation(QVLABaseBase, lambda: Rituals.call(
        'ritual_ZN12QVLABaseBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QVLABaseBase) -> None:
    """
    Notes what was given, for Qt's 'QVLABaseBase::QVLABaseBase(const
    QVLABaseBase &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#QVLABaseBase

    Parameters
    ----------

    a0 : QVLABaseBase
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QVLABaseBase::QVLABaseBase(const QVLABaseBase &a0)
    self._noteCreation(QVLABaseBase, lambda: Rituals.call(
        'ritual_ZN12QVLABaseBaseC1ERKS_', self._addressOf(a0),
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

  @overload()
  @overload(int)
  @overload(int, int)
  def verify(self, pos: int = 0, n: int = 1) -> None:
    """
    Calls Qt's 'void QVLABaseBase::verify(qsizetype pos, qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#verify

    Parameters
    ----------

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QVLABaseBase::verify(qsizetype pos, qsizetype n) const
    self.uglySide.call('ritual_ZNK12QVLABaseBase6verifyExx', pos, n)
