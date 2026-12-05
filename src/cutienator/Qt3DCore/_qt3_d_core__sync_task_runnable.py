"""
Qt3DCore::SyncTaskRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/task_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DCore::SyncTaskRunnable to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAtomicInt
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAtomicInt = WAIT['QAtomicInt']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SyncTaskRunnable(Qt3DCore.RunnableInterface):
  """
  The cute side of Qt's Qt3DCore::SyncTaskRunnable: a plain Python object
  standing in front of one C++ Qt3DCore::SyncTaskRunnable.

  It is built on the cute 'Qt3DCore::RunnableInterface', as Qt's
  Qt3DCore::SyncTaskRunnable is built on Qt's Qt3DCore::RunnableInterface,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::SyncTaskRunnable that has a ritual and
  that Python can call so far, 8 names in all: 'isRequired', 'run',
  'setPooler', 'setReserved', 'reserved', 'id', 'setId', 'type'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::SyncTaskRunnable that Python can read are attributes, 6 in all:
  'm_func', 'm_arg', 'm_atomicCount', 'm_pooler', 'm_reserved', 'm_id'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::SyncTaskRunnable::~SyncTaskRunnable()': the destructor:
    Python never removes a C++ Qt3DCore::SyncTaskRunnable.
  - Qt's 'writes the data member QAbstractAspectJobManager::JobFunction
    Qt3DCore::SyncTaskRunnable::m_func': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void * Qt3DCore::SyncTaskRunnable::m_arg': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DCore::SyncTaskRunnable is created at the first use, not by
    'Qt3DCore::SyncTaskRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::SyncTaskRunnable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::SyncTaskRunnable'

  #  A C++ Qt3DCore::SyncTaskRunnable Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_SyncTaskRunnable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::SyncTaskRunnable, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_func = Field()
  m_arg = Field()
  m_atomicCount = Field()
  m_pooler = Field()
  m_reserved = Field()
  m_id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_func.GET
  def _getM_func(self) -> Optional[int]:
    """
    Reads Qt's data member 'Qt3DCore::QAbstractAspectJobManager::JobFunction
    Qt3DCore::SyncTaskRunnable::m_func'.
    """
    #  reads the data member QAbstractAspectJobManager::JobFunction
    #      Qt3DCore::SyncTaskRunnable::m_func
    return self.uglySide.call(
        'ritual_get_8Qt3DCore16SyncTaskRunnable6m_func',
    )

  @m_arg.GET
  def _getM_arg(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * Qt3DCore::SyncTaskRunnable::m_arg'.
    """
    #  reads the data member void * Qt3DCore::SyncTaskRunnable::m_arg
    return self.uglySide.call('ritual_get_8Qt3DCore16SyncTaskRunnable5m_arg')

  @m_atomicCount.GET
  def _getM_atomicCount(self) -> Optional[QAtomicInt]:
    """
    Reads Qt's data member 'QAtomicInt *
    Qt3DCore::SyncTaskRunnable::m_atomicCount'.
    """
    #  reads the data member QAtomicInt *
    #      Qt3DCore::SyncTaskRunnable::m_atomicCount
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16SyncTaskRunnable13m_atomicCount',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteAt(address)

  @m_pooler.GET
  def _getM_pooler(self) -> Optional[Qt3DCore.QThreadPooler]:
    """
    Reads Qt's data member 'Qt3DCore::QThreadPooler *
    Qt3DCore::SyncTaskRunnable::m_pooler'.
    """
    #  reads the data member QThreadPooler *
    #      Qt3DCore::SyncTaskRunnable::m_pooler
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16SyncTaskRunnable8m_pooler',
    )
    return Qt3DCore.QThreadPooler._cuteAt(address)

  @m_reserved.GET
  def _getM_reserved(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::SyncTaskRunnable::m_reserved'.
    """
    #  reads the data member bool Qt3DCore::SyncTaskRunnable::m_reserved
    return self.uglySide.call(
        'ritual_get_8Qt3DCore16SyncTaskRunnable10m_reserved',
    )

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int Qt3DCore::SyncTaskRunnable::m_id'.
    """
    #  reads the data member int Qt3DCore::SyncTaskRunnable::m_id
    return self.uglySide.call('ritual_get_8Qt3DCore16SyncTaskRunnable4m_id')

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::SyncTaskRunnable::isRequired() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#isRequired
    """
    #  bool Qt3DCore::SyncTaskRunnable::isRequired() const
    ritual = 'ritual_ZNK8Qt3DCore16SyncTaskRunnable10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore16SyncTaskRunnable10isRequiredEv'
    return self.uglySide.call(ritual)

  def type(self) -> Qt3DCore.RunnableInterface.RunnableType:
    """
    Calls Qt's 'RunnableType Qt3DCore::SyncTaskRunnable::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#type

    Returns
    -------

    Qt3DCore.RunnableInterface.RunnableType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.RunnableInterface.RunnableType(number)' gives.
    """
    #  RunnableType Qt3DCore::SyncTaskRunnable::type() const
    ritual = 'ritual_ZNK8Qt3DCore16SyncTaskRunnable4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore16SyncTaskRunnable4typeEv'
    return Qt3DCore.RunnableInterface.RunnableType(self.uglySide.call(
        ritual,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_atomicCount.SET
  def _setM_atomicCount(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt *
    Qt3DCore::SyncTaskRunnable::m_atomicCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, (QAtomicInt, NoneType)):
      raise TypeException('m_atomicCount', value, QAtomicInt, NoneType)
    #  writes the data member QAtomicInt *
    #      Qt3DCore::SyncTaskRunnable::m_atomicCount
    self.uglySide.call(
        'ritual_set_8Qt3DCore16SyncTaskRunnable13m_atomicCount',
        self._addressOf(value),
    )

  @m_pooler.SET
  def _setM_pooler(self, value: Qt3DCore.QThreadPooler) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QThreadPooler *
    Qt3DCore::SyncTaskRunnable::m_pooler'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QThreadPooler, NoneType)):
      raise TypeException(
          'm_pooler', value, Qt3DCore.QThreadPooler, NoneType)
    #  writes the data member QThreadPooler *
    #      Qt3DCore::SyncTaskRunnable::m_pooler
    self.uglySide.call(
        'ritual_set_8Qt3DCore16SyncTaskRunnable8m_pooler',
        self._addressOf(value),
    )

  @m_reserved.SET
  def _setM_reserved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::SyncTaskRunnable::m_reserved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reserved', value, bool)
    #  writes the data member bool Qt3DCore::SyncTaskRunnable::m_reserved
    self.uglySide.call(
        'ritual_set_8Qt3DCore16SyncTaskRunnable10m_reserved', value,
    )

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DCore::SyncTaskRunnable::m_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int Qt3DCore::SyncTaskRunnable::m_id
    self.uglySide.call('ritual_set_8Qt3DCore16SyncTaskRunnable4m_id', value)

  @overload(WAIT['Qt3DCore.QThreadPooler'])
  @overload(NoneType)
  def setPooler(self, pooler: Optional[Qt3DCore.QThreadPooler]) -> None:
    """
    Calls Qt's 'void Qt3DCore::SyncTaskRunnable::setPooler(QThreadPooler
    *pooler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#setPooler

    Parameters
    ----------

    pooler : Optional[Qt3DCore.QThreadPooler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::SyncTaskRunnable::setPooler(QThreadPooler *pooler)
    ritual = (
        'ritual_ZN8Qt3DCore16SyncTaskRunnable9setPoolerEPNS_13QThreadPooler'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore16SyncTaskRunnable9setPoolerEPNS_13QThread'
          'PoolerE')
    self.uglySide.call(ritual, self._addressOf(pooler))

  @overload(bool)
  def setReserved(self, reserved: bool) -> None:
    """
    Calls Qt's 'void Qt3DCore::SyncTaskRunnable::setReserved(bool reserved)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#setReserved

    Parameters
    ----------

    reserved : bool
      Passed on as it is.
    """
    #  void Qt3DCore::SyncTaskRunnable::setReserved(bool reserved)
    ritual = 'ritual_ZN8Qt3DCore16SyncTaskRunnable11setReservedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16SyncTaskRunnable11setReservedEb'
    self.uglySide.call(ritual, reserved)

  @overload(int)
  def setId(self, id: int) -> None:
    """
    Calls Qt's 'void Qt3DCore::SyncTaskRunnable::setId(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#setId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void Qt3DCore::SyncTaskRunnable::setId(int id)
    ritual = 'ritual_ZN8Qt3DCore16SyncTaskRunnable5setIdEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16SyncTaskRunnable5setIdEi'
    self.uglySide.call(ritual, id)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, object, QAtomicInt)
  @overload(int, object, NoneType)
  @overload(NoneType, object, QAtomicInt)
  @overload(NoneType, object, NoneType)
  def __init__(
      self,
      func: Optional[int],
      arg: object,
      atomicCount: Optional[QAtomicInt],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::SyncTaskRunnable::SyncTaskRunnable(
    QAbstractAspectJobManager::JobFunction func, void *arg, QAtomicInt
    *atomicCount)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#SyncTaskRunnable

    Parameters
    ----------

    func : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    arg : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    atomicCount : Optional[QAtomicInt]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::SyncTaskRunnable::SyncTaskRunnable(
    #      QAbstractAspectJobManager::JobFunction func, void *arg, QAtomicInt
    #      *atomicCount)
    arg = self._memoryOf(arg, None, True)
    self._noteCreation(SyncTaskRunnable, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore16SyncTaskRunnableC1EPFvPvES1_P10QAtomicInt',
        func, arg[0], self._addressOf(atomicCount),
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::SyncTaskRunnable::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#run
    """
    #  void Qt3DCore::SyncTaskRunnable::run()
    ritual = 'ritual_ZN8Qt3DCore16SyncTaskRunnable3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16SyncTaskRunnable3runEv'
    self.uglySide.call(ritual)

  def reserved(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::SyncTaskRunnable::reserved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#reserved
    """
    #  bool Qt3DCore::SyncTaskRunnable::reserved()
    ritual = 'ritual_ZN8Qt3DCore16SyncTaskRunnable8reservedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16SyncTaskRunnable8reservedEv'
    return self.uglySide.call(ritual)

  def id(self) -> int:
    """
    Calls Qt's 'int Qt3DCore::SyncTaskRunnable::id()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-synctaskrunnable.html#id
    """
    #  int Qt3DCore::SyncTaskRunnable::id()
    ritual = 'ritual_ZN8Qt3DCore16SyncTaskRunnable2idEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16SyncTaskRunnable2idEv'
    return self.uglySide.call(ritual)
