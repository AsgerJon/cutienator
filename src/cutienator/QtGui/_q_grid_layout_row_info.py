"""
QGridLayoutRowInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGridLayoutRowInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QGridLayoutRowInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGridLayoutRowInfo: a plain Python object standing in
  front of one C++ QGridLayoutRowInfo.

  C++ hands a QGridLayoutRowInfo around as a copy, so every C++
  QGridLayoutRowInfo behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGridLayoutRowInfo yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QGridLayoutRowInfo that
  Python can read are attributes, 3 in all: 'count', 'stretches', 'boxes';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGridLayoutRowInfo::~QGridLayoutRowInfo()': the destructor: Python
    removes its C++ QGridLayoutRowInfo by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QGridLayoutRowInfo is created at the first use, not by
    'QGridLayoutRowInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGridLayoutRowInfo back gives a copy the ritual made
    for Python, in a new cute QGridLayoutRowInfo.
  - Each name of Qt's QGridLayoutRowInfo that has no cute function yet,
    'insertOrRemoveRows', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGridLayoutRowInfo'

  #  Qt's '~QGridLayoutRowInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QGridLayoutRowInfo behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGridLayoutRowInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGridLayoutRowInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  count = Field()
  stretches = Field()
  boxes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QGridLayoutRowInfo::count'.
    """
    #  reads the data member int QGridLayoutRowInfo::count
    return self.uglySide.call('ritual_get_18QGridLayoutRowInfo5count')

  @stretches.GET
  def _getStretches(self) -> QList[QStretchParameter]:
    """
    Reads Qt's data member 'QList<QStretchParameter>
    QGridLayoutRowInfo::stretches' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGridLayoutRowInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStretchParameter>
    #      QGridLayoutRowInfo::stretches
    address = self.uglySide.call('ritual_get_18QGridLayoutRowInfo9stretches')
    from . import QStretchParameter
    return QList[QStretchParameter]._cuteInside(address, self)

  @boxes.GET
  def _getBoxes(self) -> QList[QGridLayoutBox]:
    """
    Reads Qt's data member 'QList<QGridLayoutBox> QGridLayoutRowInfo::boxes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutRowInfo. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
    address = self.uglySide.call('ritual_get_18QGridLayoutRowInfo5boxes')
    from . import QGridLayoutBox
    return QList[QGridLayoutBox]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGridLayoutRowInfo::count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QGridLayoutRowInfo::count
    self.uglySide.call('ritual_set_18QGridLayoutRowInfo5count', value)

  @stretches.SET
  def _setStretches(self, value: QList[QStretchParameter]) -> None:
    """
    Writes Qt's data member 'QList<QStretchParameter>
    QGridLayoutRowInfo::stretches'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QStretchParameter
    if isinstance(value, (list, tuple)):
      value = QList[QStretchParameter](value)
    if not isinstance(value, QList[QStretchParameter]):
      raise TypeException('stretches', value, QList[QStretchParameter])
    #  writes the data member QList<QStretchParameter>
    #      QGridLayoutRowInfo::stretches
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowInfo9stretches', self._valueOf(value),
    )

  @boxes.SET
  def _setBoxes(self, value: QList[QGridLayoutBox]) -> None:
    """
    Writes Qt's data member 'QList<QGridLayoutBox>
    QGridLayoutRowInfo::boxes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QGridLayoutBox
    if isinstance(value, (list, tuple)):
      value = QList[QGridLayoutBox](value)
    if not isinstance(value, QList[QGridLayoutBox]):
      raise TypeException('boxes', value, QList[QGridLayoutBox])
    #  writes the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowInfo5boxes', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGridLayoutRowInfo:
    """
    Gives a new QGridLayoutRowInfo made by Qt's copy constructor: a C++
    QGridLayoutRowInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QGridLayoutRowInfo(self)

  def __deepcopy__(self, memo: dict) -> QGridLayoutRowInfo:
    """As '__copy__': C++ copies a QGridLayoutRowInfo whole."""
    return QGridLayoutRowInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutRowInfo::QGridLayoutRowInfo()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowinfo.html#QGridLayoutRowInfo
    """
    #  QGridLayoutRowInfo::QGridLayoutRowInfo()
    self._noteCreation(QGridLayoutRowInfo, lambda: Rituals.call(
        'ritual_ZN18QGridLayoutRowInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGridLayoutRowInfo) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutRowInfo::QGridLayoutRowInfo(const QGridLayoutRowInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowinfo.html#QGridLayoutRowInfo

    Parameters
    ----------

    other : QGridLayoutRowInfo
      Passed on as a value: Qt reads the C++ QGridLayoutRowInfo, which stays
      Python's own.
    """
    #  QGridLayoutRowInfo::QGridLayoutRowInfo(const QGridLayoutRowInfo
    #      &other)
    self._noteCreation(QGridLayoutRowInfo, lambda: Rituals.call(
        'ritual_ZN18QGridLayoutRowInfoC1ERKS_', self._valueOf(other),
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
  def insertOrRemoveRows(*__, **_) -> Never:
    """
    Qt's 'void QGridLayoutRowInfo::insertOrRemoveRows(int row, int delta)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'insertOrRemoveItems'.
    """
    raise NotImplementedError(
        "'QGridLayoutRowInfo.insertOrRemoveRows' has no cute function yet. "
        "Qt's 'void QGridLayoutRowInfo::insertOrRemoveRows(int row, int "
        "delta)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'insertOrRemoveItems'.")
