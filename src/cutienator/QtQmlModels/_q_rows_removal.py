"""
QRowsRemoval binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRowsRemoval to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']


class QRowsRemoval(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRowsRemoval: a plain Python object standing in front
  of one C++ QRowsRemoval.

  C++ hands a QRowsRemoval around as a copy, so every C++ QRowsRemoval behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRowsRemoval that has a ritual and that Python can
  call so far, 1 name in all: 'contains'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QRowsRemoval that Python can
  read are attributes, 3 in all: 'parent_source', 'start', 'end'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRowsRemoval::~QRowsRemoval()': the destructor: Python removes its
    C++ QRowsRemoval by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRowsRemoval is created at the first use, not by
    'QRowsRemoval(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRowsRemoval back gives a copy the ritual made for
    Python, in a new cute QRowsRemoval.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRowsRemoval'

  #  Qt's '~QRowsRemoval()'. Naming it makes this a value class: Python owns
  #  every C++ QRowsRemoval behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QRowsRemovalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRowsRemoval, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  parent_source = Field()
  start = Field()
  end = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent_source.GET
  def _getParent_source(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QRowsRemoval::parent_source' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRowsRemoval. It keeps this object alive while it
    is held.
    """
    #  reads the data member QModelIndex QRowsRemoval::parent_source
    address = self.uglySide.call('ritual_get_12QRowsRemoval13parent_source')
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @start.GET
  def _getStart(self) -> int:
    """
    Reads Qt's data member 'int QRowsRemoval::start'.
    """
    #  reads the data member int QRowsRemoval::start
    return self.uglySide.call('ritual_get_12QRowsRemoval5start')

  @end.GET
  def _getEnd(self) -> int:
    """
    Reads Qt's data member 'int QRowsRemoval::end'.
    """
    #  reads the data member int QRowsRemoval::end
    return self.uglySide.call('ritual_get_12QRowsRemoval3end')

  @overload(QModelIndex, int)
  def contains(self, parent: QModelIndex, row: int) -> bool:
    """
    Calls Qt's 'bool QRowsRemoval::contains(QModelIndex parent, int row)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrowsremoval.html#contains

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    row : int
      Passed on as it is.
    """
    #  bool QRowsRemoval::contains(QModelIndex parent, int row) const
    return self.uglySide.call(
        'ritual_ZNK12QRowsRemoval8containsE11QModelIndexi',
        self._valueOf(parent), row,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent_source.SET
  def _setParent_source(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QRowsRemoval::parent_source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('parent_source', value, QModelIndex)
    #  writes the data member QModelIndex QRowsRemoval::parent_source
    self.uglySide.call(
        'ritual_set_12QRowsRemoval13parent_source', self._valueOf(value),
    )

  @start.SET
  def _setStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRowsRemoval::start'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('start', value, int)
    #  writes the data member int QRowsRemoval::start
    self.uglySide.call('ritual_set_12QRowsRemoval5start', value)

  @end.SET
  def _setEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRowsRemoval::end'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('end', value, int)
    #  writes the data member int QRowsRemoval::end
    self.uglySide.call('ritual_set_12QRowsRemoval3end', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRowsRemoval:
    """
    Gives a new QRowsRemoval made by Qt's copy constructor: a C++
    QRowsRemoval of its own, which Python owns, holding what this one holds.
    """
    return QRowsRemoval(self)

  def __deepcopy__(self, memo: dict) -> QRowsRemoval:
    """As '__copy__': C++ copies a QRowsRemoval whole."""
    return QRowsRemoval(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QModelIndex, int, int)
  def __init__(
      self,
      parent_source: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRowsRemoval::QRowsRemoval(const
    QModelIndex &parent_source, int start, int end)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qrowsremoval.html#QRowsRemoval

    Parameters
    ----------

    parent_source : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  QRowsRemoval::QRowsRemoval(const QModelIndex &parent_source, int
    #      start, int end)
    self._noteCreation(QRowsRemoval, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN12QRowsRemovalC1ERK11QModelIndexii',
        self._valueOf(parent_source), start, end,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRowsRemoval::QRowsRemoval()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrowsremoval.html#QRowsRemoval
    """
    #  QRowsRemoval::QRowsRemoval()
    self._noteCreation(QRowsRemoval, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN12QRowsRemovalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRowsRemoval) -> None:
    """
    Notes what was given, for Qt's 'QRowsRemoval::QRowsRemoval(const
    QRowsRemoval &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrowsremoval.html#QRowsRemoval

    Parameters
    ----------

    other : QRowsRemoval
      Passed on as a value: Qt reads the C++ QRowsRemoval, which stays
      Python's own.
    """
    #  QRowsRemoval::QRowsRemoval(const QRowsRemoval &other)
    self._noteCreation(QRowsRemoval, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN12QRowsRemovalC1ERKS_',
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
