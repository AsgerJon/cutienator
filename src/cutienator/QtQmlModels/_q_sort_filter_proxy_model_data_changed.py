"""
QSortFilterProxyModelDataChanged binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSortFilterProxyModelDataChanged to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class QSortFilterProxyModelDataChanged(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSortFilterProxyModelDataChanged: a plain Python
  object standing in front of one C++ QSortFilterProxyModelDataChanged.

  C++ hands a QSortFilterProxyModelDataChanged around as a copy, so every C++
  QSortFilterProxyModelDataChanged behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSortFilterProxyModelDataChanged yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSortFilterProxyModelDataChanged that Python can read are attributes, 2 in
  all: 'topLeft', 'bottomRight'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSortFilterProxyModelDataChanged::~QSortFilterProxyModelDataChanged()':
    the destructor: Python removes its C++ QSortFilterProxyModelDataChanged
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSortFilterProxyModelDataChanged is created at the first use, not
    by 'QSortFilterProxyModelDataChanged(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSortFilterProxyModelDataChanged back gives a copy
    the ritual made for Python, in a new cute
    QSortFilterProxyModelDataChanged.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSortFilterProxyModelDataChanged'

  #  Qt's '~QSortFilterProxyModelDataChanged()'. Naming it makes this a value
  #  class: Python owns every C++ QSortFilterProxyModelDataChanged behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QSortFilterProxyModelDataChangedD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSortFilterProxyModelDataChanged, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  topLeft = Field()
  bottomRight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @topLeft.GET
  def _getTopLeft(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex
    QSortFilterProxyModelDataChanged::topLeft' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSortFilterProxyModelDataChanged. It keeps this object alive while it is
    held.
    """
    #  reads the data member QModelIndex
    #      QSortFilterProxyModelDataChanged::topLeft
    address = self.uglySide.call(
        'ritual_get_32QSortFilterProxyModelDataChanged7topLeft',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @bottomRight.GET
  def _getBottomRight(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex
    QSortFilterProxyModelDataChanged::bottomRight' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSortFilterProxyModelDataChanged. It keeps this object alive while it is
    held.
    """
    #  reads the data member QModelIndex
    #      QSortFilterProxyModelDataChanged::bottomRight
    address = self.uglySide.call(
        'ritual_get_32QSortFilterProxyModelDataChanged11bottomRight',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @topLeft.SET
  def _setTopLeft(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex
    QSortFilterProxyModelDataChanged::topLeft'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('topLeft', value, QModelIndex)
    #  writes the data member QModelIndex
    #      QSortFilterProxyModelDataChanged::topLeft
    self.uglySide.call(
        'ritual_set_32QSortFilterProxyModelDataChanged7topLeft',
        self._valueOf(value),
    )

  @bottomRight.SET
  def _setBottomRight(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex
    QSortFilterProxyModelDataChanged::bottomRight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('bottomRight', value, QModelIndex)
    #  writes the data member QModelIndex
    #      QSortFilterProxyModelDataChanged::bottomRight
    self.uglySide.call(
        'ritual_set_32QSortFilterProxyModelDataChanged11bottomRight',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSortFilterProxyModelDataChanged:
    """
    Gives a new QSortFilterProxyModelDataChanged made by Qt's copy
    constructor: a C++ QSortFilterProxyModelDataChanged of its own, which
    Python owns, holding what this one holds.
    """
    return QSortFilterProxyModelDataChanged(self)

  def __deepcopy__(self, memo: dict) -> QSortFilterProxyModelDataChanged:
    """As '__copy__': C++ copies a QSortFilterProxyModelDataChanged whole."""
    return QSortFilterProxyModelDataChanged(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QModelIndex, QModelIndex)
  def __init__(self, tl: QModelIndex, br: QModelIndex) -> None:
    """
    Notes what was given, for Qt's
    'QSortFilterProxyModelDataChanged::QSortFilterProxyModelDataChanged(const
    QModelIndex &tl, const QModelIndex &br)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodeldatachanged.html

    Parameters
    ----------

    tl : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    br : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QSortFilterProxyModelDataChanged::
    #      QSortFilterProxyModelDataChanged(const QModelIndex &tl, const
    #      QModelIndex &br)
    self._noteCreation(
        QSortFilterProxyModelDataChanged, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN32QSortFilterProxyModelDataChangedC1ERK11QModelIndexS'
            '2_',
            self._valueOf(tl), self._valueOf(br),
        ))

  @overload(THIS)
  def __init__(self, other: QSortFilterProxyModelDataChanged) -> None:
    """
    Notes what was given, for Qt's
    'QSortFilterProxyModelDataChanged::QSortFilterProxyModelDataChanged(const
    QSortFilterProxyModelDataChanged &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsortfilterproxymodeldatachanged.html

    Parameters
    ----------

    other : QSortFilterProxyModelDataChanged
      Passed on as a value: Qt reads the C++
      QSortFilterProxyModelDataChanged, which stays Python's own.
    """
    #  QSortFilterProxyModelDataChanged::
    #      QSortFilterProxyModelDataChanged(const
    #      QSortFilterProxyModelDataChanged &other)
    self._noteCreation(
        QSortFilterProxyModelDataChanged, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN32QSortFilterProxyModelDataChangedC1ERKS_',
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
