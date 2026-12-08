"""
QtMetaTypePrivate::QPairVariantInterfaceImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost, save
#  'getFirstImpl', 'getSecondImpl', '_findPairTypes', '_copyPairMember',
#  written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple


class QPairVariantInterfaceImpl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl: a plain
  Python object standing in front of one C++
  QtMetaTypePrivate::QPairVariantInterfaceImpl.

  C++ hands a QtMetaTypePrivate::QPairVariantInterfaceImpl around as a copy,
  so every C++ QtMetaTypePrivate::QPairVariantInterfaceImpl behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl that
  has a ritual and that Python can call so far, 2 names in all: 'first',
  'second'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl that Python
  can read are attributes, 5 in all: '_pair', '_metaType_first',
  '_metaType_second', '_getFirst', '_getSecond'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaTypePrivate::QPairVariantInterfaceImpl::
    ~QPairVariantInterfaceImpl()': the destructor: Python removes its C++
    QtMetaTypePrivate::QPairVariantInterfaceImpl by it, and has no other use
    for it.
  - Qt's 'writes the data member const void *
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QtMetaTypePrivate::QPairVariantInterfaceImpl is created at the
    first use, not by 'QtMetaTypePrivate::QPairVariantInterfaceImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaTypePrivate::QPairVariantInterfaceImpl back
    gives a copy the ritual made for Python, in a new cute
    QtMetaTypePrivate::QPairVariantInterfaceImpl.
  - Qt's templates choosing a type at the call, 'getFirstImpl',
    'getSecondImpl', are written by hand, in Python and on no ritual: the
    type, a pair of C++, is an argument after the others, the tuple of
    its two classes, as 'getFirstImpl<std::pair<int, QString>>(pair,
    dataPtr)' is 'getFirstImpl(pair, dataPtr, (int, str))'. The member is
    copied by its QMetaType. What is no tuple of two classes is refused
    with 'TypeError', and no address with 'ValueError'; neither reaches
    C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaTypePrivate::QPairVariantInterfaceImpl'

  #  Qt's '~QtMetaTypePrivate::QPairVariantInterfaceImpl()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMetaTypePrivate::QPairVariantInterfaceImpl behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  _pair = Field()
  _metaType_first = Field()
  _metaType_second = Field()
  _getFirst = Field()
  _getSecond = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_pair.GET
  def _getPair(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void *
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair'.
    """
    #  reads the data member const void *
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl5_pair',
    )

  @_metaType_first.GET
  def _getMetaType_first(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtMetaTypePrivate::QPairVariantInterfaceImpl. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
    address = self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaTy'
        'pe_first',
    )
    from . import QMetaType
    return QMetaType._cuteInside(address, self)

  @_metaType_second.GET
  def _getMetaType_second(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtMetaTypePrivate::QPairVariantInterfaceImpl. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
    address = self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaTy'
        'pe_second',
    )
    from . import QMetaType
    return QMetaType._cuteInside(address, self)

  @_getFirst.GET
  def _getGetFirst(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst'.
    """
    #  reads the data member getFunc
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl9_getFirs'
        't',
    )

  @_getSecond.GET
  def _getGetSecond(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond'.
    """
    #  reads the data member getFunc
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl10_getSec'
        'ond',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_metaType_first.SET
  def _setMetaType_first(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('_metaType_first', value, QMetaType)
    #  writes the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
    self.uglySide.call(
        'ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaTy'
        'pe_first',
        self._valueOf(value),
    )

  @_metaType_second.SET
  def _setMetaType_second(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('_metaType_second', value, QMetaType)
    #  writes the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
    self.uglySide.call(
        'ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaTy'
        'pe_second',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPairVariantInterfaceImpl:
    """
    Gives a new QtMetaTypePrivate::QPairVariantInterfaceImpl made by Qt's
    copy constructor: a C++ QtMetaTypePrivate::QPairVariantInterfaceImpl of
    its own, which Python owns, holding what this one holds.
    """
    return QPairVariantInterfaceImpl(self)

  def __deepcopy__(self, memo: dict) -> QPairVariantInterfaceImpl:
    """As '__copy__': C++ copies a QtMetaTypePrivate::QPairVariantInterfaceImpl whole."""
    return QPairVariantInterfaceImpl(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html
    """
    #  QtMetaTypePrivate::QPairVariantInterfaceImpl::
    #      QPairVariantInterfaceImpl()
    self._noteCreation(QPairVariantInterfaceImpl, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPairVariantInterfaceImpl) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl(
    const QtMetaTypePrivate::QPairVariantInterfaceImpl &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    other : QPairVariantInterfaceImpl
      Passed on as a value: Qt reads the C++
      QtMetaTypePrivate::QPairVariantInterfaceImpl, which stays Python's own.
    """
    #  QtMetaTypePrivate::QPairVariantInterfaceImpl::
    #      QPairVariantInterfaceImpl(const
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl &other)
    self._noteCreation(QPairVariantInterfaceImpl, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1ERKS0_',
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

  @overload(object)
  def first(self, dataPtr: object) -> None:
    """
    Calls Qt's 'void QtMetaTypePrivate::QPairVariantInterfaceImpl::first(void
    *dataPtr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    dataPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtMetaTypePrivate::QPairVariantInterfaceImpl::first(void
    #      *dataPtr) const
    dataPtr = self._memoryOf(dataPtr, None, True)
    self.uglySide.call(
        'ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl5firstEPv',
        dataPtr[0],
    )

  @overload(object)
  def second(self, dataPtr: object) -> None:
    """
    Calls Qt's 'void
    QtMetaTypePrivate::QPairVariantInterfaceImpl::second(void *dataPtr)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    dataPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtMetaTypePrivate::QPairVariantInterfaceImpl::second(void
    #      *dataPtr) const
    dataPtr = self._memoryOf(dataPtr, None, True)
    self.uglySide.call(
        'ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl6secondEPv',
        dataPtr[0],
    )

  @staticmethod
  @overload(object, object, tuple)
  def getFirstImpl(pair: object, dataPtr: object, types: tuple) -> None:
    """
    Copies the first member of a pair of C++ into a value of its type, as
    Qt's template 'void
    QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl<T>(const
    void *const *pair, void *dataPtr)' does: the function '_getFirst'
    holds the address of, which 'first' calls. 'T' is the type of the
    pair, a 'std::pair' of two types. Python has a tuple for a pair, so
    'T' is the tuple of the two classes, after the two addresses:
    'getFirstImpl<std::pair<int, QString>>(pair, dataPtr)' is
    'getFirstImpl(pair, dataPtr, (int, str))'.

    Written by hand, in Python, on the QMetaType of the member. C++
    assigns the member to the value at 'dataPtr', by what the compiler
    knows of 'T'; here Qt removes the value at 'dataPtr' and puts a copy
    of the member in its place ('QMetaType.destruct' and 'construct'),
    which leaves the same value there.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    pair : object
      Memory Qt reads: where the address of the pair stands, as C++'s
      'const void *const *'. An object with the buffer protocol holding
      that address, as a 'ctypes.c_void_p', a list of the one address, or
      an int, taken as the address the address stands at.

    dataPtr : object
      Memory Qt writes: a value of the type of the first member, as a
      'ctypes.c_int' for an 'int', which is replaced. A writable object
      with the buffer protocol, or an int, taken as its address.

    types : tuple
      The two classes of the pair, first and second: each bool, int (C++'s
      'int'), float, str, bytes, list, dict, a cute class of a value, an
      enum or flags of Qt, one of cutienator's sized numbers, or a QObject
      class, for the address of an object ('QObject *').

    Raises
    ------

    TypeError
      'types' is no tuple of two classes, Qt has no QMetaType of one of
      them (see 'QMetaType.fromType'), or a value of the member cannot be
      copied, which the C++ compiler refuses too.

    ValueError
      An address is None or 0: C++ would read or write at no address.
    """
    found = QPairVariantInterfaceImpl._findPairTypes(types)
    QPairVariantInterfaceImpl._copyPairMember(
        'getFirstImpl', pair, dataPtr, found[0], 0)

  @staticmethod
  @overload(object, object, tuple)
  def getSecondImpl(pair: object, dataPtr: object, types: tuple) -> None:
    """
    Copies the second member of a pair of C++ into a value of its type,
    as Qt's template 'void
    QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl<T>(const
    void *const *pair, void *dataPtr)' does: the function '_getSecond'
    holds the address of, which 'second' calls. As 'getFirstImpl', with
    'T' as the tuple of the two classes of the pair:
    'getSecondImpl<std::pair<int, QString>>(pair, dataPtr)' is
    'getSecondImpl(pair, dataPtr, (int, str))'. Written by hand, in
    Python, on the QMetaTypes of the two members: the first says where in
    the pair the second lies; see '_findPairTypes'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    See 'getFirstImpl' for what is taken and raised; 'dataPtr' holds a
    value of the type of the second member.
    """
    found = QPairVariantInterfaceImpl._findPairTypes(types)
    QPairVariantInterfaceImpl._copyPairMember(
        'getSecondImpl', pair, dataPtr, found[1], found[2])

  @staticmethod
  def _findPairTypes(types: tuple) -> Tuple[Any, Any, int]:
    """Gives what Qt's templates 'getFirstImpl' and 'getSecondImpl' ask
    the compiler of their type 'T', a 'std::pair' of C++, from the two
    classes of Python standing for it: the QMetaType of the first member,
    that of the second, and how many bytes into the pair the second
    lies. A pair is its two members one after the other, so the second
    lies after the first, at the next place its type may stand at
    ('alignOf'); the compilers of Linux, macOS and Windows all lay a
    pair out so. One of cutienator's sized numbers is the number of C++
    of that width and sign, and a QObject class the address of an
    object, 'QObject *'. Written by hand.

    Raises
    ------

    TypeError
      'types' is no tuple of two classes, or Qt has no QMetaType of one
      of them, or cannot copy a value of it."""
    from ..cute import CuteNumber
    from ..cute._signal import QOBJECT_STAR
    from . import QMetaType, QObject
    if len(types) != 2 or not all(isinstance(each, type) for each in types):
      infoSpec = """A pair of C++ is named by its two classes, as
      '(int, str)' for 'std::pair<int, QString>', not by %r."""
      raise TypeError(' '.join((infoSpec % (types,)).split()))
    found = []
    for cls in types:
      if issubclass(cls, CuteNumber) and cls.__qt_type__ is not None:
        metaType = QMetaType(Rituals.callFrom(
            'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode()))
      elif issubclass(cls, QObject):
        metaType = QMetaType(QOBJECT_STAR)
      else:
        metaType = QMetaType.fromType(cls)
      if not metaType.isCopyConstructible() or not metaType.sizeOf():
        infoSpec = """Qt cannot copy a '%s', so no pair of C++ hands one
        over."""
        raise TypeError(' '.join((infoSpec % metaType.name()).split()))
      found.append(metaType)
    step = found[1].alignOf()
    offset = -(-found[0].sizeOf() // step) * step
    return found[0], found[1], offset

  @staticmethod
  def _copyPairMember(
      taker: str,
      pair: object,
      dataPtr: object,
      metaType: Any,
      offset: int,
  ) -> None:
    """Copies the member of a pair of C++ that lies 'offset' bytes into
    it, of the type 'metaType' names, into the value of that type at
    'dataPtr', for the function named 'taker'; 'pair' is where the
    address of the pair stands. Qt removes the value at 'dataPtr' and
    makes a copy of the member in its place; where the member is that
    very value, nothing is done, as C++ assigns a value to itself.
    Written by hand, for 'getFirstImpl' and 'getSecondImpl'.

    Raises
    ------

    ValueError
      An address is None or 0."""
    import ctypes
    pair = CuteMixin._memoryOf(pair, ctypes.c_void_p, False)
    dataPtr = CuteMixin._memoryOf(dataPtr, None, True)
    source = None
    if pair[0]:
      source = ctypes.c_void_p.from_address(pair[0]).value
    if not source or not dataPtr[0]:
      infoSpec = """Qt's 'QPairVariantInterfaceImpl::%s' reads a pair at
      the address 'pair' holds and writes at 'dataPtr', and was given no
      address for one of them."""
      raise ValueError(' '.join((infoSpec % taker).split()))
    source += offset
    if source == dataPtr[0]:
      return
    metaType.destruct(dataPtr[0])
    metaType.construct(dataPtr[0], source)
