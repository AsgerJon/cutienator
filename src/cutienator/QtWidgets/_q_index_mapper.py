"""
QIndexMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcompleter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QIndexMapper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QIndexMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIndexMapper: a plain Python object standing in front
  of one C++ QIndexMapper.

  C++ hands a QIndexMapper around as a copy, so every C++ QIndexMapper behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIndexMapper that has a ritual and that Python can
  call so far, 11 names in all: 'count', '__getitem__', 'indexOf', 'isValid',
  'isEmpty', 'append', 'first', 'last', 'from_', 'to', 'cost'. It can be made
  from Python, in 4 ways; see '__init__'. The data members of Qt's
  QIndexMapper that Python can read are attributes, 4 in all: 'v', 'vector',
  'f', 't'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIndexMapper::~QIndexMapper()': the destructor: Python removes its
    C++ QIndexMapper by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QIndexMapper is created at the first use, not by
    'QIndexMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIndexMapper back gives a copy the ritual made for
    Python, in a new cute QIndexMapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIndexMapper'

  #  Qt's '~QIndexMapper()'. Naming it makes this a value class: Python owns
  #  every C++ QIndexMapper behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QIndexMapperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIndexMapper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  v = Field()
  vector = Field()
  f = Field()
  t = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.GET
  def _getV(self) -> bool:
    """
    Reads Qt's data member 'bool QIndexMapper::v'.
    """
    #  reads the data member bool QIndexMapper::v
    return self.uglySide.call('ritual_get_12QIndexMapper1v')

  @vector.GET
  def _getVector(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QIndexMapper::vector' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QIndexMapper. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> QIndexMapper::vector
    address = self.uglySide.call('ritual_get_12QIndexMapper6vector')
    return QList[int]._cuteInside(address, self)

  @f.GET
  def _getF(self) -> int:
    """
    Reads Qt's data member 'int QIndexMapper::f'.
    """
    #  reads the data member int QIndexMapper::f
    return self.uglySide.call('ritual_get_12QIndexMapper1f')

  @t.GET
  def _getT(self) -> int:
    """
    Reads Qt's data member 'int QIndexMapper::t'.
    """
    #  reads the data member int QIndexMapper::t
    return self.uglySide.call('ritual_get_12QIndexMapper1t')

  def count(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#count
    """
    #  int QIndexMapper::count() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper5countEv')

  @overload(int)
  def indexOf(self, x: int) -> int:
    """
    Calls Qt's 'int QIndexMapper::indexOf(int x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#indexOf

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  int QIndexMapper::indexOf(int x) const
    return self.uglySide.call('ritual_ZNK12QIndexMapper7indexOfEi', x)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QIndexMapper::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#isValid
    """
    #  bool QIndexMapper::isValid() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper7isValidEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QIndexMapper::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#isEmpty
    """
    #  bool QIndexMapper::isEmpty() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper7isEmptyEv')

  def first(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#first
    """
    #  int QIndexMapper::first() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper5firstEv')

  def last(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#last
    """
    #  int QIndexMapper::last() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper4lastEv')

  def from_(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::from() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#from
    """
    #  int QIndexMapper::from() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper4fromEv')

  def to(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::to() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#to
    """
    #  int QIndexMapper::to() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper2toEv')

  def cost(self) -> int:
    """
    Calls Qt's 'int QIndexMapper::cost() const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#cost
    """
    #  int QIndexMapper::cost() const
    return self.uglySide.call('ritual_ZNK12QIndexMapper4costEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.SET
  def _setV(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIndexMapper::v'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('v', value, bool)
    #  writes the data member bool QIndexMapper::v
    self.uglySide.call('ritual_set_12QIndexMapper1v', value)

  @vector.SET
  def _setVector(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QIndexMapper::vector'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('vector', value, QList[int])
    #  writes the data member QList<int> QIndexMapper::vector
    self.uglySide.call(
        'ritual_set_12QIndexMapper6vector', self._valueOf(value),
    )

  @f.SET
  def _setF(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIndexMapper::f'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('f', value, int)
    #  writes the data member int QIndexMapper::f
    self.uglySide.call('ritual_set_12QIndexMapper1f', value)

  @t.SET
  def _setT(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIndexMapper::t'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('t', value, int)
    #  writes the data member int QIndexMapper::t
    self.uglySide.call('ritual_set_12QIndexMapper1t', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIndexMapper:
    """
    Gives a new QIndexMapper made by Qt's copy constructor: a C++
    QIndexMapper of its own, which Python owns, holding what this one holds.
    """
    return QIndexMapper(self)

  def __deepcopy__(self, memo: dict) -> QIndexMapper:
    """As '__copy__': C++ copies a QIndexMapper whole."""
    return QIndexMapper(self)

  @overload(int)
  def __getitem__(self, index: int) -> int:
    """
    Calls Qt's 'int QIndexMapper::operator[](int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#operator[]

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QIndexMapper::operator[](int index) const
    return self.uglySide.call('ritual_ZNK12QIndexMapperixEi', index)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIndexMapper::QIndexMapper()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#QIndexMapper
    """
    #  QIndexMapper::QIndexMapper()
    self._noteCreation(QIndexMapper, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QIndexMapperC1Ev',
    ))

  @overload(int, int)
  def __init__(self, f: int, t: int) -> None:
    """
    Notes what was given, for Qt's 'QIndexMapper::QIndexMapper(int f, int
    t)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#QIndexMapper

    Parameters
    ----------

    f : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  QIndexMapper::QIndexMapper(int f, int t)
    self._noteCreation(QIndexMapper, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QIndexMapperC1Eii', f, t,
    ))

  @overload(QList[int])
  def __init__(self, vec: QList[int]) -> None:
    """
    Notes what was given, for Qt's 'QIndexMapper::QIndexMapper(const
    QList<int> &vec)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#QIndexMapper

    Parameters
    ----------

    vec : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QIndexMapper::QIndexMapper(const QList<int> &vec)
    self._noteCreation(QIndexMapper, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QIndexMapperC1ERK5QListIiE',
        self._valueOf(vec),
    ))

  @overload(THIS)
  def __init__(self, other: QIndexMapper) -> None:
    """
    Notes what was given, for Qt's 'QIndexMapper::QIndexMapper(const
    QIndexMapper &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#QIndexMapper

    Parameters
    ----------

    other : QIndexMapper
      Passed on as a value: Qt reads the C++ QIndexMapper, which stays
      Python's own.
    """
    #  QIndexMapper::QIndexMapper(const QIndexMapper &other)
    self._noteCreation(QIndexMapper, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QIndexMapperC1ERKS_', self._valueOf(other),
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
  def append(self, x: int) -> None:
    """
    Calls Qt's 'void QIndexMapper::append(int x)'.

    Qt's own words: https://doc.qt.io/qt-6/qindexmapper.html#append

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  void QIndexMapper::append(int x)
    self.uglySide.call('ritual_ZN12QIndexMapper6appendEi', x)
