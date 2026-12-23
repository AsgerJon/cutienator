"""
QItemSelection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qitemselectionmodel.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__empty_ritual__', written by hand on 2026-12-17, and
#  'contains', '__init__', 'select', written by hand on 2026-12-23, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QItemSelectionModel, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QItemSelectionRange, QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QItemSelectionRange = WAIT['QItemSelectionRange']
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemSelection(QList[QItemSelectionRange]):
  """
  The cute side of Qt's QItemSelection: a plain Python object standing in
  front of one C++ QItemSelection.

  C++ hands a QItemSelection around as a copy, so every C++ QItemSelection
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  It is a list of QItemSelectionRange, as in Qt: 'append', 'len', '[0]', a
  loop and whatever else a 'QList[QItemSelectionRange]' has, it has as well;
  see 'QList'. A function taking such a list takes it too, and one taking a
  QItemSelection takes a list or a tuple of Python.

  What exists
  -----------

  Every function of Qt's QItemSelection that has a ritual and that Python can
  call so far, 5 names in all: 'select', 'contains', 'indexes', 'merge',
  'split'. It can be made from Python, in 2 ways, see '__init__', and as
  every list is: empty, 'QItemSelection()', or of ranges.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QItemSelection::~QItemSelection()': the destructor: Python removes
    its C++ QItemSelection by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QItemSelection is created by 'QItemSelection(...)' at once, as
    C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QItemSelection back gives a copy the ritual made for
    Python, in a new cute QItemSelection.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QItemSelectionRange, QItemSelectionRange, THIS)
  @overload(QItemSelectionRange, QItemSelectionRange, NoneType)
  def split(
      range: QItemSelectionRange,
      other: QItemSelectionRange,
      result: Optional[QItemSelection],
  ) -> None:
    """
    Calls Qt's 'void QItemSelection::split(const QItemSelectionRange &range,
    const QItemSelectionRange &other, QItemSelection *result)'.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#split

    Parameters
    ----------

    range : QItemSelectionRange
      Passed on as a value: Qt reads the C++ QItemSelectionRange, which stays
      Python's own.

    other : QItemSelectionRange
      Passed on as a value: Qt reads the C++ QItemSelectionRange, which stays
      Python's own.

    result : Optional[QItemSelection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QItemSelection::split(const QItemSelectionRange &range, const
    #      QItemSelectionRange &other, QItemSelection *result)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QItemSelection5splitERK19QItemSelectionRangeS2_PS_',
        CuteMixin._valueOf(range), CuteMixin._valueOf(other),
        CuteMixin._addressOf(result),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemSelection'

  #  Qt's '~QItemSelection()'. Naming it makes this a value class: Python
  #  owns every C++ QItemSelection behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QItemSelectionD1Ev'

  #  The ritual making an empty one, for what is made of a list of Python;
  #  see 'QList'. By hand, as is the class this one is built on.
  __empty_ritual__ = 'ritual_cute_item_selection_make'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QModelIndex)
  def contains(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QItemSelection::contains(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#contains

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QItemSelection::contains(const QModelIndex &index) const
    #  Qt reads the model of an index (2026-12-23, the ledger's P225).
    index.uglySide.needModel()
    return self.uglySide.call(
        'ritual_ZNK14QItemSelection8containsERK11QModelIndex',
        self._valueOf(index),
    )

  def indexes(self) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QItemSelection::indexes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#indexes

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QItemSelection::indexes() const
    address = self.uglySide.call('ritual_ZNK14QItemSelection7indexesEv')
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QItemSelection:
    """
    Gives a new QItemSelection made by Qt's copy constructor: a C++
    QItemSelection of its own, which Python owns, holding what this one
    holds.
    """
    return QItemSelection(self)

  def __deepcopy__(self, memo: dict) -> QItemSelection:
    """As '__copy__': C++ copies a QItemSelection whole."""
    return QItemSelection(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QModelIndex, QModelIndex)
  def __init__(self, topLeft: QModelIndex, bottomRight: QModelIndex) -> None:
    """
    Calls Qt's 'QItemSelection::QItemSelection(const QModelIndex &topLeft,
    const QModelIndex &bottomRight)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#QItemSelection

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QItemSelection::QItemSelection(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight)
    #  Qt reads the model of an index (2026-12-23, the ledger's P225).
    topLeft.uglySide.needModel()
    bottomRight.uglySide.needModel()
    self._noteCreation(QItemSelection, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QItemSelectionC1ERK11QModelIndexS2_',
        self._valueOf(topLeft), self._valueOf(bottomRight),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QItemSelection) -> None:
    """
    Calls Qt's 'QItemSelection::QItemSelection(const QItemSelection &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#QItemSelection

    Parameters
    ----------

    other : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.
    """
    #  QItemSelection::QItemSelection(const QItemSelection &other)
    self._noteCreation(QItemSelection, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QItemSelectionC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(QModelIndex, QModelIndex)
  def select(self, topLeft: QModelIndex, bottomRight: QModelIndex) -> None:
    """
    Calls Qt's 'void QItemSelection::select(const QModelIndex &topLeft, const
    QModelIndex &bottomRight)'.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#select

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QItemSelection::select(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight)
    #  Qt reads the model of an index (2026-12-23, the ledger's P225).
    topLeft.uglySide.needModel()
    bottomRight.uglySide.needModel()
    self.uglySide.call(
        'ritual_ZN14QItemSelection6selectERK11QModelIndexS2_',
        self._valueOf(topLeft), self._valueOf(bottomRight),
    )

  @overload(THIS, QItemSelectionModel.SelectionFlags)
  def merge(
      self,
      other: QItemSelection,
      command: QItemSelectionModel.SelectionFlags,
  ) -> None:
    """
    Calls Qt's 'void QItemSelection::merge(const QItemSelection &other,
    QItemSelectionModel::SelectionFlags command)'.

    Qt's own words: https://doc.qt.io/qt-6/qitemselection.html#merge

    Parameters
    ----------

    other : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    command : QItemSelectionModel.SelectionFlags
      Passed on as its number.
    """
    #  void QItemSelection::merge(const QItemSelection &other,
    #      QItemSelectionModel::SelectionFlags command)
    self.uglySide.call(
        'ritual_ZN14QItemSelection5mergeERKS_6QFlagsIN19QItemSelectionModel'
        '13SelectionFlagEE',
        self._valueOf(other), command.value,
    )
