"""
QV4::WriteBarrier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4writebarrier_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::WriteBarrier to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class WriteBarrier(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::WriteBarrier: a plain Python object standing in
  front of one C++ QV4::WriteBarrier.

  C++ hands a QV4::WriteBarrier around as a copy, so every C++
  QV4::WriteBarrier behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::WriteBarrier that has a ritual and that Python
  can call so far, 2 names in all: 'write', 'write_slowpath'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::WriteBarrier::~WriteBarrier()': the destructor: Python removes
    its C++ QV4::WriteBarrier by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QV4::WriteBarrier is created at the first use, not by
    'QV4::WriteBarrier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::WriteBarrier back gives a copy the ritual made
    for Python, in a new cute QV4::WriteBarrier.
  - Each name of Qt's QV4::WriteBarrier that has no cute function yet,
    'markCustom', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QV4::WriteBarrier, each a class in here as
  #  in C++.

  class HeapObjectWrapperBase(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::WriteBarrier::HeapObjectWrapperBase: a plain
    Python object standing in front of one C++
    QV4::WriteBarrier::HeapObjectWrapperBase.

    C++ hands a QV4::WriteBarrier::HeapObjectWrapperBase around as a copy, so
    every C++ QV4::WriteBarrier::HeapObjectWrapperBase behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::WriteBarrier::HeapObjectWrapperBase that has
    a ritual and that Python can call so far, 1 name in all: 'clear'. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::WriteBarrier::HeapObjectWrapperBase::~HeapObjectWrapperBase()':
      the destructor: Python removes its C++
      QV4::WriteBarrier::HeapObjectWrapperBase by it, and has no other use
      for it.
    - Qt's 'reads the data member PointerWrapper
      QV4::WriteBarrier::HeapObjectWrapperBase::wrapped': gives the enum
      'QV4::WriteBarrier::HeapObjectWrapperBase::PointerWrapper', whose class
      cannot be named here.

    What to expect
    --------------

    - The C++ QV4::WriteBarrier::HeapObjectWrapperBase is created at the
      first use, not by 'QV4::WriteBarrier::HeapObjectWrapperBase(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::WriteBarrier::HeapObjectWrapperBase back gives
      a copy the ritual made for Python, in a new cute
      QV4::WriteBarrier::HeapObjectWrapperBase.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::WriteBarrier::HeapObjectWrapperBase'

    #  Qt's '~QV4::WriteBarrier::HeapObjectWrapperBase()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::WriteBarrier::HeapObjectWrapperBase behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HeapObjectWrapperBase:
      """
      Gives a new QV4::WriteBarrier::HeapObjectWrapperBase made by Qt's copy
      constructor: a C++ QV4::WriteBarrier::HeapObjectWrapperBase of its own,
      which Python owns, holding what this one holds.
      """
      return WriteBarrier.HeapObjectWrapperBase(self)

    def __deepcopy__(self, memo: dict) -> HeapObjectWrapperBase:
      """As '__copy__': C++ copies a QV4::WriteBarrier::HeapObjectWrapperBase whole."""
      return WriteBarrier.HeapObjectWrapperBase(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-writebarrier-heapobjectwrapperbase.html
      """
      #  QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase()
      self._noteCreation(
          WriteBarrier.HeapObjectWrapperBase, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: WriteBarrier.HeapObjectWrapperBase) -> None:
      """
      Notes what was given, for Qt's
      'QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase(const
      QV4::WriteBarrier::HeapObjectWrapperBase &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-writebarrier-heapobjectwrapperbase.html

      Parameters
      ----------

      other : WriteBarrier.HeapObjectWrapperBase
        Passed on as a value: Qt reads the C++
        QV4::WriteBarrier::HeapObjectWrapperBase, which stays Python's own.
      """
      #  QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase(
      #      const QV4::WriteBarrier::HeapObjectWrapperBase &other)
      self._noteCreation(
          WriteBarrier.HeapObjectWrapperBase, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseC1ERKS1_',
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

    def clear(self) -> None:
      """
      Calls Qt's 'void QV4::WriteBarrier::HeapObjectWrapperBase::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-writebarrier-heapobjectwrapperbase.html
      """
      #  void QV4::WriteBarrier::HeapObjectWrapperBase::clear()
      self.uglySide.call(
          'ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBase5clearEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], int)
  @overload(WAIT['QV4.EngineBase'], NoneType, int)
  @overload(NoneType, WAIT['QV4.Heap.Base'], int)
  @overload(NoneType, NoneType, int)
  def write(
      engine: Optional[QV4.EngineBase],
      base: Optional[QV4.Heap.Base],
      value: int,
  ) -> int:
    """
    Calls Qt's 'void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base
    *base, ReturnedValue *slot, ReturnedValue value)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-writebarrier.html#write

    Parameters
    ----------

    engine : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    base : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'slot', in that order.
    """
    #  void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base *base,
    #      ReturnedValue *slot, ReturnedValue value)
    slot = ctypes.c_ulonglong()
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412WriteBarrier5writeEPNS_10EngineBaseEPNS_4Heap4BaseE'
        'Pyy',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(base),
        ctypes.addressof(slot), value,
    )
    return slot.value

  @staticmethod
  @overload(
      WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], object,
      WAIT['QV4.Heap.Base'],
  )
  @overload(WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], object, NoneType)
  @overload(WAIT['QV4.EngineBase'], NoneType, object, WAIT['QV4.Heap.Base'])
  @overload(WAIT['QV4.EngineBase'], NoneType, object, NoneType)
  @overload(NoneType, WAIT['QV4.Heap.Base'], object, WAIT['QV4.Heap.Base'])
  @overload(NoneType, WAIT['QV4.Heap.Base'], object, NoneType)
  @overload(NoneType, NoneType, object, WAIT['QV4.Heap.Base'])
  @overload(NoneType, NoneType, object, NoneType)
  def write(
      engine: Optional[QV4.EngineBase],
      base: Optional[QV4.Heap.Base],
      slot: object,
      value: Optional[QV4.Heap.Base],
  ) -> None:
    """
    Calls Qt's 'void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base
    *base, Heap::Base **slot, Heap::Base *value)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-writebarrier.html#write

    Parameters
    ----------

    engine : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    base : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    value : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base *base,
    #      Heap::Base **slot, Heap::Base *value)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412WriteBarrier5writeEPNS_10EngineBaseEPNS_4Heap4BaseE'
        'PS5_S5_',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(base), slot[0],
        CuteMixin._addressOf(value),
    )

  @staticmethod
  @overload(WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], int)
  @overload(WAIT['QV4.EngineBase'], NoneType, int)
  @overload(NoneType, WAIT['QV4.Heap.Base'], int)
  @overload(NoneType, NoneType, int)
  def write_slowpath(
      engine: Optional[QV4.EngineBase],
      base: Optional[QV4.Heap.Base],
      value: int,
  ) -> int:
    """
    Calls Qt's 'void QV4::WriteBarrier::write_slowpath(EngineBase *engine,
    Heap::Base *base, ReturnedValue *slot, ReturnedValue value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-writebarrier.html#write_slowpath

    Parameters
    ----------

    engine : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    base : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'slot', in that order.
    """
    #  void QV4::WriteBarrier::write_slowpath(EngineBase *engine, Heap::Base
    #      *base, ReturnedValue *slot, ReturnedValue value)
    slot = ctypes.c_ulonglong()
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412WriteBarrier14write_slowpathEPNS_10EngineBaseEPNS_4'
        'Heap4BaseEPyy',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(base),
        ctypes.addressof(slot), value,
    )
    return slot.value

  @staticmethod
  @overload(
      WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], object,
      WAIT['QV4.Heap.Base'],
  )
  @overload(WAIT['QV4.EngineBase'], WAIT['QV4.Heap.Base'], object, NoneType)
  @overload(WAIT['QV4.EngineBase'], NoneType, object, WAIT['QV4.Heap.Base'])
  @overload(WAIT['QV4.EngineBase'], NoneType, object, NoneType)
  @overload(NoneType, WAIT['QV4.Heap.Base'], object, WAIT['QV4.Heap.Base'])
  @overload(NoneType, WAIT['QV4.Heap.Base'], object, NoneType)
  @overload(NoneType, NoneType, object, WAIT['QV4.Heap.Base'])
  @overload(NoneType, NoneType, object, NoneType)
  def write_slowpath(
      engine: Optional[QV4.EngineBase],
      base: Optional[QV4.Heap.Base],
      slot: object,
      value: Optional[QV4.Heap.Base],
  ) -> None:
    """
    Calls Qt's 'void QV4::WriteBarrier::write_slowpath(EngineBase *engine,
    Heap::Base *base, Heap::Base **slot, Heap::Base *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-writebarrier.html#write_slowpath

    Parameters
    ----------

    engine : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    base : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    value : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::WriteBarrier::write_slowpath(EngineBase *engine, Heap::Base
    #      *base, Heap::Base **slot, Heap::Base *value)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412WriteBarrier14write_slowpathEPNS_10EngineBaseEPNS_4'
        'Heap4BaseEPS5_S5_',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(base), slot[0],
        CuteMixin._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::WriteBarrier'

  #  Qt's '~QV4::WriteBarrier()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::WriteBarrier behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412WriteBarrierD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> WriteBarrier:
    """
    Gives a new QV4::WriteBarrier made by Qt's copy constructor: a C++
    QV4::WriteBarrier of its own, which Python owns, holding what this one
    holds.
    """
    return WriteBarrier(self)

  def __deepcopy__(self, memo: dict) -> WriteBarrier:
    """As '__copy__': C++ copies a QV4::WriteBarrier whole."""
    return WriteBarrier(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::WriteBarrier::WriteBarrier()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-writebarrier.html#WriteBarrier
    """
    #  QV4::WriteBarrier::WriteBarrier()
    self._noteCreation(WriteBarrier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412WriteBarrierC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: WriteBarrier) -> None:
    """
    Notes what was given, for Qt's 'QV4::WriteBarrier::WriteBarrier(const
    QV4::WriteBarrier &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-writebarrier.html#WriteBarrier

    Parameters
    ----------

    other : WriteBarrier
      Passed on as a value: Qt reads the C++ QV4::WriteBarrier, which stays
      Python's own.
    """
    #  QV4::WriteBarrier::WriteBarrier(const QV4::WriteBarrier &other)
    self._noteCreation(WriteBarrier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412WriteBarrierC1ERKS0_', self._valueOf(other),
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
  def markCustom(*__, **_) -> Never:
    """
    Qt's 'QV4::WriteBarrier::markCustom': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QV4.WriteBarrier.markCustom' has no cute function yet. Qt's "
        "'QV4::WriteBarrier::markCustom': a template: a pattern and no "
        "single function.")
