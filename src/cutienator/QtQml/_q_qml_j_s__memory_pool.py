"""
QQmlJS::MemoryPool binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsmemorypool_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlJS::MemoryPool to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class MemoryPool(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::MemoryPool: a plain Python object standing in
  front of one C++ QQmlJS::MemoryPool.

  What exists
  -----------

  Every function of Qt's QQmlJS::MemoryPool that has a ritual and that Python
  can call so far, 4 names in all: 'allocate', 'reset', 'newString',
  'allocate_helper'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::MemoryPool that Python can read are
  attributes, 5 in all: '_allocatedBlocks', '_blockCount', '_ptr', '_end',
  'strings'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::MemoryPool::~MemoryPool()': the destructor: Python never
    removes a C++ QQmlJS::MemoryPool.
  - Qt's 'writes the data member char * QQmlJS::MemoryPool::_ptr': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member char * QQmlJS::MemoryPool::_end': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 4 forbidden; 2 a template.

  What to expect
  --------------

  - The C++ QQmlJS::MemoryPool is created at the first use, not by
    'QQmlJS::MemoryPool(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::MemoryPool.
  - Each name of Qt's QQmlJS::MemoryPool that has no cute function yet,
    'New', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::MemoryPool'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::MemoryPool, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _allocatedBlocks = Field()
  _blockCount = Field()
  _ptr = Field()
  _end = Field()
  strings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_allocatedBlocks.GET
  def _getAllocatedBlocks(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::MemoryPool::_allocatedBlocks'.
    """
    #  reads the data member int QQmlJS::MemoryPool::_allocatedBlocks
    return self.uglySide.call(
        'ritual_get_6QQmlJS10MemoryPool16_allocatedBlocks',
    )

  @_blockCount.GET
  def _getBlockCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::MemoryPool::_blockCount'.
    """
    #  reads the data member int QQmlJS::MemoryPool::_blockCount
    return self.uglySide.call('ritual_get_6QQmlJS10MemoryPool11_blockCount')

  @_ptr.GET
  def _getPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QQmlJS::MemoryPool::_ptr'.
    """
    #  reads the data member char * QQmlJS::MemoryPool::_ptr
    return self.uglySide.call('ritual_get_6QQmlJS10MemoryPool4_ptr')

  @_end.GET
  def _getEnd(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QQmlJS::MemoryPool::_end'.
    """
    #  reads the data member char * QQmlJS::MemoryPool::_end
    return self.uglySide.call('ritual_get_6QQmlJS10MemoryPool4_end')

  @strings.GET
  def _getStrings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJS::MemoryPool::strings' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJS::MemoryPool. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQmlJS::MemoryPool::strings
    address = self.uglySide.call('ritual_get_6QQmlJS10MemoryPool7strings')
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_allocatedBlocks.SET
  def _setAllocatedBlocks(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::MemoryPool::_allocatedBlocks'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_allocatedBlocks', value, int)
    #  writes the data member int QQmlJS::MemoryPool::_allocatedBlocks
    self.uglySide.call(
        'ritual_set_6QQmlJS10MemoryPool16_allocatedBlocks', value,
    )

  @_blockCount.SET
  def _setBlockCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::MemoryPool::_blockCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_blockCount', value, int)
    #  writes the data member int QQmlJS::MemoryPool::_blockCount
    self.uglySide.call('ritual_set_6QQmlJS10MemoryPool11_blockCount', value)

  @strings.SET
  def _setStrings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJS::MemoryPool::strings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('strings', value, QStringList)
    #  writes the data member QStringList QQmlJS::MemoryPool::strings
    self.uglySide.call(
        'ritual_set_6QQmlJS10MemoryPool7strings', self._valueOf(value),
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
    Notes what was given, for Qt's 'QQmlJS::MemoryPool::MemoryPool()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-memorypool.html#MemoryPool
    """
    #  QQmlJS::MemoryPool::MemoryPool()
    self._noteCreation(MemoryPool, lambda: Rituals.call(
        'ritual_ZN6QQmlJS10MemoryPoolC1Ev',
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

  @overload(int)
  def allocate(self, size: int) -> Optional[int]:
    """
    Calls Qt's 'void *QQmlJS::MemoryPool::allocate(size_t size)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-memorypool.html#allocate

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QQmlJS::MemoryPool::allocate(size_t size)
    return self.uglySide.call(
        'ritual_ZN6QQmlJS10MemoryPool8allocateEm', size,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQmlJS::MemoryPool::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-memorypool.html#reset
    """
    #  void QQmlJS::MemoryPool::reset()
    self.uglySide.call('ritual_ZN6QQmlJS10MemoryPool5resetEv')

  @overload(str)
  def newString(self, string: str) -> str:
    """
    Calls Qt's 'QStringView QQmlJS::MemoryPool::newString(QString string)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-memorypool.html#newString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QQmlJS::MemoryPool::newString(QString string)
    return self.uglySide.call(
        'ritual_ZN6QQmlJS10MemoryPool9newStringE7QString', string,
    )

  @overload(int)
  def allocate_helper(self, size: int) -> Optional[int]:
    """
    Calls Qt's 'void *QQmlJS::MemoryPool::allocate_helper(size_t size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-memorypool.html#allocate_helper

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QQmlJS::MemoryPool::allocate_helper(size_t size)
    return self.uglySide.call(
        'ritual_ZN6QQmlJS10MemoryPool15allocate_helperEm', size,
    )

  @staticmethod
  def New(*__, **_) -> Never:
    """
    Qt's 'QQmlJS::MemoryPool::New': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlJS.MemoryPool.New' has no cute function yet. Qt's "
        "'QQmlJS::MemoryPool::New': a template: a pattern and no single "
        "function.")
