"""
QMatchData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcompleter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMatchData to be private: it declares the class in a header it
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
  from . import QIndexMapper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIndexMapper = WAIT['QIndexMapper']


class QMatchData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMatchData: a plain Python object standing in front
  of one C++ QMatchData.

  C++ hands a QMatchData around as a copy, so every C++ QMatchData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMatchData that has a ritual and that Python can
  call so far, 1 name in all: 'isValid'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QMatchData that Python can
  read are attributes, 3 in all: 'indices', 'exactMatchIndex', 'partial'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMatchData::~QMatchData()': the destructor: Python removes its C++
    QMatchData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMatchData is created at the first use, not by 'QMatchData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMatchData back gives a copy the ritual made for
    Python, in a new cute QMatchData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMatchData'

  #  Qt's '~QMatchData()'. Naming it makes this a value class: Python owns
  #  every C++ QMatchData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QMatchDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMatchData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  indices = Field()
  exactMatchIndex = Field()
  partial = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @indices.GET
  def _getIndices(self) -> QIndexMapper:
    """
    Reads Qt's data member 'QIndexMapper QMatchData::indices' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMatchData. It keeps this object alive while it is held.
    """
    #  reads the data member QIndexMapper QMatchData::indices
    address = self.uglySide.call('ritual_get_10QMatchData7indices')
    from . import QIndexMapper
    return QIndexMapper._cuteInside(address, self)

  @exactMatchIndex.GET
  def _getExactMatchIndex(self) -> int:
    """
    Reads Qt's data member 'int QMatchData::exactMatchIndex'.
    """
    #  reads the data member int QMatchData::exactMatchIndex
    return self.uglySide.call('ritual_get_10QMatchData15exactMatchIndex')

  @partial.GET
  def _getPartial(self) -> bool:
    """
    Reads Qt's data member 'bool QMatchData::partial'.
    """
    #  reads the data member bool QMatchData::partial
    return self.uglySide.call('ritual_get_10QMatchData7partial')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMatchData::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmatchdata.html#isValid
    """
    #  bool QMatchData::isValid() const
    return self.uglySide.call('ritual_ZNK10QMatchData7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @indices.SET
  def _setIndices(self, value: QIndexMapper) -> None:
    """
    Writes Qt's data member 'QIndexMapper QMatchData::indices'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QIndexMapper
    if not isinstance(value, QIndexMapper):
      raise TypeException('indices', value, QIndexMapper)
    #  writes the data member QIndexMapper QMatchData::indices
    self.uglySide.call(
        'ritual_set_10QMatchData7indices', self._valueOf(value),
    )

  @exactMatchIndex.SET
  def _setExactMatchIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMatchData::exactMatchIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('exactMatchIndex', value, int)
    #  writes the data member int QMatchData::exactMatchIndex
    self.uglySide.call('ritual_set_10QMatchData15exactMatchIndex', value)

  @partial.SET
  def _setPartial(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMatchData::partial'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('partial', value, bool)
    #  writes the data member bool QMatchData::partial
    self.uglySide.call('ritual_set_10QMatchData7partial', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMatchData:
    """
    Gives a new QMatchData made by Qt's copy constructor: a C++ QMatchData of
    its own, which Python owns, holding what this one holds.
    """
    return QMatchData(self)

  def __deepcopy__(self, memo: dict) -> QMatchData:
    """As '__copy__': C++ copies a QMatchData whole."""
    return QMatchData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMatchData::QMatchData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatchdata.html#QMatchData
    """
    #  QMatchData::QMatchData()
    self._noteCreation(QMatchData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QMatchDataC1Ev',
    ))

  @overload(QIndexMapper, int, bool)
  def __init__(self, indices: QIndexMapper, em: int, p: bool) -> None:
    """
    Notes what was given, for Qt's 'QMatchData::QMatchData(const QIndexMapper
    &indices, int em, bool p)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatchdata.html#QMatchData

    Parameters
    ----------

    indices : QIndexMapper
      Passed on as a value: Qt reads the C++ QIndexMapper, which stays
      Python's own.

    em : int
      Passed on as it is.

    p : bool
      Passed on as it is.
    """
    #  QMatchData::QMatchData(const QIndexMapper &indices, int em, bool p)
    self._noteCreation(QMatchData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QMatchDataC1ERK12QIndexMapperib',
        self._valueOf(indices), em, p,
    ))

  @overload(THIS)
  def __init__(self, other: QMatchData) -> None:
    """
    Notes what was given, for Qt's 'QMatchData::QMatchData(const QMatchData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmatchdata.html#QMatchData

    Parameters
    ----------

    other : QMatchData
      Passed on as a value: Qt reads the C++ QMatchData, which stays Python's
      own.
    """
    #  QMatchData::QMatchData(const QMatchData &other)
    self._noteCreation(QMatchData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QMatchDataC1ERKS_', self._valueOf(other),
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
