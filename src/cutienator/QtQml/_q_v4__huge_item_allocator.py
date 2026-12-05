"""
QV4::HugeItemAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::HugeItemAllocator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class HugeItemAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::HugeItemAllocator: a plain Python object
  standing in front of one C++ QV4::HugeItemAllocator.

  C++ hands a QV4::HugeItemAllocator around as a copy, so every C++
  QV4::HugeItemAllocator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::HugeItemAllocator that has a ritual and that
  Python can call so far, 2 names in all: 'resetBlackBits', 'usedMem'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QV4::HugeItemAllocator that Python can read are attributes, 1 in all:
  'engine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::HugeItemAllocator::~HugeItemAllocator()': the destructor:
    Python removes its C++ QV4::HugeItemAllocator by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QV4::HugeItemAllocator is created at the first use, not by
    'QV4::HugeItemAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::HugeItemAllocator back gives a copy the ritual
    made for Python, in a new cute QV4::HugeItemAllocator.
  - Each name of Qt's QV4::HugeItemAllocator that has no cute function yet,
    'allocate', 'freeAll', 'sweep', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QV4::HugeItemAllocator, each a class in
  #  here as in C++.

  class HugeChunk(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::HugeItemAllocator::HugeChunk: a plain Python
    object standing in front of one C++ QV4::HugeItemAllocator::HugeChunk.

    C++ hands a QV4::HugeItemAllocator::HugeChunk around as a copy, so every
    C++ QV4::HugeItemAllocator::HugeChunk behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::HugeItemAllocator::HugeChunk yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::HugeItemAllocator::HugeChunk that Python can read are attributes, 2
    in all: 'chunk', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::HugeItemAllocator::HugeChunk::~HugeChunk()': the destructor:
      Python removes its C++ QV4::HugeItemAllocator::HugeChunk by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QV4::HugeItemAllocator::HugeChunk is created at the first use,
      not by 'QV4::HugeItemAllocator::HugeChunk(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::HugeItemAllocator::HugeChunk back gives a copy
      the ritual made for Python, in a new cute
      QV4::HugeItemAllocator::HugeChunk.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::HugeItemAllocator::HugeChunk'

    #  Qt's '~QV4::HugeItemAllocator::HugeChunk()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::HugeItemAllocator::HugeChunk
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV417HugeItemAllocator9HugeChunkD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::HugeItemAllocator::HugeChunk, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    chunk = Field()
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @chunk.GET
    def _getChunk(self) -> Optional[QV4.Chunk]:
      """
      Reads Qt's data member 'QV4::Chunk *
      QV4::HugeItemAllocator::HugeChunk::chunk'.
      """
      #  reads the data member Chunk *
      #      QV4::HugeItemAllocator::HugeChunk::chunk
      address = self.uglySide.call(
          'ritual_get_3QV417HugeItemAllocator9HugeChunk5chunk',
      )
      return QV4.Chunk._cuteAt(address)

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::HugeItemAllocator::HugeChunk::size'.
      """
      #  reads the data member size_t QV4::HugeItemAllocator::HugeChunk::size
      return self.uglySide.call(
          'ritual_get_3QV417HugeItemAllocator9HugeChunk4size',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @chunk.SET
    def _setChunk(self, value: QV4.Chunk) -> None:
      """
      Writes Qt's data member 'QV4::Chunk *
      QV4::HugeItemAllocator::HugeChunk::chunk'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QV4.Chunk, NoneType)):
        raise TypeException('chunk', value, QV4.Chunk, NoneType)
      #  writes the data member Chunk *
      #      QV4::HugeItemAllocator::HugeChunk::chunk
      self.uglySide.call(
          'ritual_set_3QV417HugeItemAllocator9HugeChunk5chunk',
          self._addressOf(value),
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::HugeItemAllocator::HugeChunk::size'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member size_t
      #      QV4::HugeItemAllocator::HugeChunk::size
      self.uglySide.call(
          'ritual_set_3QV417HugeItemAllocator9HugeChunk4size', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HugeChunk:
      """
      Gives a new QV4::HugeItemAllocator::HugeChunk made by Qt's copy
      constructor: a C++ QV4::HugeItemAllocator::HugeChunk of its own, which
      Python owns, holding what this one holds.
      """
      return HugeItemAllocator.HugeChunk(self)

    def __deepcopy__(self, memo: dict) -> HugeChunk:
      """As '__copy__': C++ copies a QV4::HugeItemAllocator::HugeChunk whole."""
      return HugeItemAllocator.HugeChunk(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::HugeItemAllocator::HugeChunk::HugeChunk()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-hugeitemallocator-hugechunk.html#HugeChunk
      """
      #  QV4::HugeItemAllocator::HugeChunk::HugeChunk()
      self._noteCreation(
          HugeItemAllocator.HugeChunk, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV417HugeItemAllocator9HugeChunkC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: HugeItemAllocator.HugeChunk) -> None:
      """
      Notes what was given, for Qt's
      'QV4::HugeItemAllocator::HugeChunk::HugeChunk(const
      QV4::HugeItemAllocator::HugeChunk &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-hugeitemallocator-hugechunk.html#HugeChunk

      Parameters
      ----------

      other : HugeItemAllocator.HugeChunk
        Passed on as a value: Qt reads the C++
        QV4::HugeItemAllocator::HugeChunk, which stays Python's own.
      """
      #  QV4::HugeItemAllocator::HugeChunk::HugeChunk(const
      #      QV4::HugeItemAllocator::HugeChunk &other)
      self._noteCreation(
          HugeItemAllocator.HugeChunk, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV417HugeItemAllocator9HugeChunkC1ERKS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::HugeItemAllocator'

  #  Qt's '~QV4::HugeItemAllocator()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::HugeItemAllocator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV417HugeItemAllocatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::HugeItemAllocator, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::HugeItemAllocator::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::HugeItemAllocator::engine
    address = self.uglySide.call('ritual_get_3QV417HugeItemAllocator6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  def usedMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::HugeItemAllocator::usedMem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-hugeitemallocator.html#usedMem
    """
    #  size_t QV4::HugeItemAllocator::usedMem() const
    return self.uglySide.call('ritual_ZNK3QV417HugeItemAllocator7usedMemEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::HugeItemAllocator::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine *
    #      QV4::HugeItemAllocator::engine
    self.uglySide.call(
        'ritual_set_3QV417HugeItemAllocator6engine', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HugeItemAllocator:
    """
    Gives a new QV4::HugeItemAllocator made by Qt's copy constructor: a C++
    QV4::HugeItemAllocator of its own, which Python owns, holding what this
    one holds.
    """
    return HugeItemAllocator(self)

  def __deepcopy__(self, memo: dict) -> HugeItemAllocator:
    """As '__copy__': C++ copies a QV4::HugeItemAllocator whole."""
    return HugeItemAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: HugeItemAllocator) -> None:
    """
    Notes what was given, for Qt's
    'QV4::HugeItemAllocator::HugeItemAllocator(const QV4::HugeItemAllocator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-hugeitemallocator.html#HugeItemAllocator

    Parameters
    ----------

    other : HugeItemAllocator
      Passed on as a value: Qt reads the C++ QV4::HugeItemAllocator, which
      stays Python's own.
    """
    #  QV4::HugeItemAllocator::HugeItemAllocator(const QV4::HugeItemAllocator
    #      &other)
    self._noteCreation(HugeItemAllocator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV417HugeItemAllocatorC1ERKS0_',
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

  def resetBlackBits(self) -> None:
    """
    Calls Qt's 'void QV4::HugeItemAllocator::resetBlackBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-hugeitemallocator.html#resetBlackBits
    """
    #  void QV4::HugeItemAllocator::resetBlackBits()
    self.uglySide.call('ritual_ZN3QV417HugeItemAllocator14resetBlackBitsEv')

  @staticmethod
  def allocate(*__, **_) -> Never:
    """
    Qt's 'HeapItem *QV4::HugeItemAllocator::allocate(size_t size)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no member named 'pageSize' in namespace 'WTF'; did
    you mean simply 'pageSize'?.
    """
    raise NotImplementedError(
        "'QV4.HugeItemAllocator.allocate' has no cute function yet. Qt's "
        "'HeapItem *QV4::HugeItemAllocator::allocate(size_t size)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: no member named 'pageSize' in "
        "namespace 'WTF'; did you mean simply 'pageSize'?.")

  @staticmethod
  def freeAll(*__, **_) -> Never:
    """
    Qt's 'void QV4::HugeItemAllocator::freeAll()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'freeHugeChunk'; did you mean 'HugeChunk'?.
    """
    raise NotImplementedError(
        "'QV4.HugeItemAllocator.freeAll' has no cute function yet. Qt's "
        "'void QV4::HugeItemAllocator::freeAll()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'freeHugeChunk'; did you "
        "mean 'HugeChunk'?.")

  @staticmethod
  def sweep(*__, **_) -> Never:
    """
    Qt's 'void QV4::HugeItemAllocator::sweep()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'freeHugeChunk'; did you mean 'HugeChunk'?.
    """
    raise NotImplementedError(
        "'QV4.HugeItemAllocator.sweep' has no cute function yet. Qt's 'void "
        "QV4::HugeItemAllocator::sweep()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'freeHugeChunk'; did you mean "
        "'HugeChunk'?.")
