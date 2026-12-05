"""
QtPrivate::QSlotObjectBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSlotObjectBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QSlotObjectBase: a plain Python object
  standing in front of one C++ QtPrivate::QSlotObjectBase.

  What exists
  -----------

  Every function of Qt's QtPrivate::QSlotObjectBase that has a ritual and
  that Python can call so far, 5 names in all: 'ref', 'destroyIfLastRef',
  'compare', 'call', 'isImpl'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QtPrivate::QSlotObjectBase that Python
  can read are attributes, 1 in all: 'm_ref'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QSlotObjectBase::~QSlotObjectBase()': the destructor:
    Python never removes a C++ QtPrivate::QSlotObjectBase.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QtPrivate::QSlotObjectBase is created at the first use, not by
    'QtPrivate::QSlotObjectBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QSlotObjectBase.
  """

  #  The enums Qt writes inside QtPrivate::QSlotObjectBase, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Operation(CuteNum):
    """
    The enum 'QtPrivate::QSlotObjectBase::Operation' of Qt, with the 4 names
    Qt gives in it.
    """

    Destroy = Kee[int](0)
    Call = Kee[int](1)
    Compare = Kee[int](2)
    NumOperations = Kee[int](3)

  #  The classes Qt writes inside QtPrivate::QSlotObjectBase, each a class in
  #  here as in C++.

  class Deleter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtPrivate::QSlotObjectBase::Deleter: a plain Python
    object standing in front of one C++ QtPrivate::QSlotObjectBase::Deleter.

    C++ hands a QtPrivate::QSlotObjectBase::Deleter around as a copy, so
    every C++ QtPrivate::QSlotObjectBase::Deleter behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QtPrivate::QSlotObjectBase::Deleter that has a
    ritual and that Python can call so far, 2 names in all: '__call__',
    'cleanup'. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtPrivate::QSlotObjectBase::Deleter::~Deleter()': the destructor:
      Python removes its C++ QtPrivate::QSlotObjectBase::Deleter by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QtPrivate::QSlotObjectBase::Deleter is created at the first
      use, not by 'QtPrivate::QSlotObjectBase::Deleter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtPrivate::QSlotObjectBase::Deleter back gives a
      copy the ritual made for Python, in a new cute
      QtPrivate::QSlotObjectBase::Deleter.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSlotObjectBase = WAIT['QtPrivate.QSlotObjectBase']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QSlotObjectBase)
    @overload(NoneType)
    def cleanup(p: Optional[QSlotObjectBase]) -> None:
      """
      Calls Qt's 'void
      QtPrivate::QSlotObjectBase::Deleter::cleanup(QSlotObjectBase *p)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprivate-qslotobjectbase-deleter.html#cleanup

      Parameters
      ----------

      p : Optional[QSlotObjectBase]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QtPrivate::QSlotObjectBase::Deleter::cleanup(QSlotObjectBase
      #      *p)
      Rituals.callFrom(
          'QtCore',
          'ritual_ZN9QtPrivate15QSlotObjectBase7Deleter7cleanupEPS0_',
          CuteMixin._addressOf(p, 'QtPrivate::QSlotObjectBase'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtPrivate::QSlotObjectBase::Deleter'

    #  Qt's '~QtPrivate::QSlotObjectBase::Deleter()'. Naming it makes this a
    #  value class: Python owns every C++ QtPrivate::QSlotObjectBase::Deleter
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QtPrivate15QSlotObjectBase7DeleterD1Ev'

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

    def __copy__(self) -> Deleter:
      """
      Gives a new QtPrivate::QSlotObjectBase::Deleter made by Qt's copy
      constructor: a C++ QtPrivate::QSlotObjectBase::Deleter of its own,
      which Python owns, holding what this one holds.
      """
      return QSlotObjectBase.Deleter(self)

    def __deepcopy__(self, memo: dict) -> Deleter:
      """As '__copy__': C++ copies a QtPrivate::QSlotObjectBase::Deleter whole."""
      return QSlotObjectBase.Deleter(self)

    @overload(QSlotObjectBase)
    @overload(NoneType)
    def __call__(self, p: Optional[QSlotObjectBase]) -> None:
      """
      Calls Qt's 'void
      QtPrivate::QSlotObjectBase::Deleter::operator()(QSlotObjectBase *p)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprivate-qslotobjectbase-deleter.html

      Parameters
      ----------

      p : Optional[QSlotObjectBase]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QtPrivate::QSlotObjectBase::Deleter::operator()(QSlotObjectBase
      #      *p) const
      self.uglySide.call(
          'ritual_ZNK9QtPrivate15QSlotObjectBase7DeleterclEPS0_',
          self._addressOf(p, 'QtPrivate::QSlotObjectBase'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtPrivate::QSlotObjectBase::Deleter::Deleter()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprivate-qslotobjectbase-deleter.html#Deleter
      """
      #  QtPrivate::QSlotObjectBase::Deleter::Deleter()
      self._noteCreation(QSlotObjectBase.Deleter, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QtPrivate15QSlotObjectBase7DeleterC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSlotObjectBase.Deleter) -> None:
      """
      Notes what was given, for Qt's
      'QtPrivate::QSlotObjectBase::Deleter::Deleter(const
      QtPrivate::QSlotObjectBase::Deleter &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprivate-qslotobjectbase-deleter.html#Deleter

      Parameters
      ----------

      other : QSlotObjectBase.Deleter
        Passed on as a value: Qt reads the C++
        QtPrivate::QSlotObjectBase::Deleter, which stays Python's own.
      """
      #  QtPrivate::QSlotObjectBase::Deleter::Deleter(const
      #      QtPrivate::QSlotObjectBase::Deleter &other)
      self._noteCreation(QSlotObjectBase.Deleter, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QtPrivate15QSlotObjectBase7DeleterC1ERKS1_',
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
  __qt_class__ = 'QtPrivate::QSlotObjectBase'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QSlotObjectBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_ref = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ref.GET
  def _getM_ref(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QtPrivate::QSlotObjectBase::m_ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtPrivate::QSlotObjectBase. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QtPrivate::QSlotObjectBase::m_ref
    address = self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_get_9QtPrivate15QSlotObjectBase5m_ref',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @overload(int)
  @overload(NoneType)
  def isImpl(self, f: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QSlotObjectBase::isImpl(ImplFn f) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#isImpl

    Parameters
    ----------

    f : Optional[int]
      The address of a 'void (*)(int, QtPrivate::QSlotObjectBase *, QObject
      *, void **, bool *)', which no cute class stands for, as a number: an
      int, passed on as it is. None is passed on as no address.
    """
    #  bool QtPrivate::QSlotObjectBase::isImpl(ImplFn f) const
    return self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_ZNK9QtPrivate15QSlotObjectBase6isImplEPFviPS0_P7QObjectPPvP'
        'bE',
        f,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ref.SET
  def _setM_ref(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QtPrivate::QSlotObjectBase::m_ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('m_ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QtPrivate::QSlotObjectBase::m_ref
    self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_set_9QtPrivate15QSlotObjectBase5m_ref',
        self._valueOf(value),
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

  @overload(int)
  @overload(NoneType)
  def __init__(self, fn: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QSlotObjectBase::QSlotObjectBase(ImplFn fn)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#QSlotObjectBase

    Parameters
    ----------

    fn : Optional[int]
      The address of a 'void (*)(int, QtPrivate::QSlotObjectBase *, QObject
      *, void **, bool *)', which no cute class stands for, as a number: an
      int, passed on as it is. None is passed on as no address.
    """
    #  QtPrivate::QSlotObjectBase::QSlotObjectBase(ImplFn fn)
    self._noteCreation(QSlotObjectBase, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate15QSlotObjectBaseC1EPFviPS0_P7QObjectPPvPbE',
        fn,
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

  def ref(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QSlotObjectBase::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#ref
    """
    #  bool QtPrivate::QSlotObjectBase::ref()
    return self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_ZN9QtPrivate15QSlotObjectBase3refEv',
    )

  def destroyIfLastRef(self) -> None:
    """
    Calls Qt's 'void QtPrivate::QSlotObjectBase::destroyIfLastRef()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#destroyIfLastRef
    """
    #  void QtPrivate::QSlotObjectBase::destroyIfLastRef()
    self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_ZN9QtPrivate15QSlotObjectBase16destroyIfLastRefEv',
    )

  @overload(object)
  def compare(self, a: object) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QSlotObjectBase::compare(void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#compare

    Parameters
    ----------

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QtPrivate::QSlotObjectBase::compare(void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_ZN9QtPrivate15QSlotObjectBase7compareEPPv',
        a[0],
    )

  @overload(QObject, object)
  @overload(NoneType, object)
  def call(self, r: Optional[QObject], a: object) -> None:
    """
    Calls Qt's 'void QtPrivate::QSlotObjectBase::call(QObject *r, void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qslotobjectbase.html#call

    Parameters
    ----------

    r : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtPrivate::QSlotObjectBase::call(QObject *r, void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    self._callAs(
        'QtPrivate::QSlotObjectBase',
        'ritual_ZN9QtPrivate15QSlotObjectBase4callEP7QObjectPPv',
        self._addressOf(r, 'QObject'), a[0],
    )
