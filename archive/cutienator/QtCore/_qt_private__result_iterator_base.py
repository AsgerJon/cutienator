"""
QtPrivate::ResultIteratorBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qresultstore.h, Qt 6.12.0. Changes made here are lost, save
#  'pointer', 'value', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never


class ResultIteratorBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ResultIteratorBase: a plain Python object
  standing in front of one C++ QtPrivate::ResultIteratorBase.

  C++ hands a QtPrivate::ResultIteratorBase around as a copy, so every C++
  QtPrivate::ResultIteratorBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::ResultIteratorBase that has a ritual and
  that Python can call so far, 9 names in all: 'vectorIndex', 'resultIndex',
  'batchSize', 'batchedAdvance', 'isVector', 'canIncrementVectorIndex',
  'isValid', '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QtPrivate::ResultIteratorBase that
  Python can read are attributes, 1 in all: 'm_vectorIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ResultIteratorBase::ResultIteratorBase(QMap<int,
    ResultItem>::const_iterator _mapIterator, int _vectorIndex)': takes an
    iterator of C++, 'QMap<int, QtPrivate::ResultItem>::const_iterator',
    which has no cute class: '__iter__' goes through the elements where the
    class has 'at' and 'size'.
  - Qt's 'ResultIteratorBase QtPrivate::ResultIteratorBase::operator++()': an
    operator Python has no name for.
  - Qt's 'QtPrivate::ResultIteratorBase::~ResultIteratorBase()': the
    destructor: Python removes its C++ QtPrivate::ResultIteratorBase by it,
    and has no other use for it.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 4 a template.

  What to expect
  --------------

  - The C++ QtPrivate::ResultIteratorBase is created at the first use, not by
    'QtPrivate::ResultIteratorBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ResultIteratorBase back gives a copy the
    ritual made for Python, in a new cute QtPrivate::ResultIteratorBase.
  - Qt's templates choosing a type at the call, 'pointer', 'value', are
    written by hand: the type is an argument, as 'value<QUrl>()' is
    'value(QUrl)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ResultIteratorBase'

  #  Qt's '~QtPrivate::ResultIteratorBase()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::ResultIteratorBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18ResultIteratorBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::ResultIteratorBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vectorIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vectorIndex.GET
  def _getM_vectorIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QtPrivate::ResultIteratorBase::m_vectorIndex'.
    """
    #  reads the data member int QtPrivate::ResultIteratorBase::m_vectorIndex
    return self.uglySide.call(
        'ritual_get_9QtPrivate18ResultIteratorBase13m_vectorIndex',
    )

  def vectorIndex(self) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultIteratorBase::vectorIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#vectorIndex
    """
    #  int QtPrivate::ResultIteratorBase::vectorIndex() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase11vectorIndexEv',
    )

  def resultIndex(self) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultIteratorBase::resultIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#resultIndex
    """
    #  int QtPrivate::ResultIteratorBase::resultIndex() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase11resultIndexEv',
    )

  def batchSize(self) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultIteratorBase::batchSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#batchSize
    """
    #  int QtPrivate::ResultIteratorBase::batchSize() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase9batchSizeEv',
    )

  def isVector(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultIteratorBase::isVector() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#isVector
    """
    #  bool QtPrivate::ResultIteratorBase::isVector() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase8isVectorEv',
    )

  def canIncrementVectorIndex(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultIteratorBase::canIncrementVectorIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html
    """
    #  bool QtPrivate::ResultIteratorBase::canIncrementVectorIndex() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase23canIncrementVectorIndexE'
        'v',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultIteratorBase::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#isValid
    """
    #  bool QtPrivate::ResultIteratorBase::isValid() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate18ResultIteratorBase7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vectorIndex.SET
  def _setM_vectorIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtPrivate::ResultIteratorBase::m_vectorIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vectorIndex', value, int)
    #  writes the data member int
    #      QtPrivate::ResultIteratorBase::m_vectorIndex
    self.uglySide.call(
        'ritual_set_9QtPrivate18ResultIteratorBase13m_vectorIndex', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ResultIteratorBase:
    """
    Gives a new QtPrivate::ResultIteratorBase made by Qt's copy constructor:
    a C++ QtPrivate::ResultIteratorBase of its own, which Python owns,
    holding what this one holds.
    """
    return ResultIteratorBase(self)

  def __deepcopy__(self, memo: dict) -> ResultIteratorBase:
    """As '__copy__': C++ copies a QtPrivate::ResultIteratorBase whole."""
    return ResultIteratorBase(self)

  @overload(THIS)
  def __eq__(self, rhs: ResultIteratorBase) -> bool:
    """
    Calls Qt's 'bool operator==(const ResultIteratorBase &lhs, const
    ResultIteratorBase &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#operator==

    Parameters
    ----------

    rhs : ResultIteratorBase
      Passed on as a value: Qt reads the C++ QtPrivate::ResultIteratorBase,
      which stays Python's own.
    """
    #  bool operator==(const ResultIteratorBase &lhs, const
    #      ResultIteratorBase &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateeqERKNS_18ResultIteratorBaseES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: ResultIteratorBase) -> bool:
    """
    Calls Qt's 'bool operator!=(const ResultIteratorBase &lhs, const
    ResultIteratorBase &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#operator!=

    Parameters
    ----------

    rhs : ResultIteratorBase
      Passed on as a value: Qt reads the C++ QtPrivate::ResultIteratorBase,
      which stays Python's own.
    """
    #  bool operator!=(const ResultIteratorBase &lhs, const
    #      ResultIteratorBase &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateneERKNS_18ResultIteratorBaseES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ResultIteratorBase::ResultIteratorBase()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html
    """
    #  QtPrivate::ResultIteratorBase::ResultIteratorBase()
    self._noteCreation(ResultIteratorBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18ResultIteratorBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ResultIteratorBase) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ResultIteratorBase::ResultIteratorBase(const
    QtPrivate::ResultIteratorBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html

    Parameters
    ----------

    other : ResultIteratorBase
      Passed on as a value: Qt reads the C++ QtPrivate::ResultIteratorBase,
      which stays Python's own.
    """
    #  QtPrivate::ResultIteratorBase::ResultIteratorBase(const
    #      QtPrivate::ResultIteratorBase &other)
    self._noteCreation(ResultIteratorBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18ResultIteratorBaseC1ERKS0_',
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

  def batchedAdvance(self) -> None:
    """
    Calls Qt's 'void QtPrivate::ResultIteratorBase::batchedAdvance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultiteratorbase.html#batchedAdvance
    """
    #  void QtPrivate::ResultIteratorBase::batchedAdvance()
    self.uglySide.call(
        'ritual_ZN9QtPrivate18ResultIteratorBase14batchedAdvanceEv',
    )

  #  The numbers of C 'pointer' gives a place of, by their class of
  #  Python (by hand, 2026-12-06).
  __number_places__ = {
      bool: ctypes.c_bool, int: ctypes.c_int, float: ctypes.c_double}

  def _findPlace(self, cls: type) -> int:
    """Gives where the result the iterator is at lies, as Qt's template
    'pointer<T>' finds it: the result item's own, or the element at
    'vectorIndex' of the 'QList<T>' it holds. A QList of Qt 6 is three
    words, the data, where its elements begin, and its size; elements of
    the size of T's QMetaType follow one another. Written by hand."""
    from . import QMetaType, QObject, QtPrivate
    item = QtPrivate.ResultItem._cuteInside(
        self.uglySide.call('ritual_cute_result_item_at'), self)
    place = item.result
    if not item.isVector():
      return place
    word = ctypes.sizeof(ctypes.c_void_p)
    begins = ctypes.c_void_p.from_address(place + word).value
    if isinstance(cls, type) and issubclass(cls, QObject):
      size = word
    else:
      size = QMetaType.fromType(cls).sizeOf()
    return begins + self.vectorIndex() * size

  def pointer(self, cls: type) -> Any:
    """
    Gives the result the iterator is at in place, as Qt's template 'T
    *QtPrivate::ResultIteratorBase::pointer<T>()': 'pointer<QUrl>()' is
    'pointer(QUrl)'. Written by hand: what comes back is a cute object of
    'cls' standing for the result itself, holding the iterator; for bool,
    int and float the 'ctypes' number there; for a QObject class the
    'ctypes.c_void_p' holding its address, as 'T *' is 'QObject **'.

    Raises
    ------

    TypeError
      'cls' is text, bytes, a list or a dict, which Python has no object
      in place for: 'value' gives a copy.
    """
    from . import QObject
    place = self._findPlace(cls)
    if isinstance(cls, type) and issubclass(cls, QObject):
      return ctypes.c_void_p.from_address(place)
    if cls in self.__number_places__:
      return self.__number_places__[cls].from_address(place)
    if cls in (str, bytes, list, dict):
      infoSpec = """Python has no '%s' in place: 'value(%s)' gives a
      copy."""
      info = infoSpec % (cls.__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    return cls._cuteInside(place, self)

  def value(self, cls: type) -> Any:
    """
    Gives a copy of the result the iterator is at, as Qt's template
    'const T &QtPrivate::ResultIteratorBase::value<T>() const':
    'value<QUrl>()' is 'value(QUrl)'. Written by hand: a copy by way of a
    QVariant of T's QMetaType ('QMetaType.fromType'), as 'QVariant.value'
    gives it; for a QObject class the object.
    """
    from . import QMetaType, QObject, QVariant
    place = self._findPlace(cls)
    if isinstance(cls, type) and issubclass(cls, QObject):
      return QObject._cuteAt(ctypes.c_void_p.from_address(place).value)
    metaType = QMetaType.fromType(cls)
    box = QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', metaType.id(), place))
    return box.value(cls)
