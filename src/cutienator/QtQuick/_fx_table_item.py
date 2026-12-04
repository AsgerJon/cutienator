"""
FxTableItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means FxTableItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QQuickItemViewFxItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickItem, QQuickTableView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']
  QQuickTableView = WAIT['QQuickTableView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FxTableItem(QQuickItemViewFxItem):
  """
  The cute side of Qt's FxTableItem: a plain Python object standing in front
  of one C++ FxTableItem.

  It is built on the cute 'QQuickItemViewFxItem', as Qt's FxTableItem is
  built on Qt's QQuickItemViewFxItem, and has everything that class has.

  C++ hands a FxTableItem around as a copy, so every C++ FxTableItem behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's FxTableItem that has a ritual and that Python can
  call so far, 5 names in all: 'position', 'endPosition', 'size',
  'sectionSize', 'contains'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's FxTableItem that Python can read are
  attributes, 1 in all: 'cell'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FxTableItem::~FxTableItem()': the destructor: Python removes its
    C++ FxTableItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ FxTableItem is created at the first use, not by
    'FxTableItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a FxTableItem back gives a copy the ritual made for
    Python, in a new cute FxTableItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'FxTableItem'

  #  A C++ FxTableItem Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_FxTableItem'

  #  Qt's '~FxTableItem()'. Naming it makes this a value class: Python owns
  #  every C++ FxTableItem behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11FxTableItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's FxTableItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  cell = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cell.GET
  def _getCell(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint FxTableItem::cell' in place: what it gives
    stands for the member itself, and a change made through it changes this
    FxTableItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint FxTableItem::cell
    address = self.uglySide.call('ritual_get_11FxTableItem4cell')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def position(self) -> float:
    """
    Calls Qt's 'qreal FxTableItem::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#position
    """
    #  qreal FxTableItem::position() const
    ritual = 'ritual_ZNK11FxTableItem8positionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11FxTableItem8positionEv'
    return self.uglySide.call(ritual)

  def endPosition(self) -> float:
    """
    Calls Qt's 'qreal FxTableItem::endPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#endPosition
    """
    #  qreal FxTableItem::endPosition() const
    ritual = 'ritual_ZNK11FxTableItem11endPositionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11FxTableItem11endPositionEv'
    return self.uglySide.call(ritual)

  def size(self) -> float:
    """
    Calls Qt's 'qreal FxTableItem::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#size
    """
    #  qreal FxTableItem::size() const
    ritual = 'ritual_ZNK11FxTableItem4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11FxTableItem4sizeEv'
    return self.uglySide.call(ritual)

  def sectionSize(self) -> float:
    """
    Calls Qt's 'qreal FxTableItem::sectionSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#sectionSize
    """
    #  qreal FxTableItem::sectionSize() const
    ritual = 'ritual_ZNK11FxTableItem11sectionSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11FxTableItem11sectionSizeEv'
    return self.uglySide.call(ritual)

  @overload(float, float)
  def contains(self, a0: float, a1: float) -> bool:
    """
    Calls Qt's 'bool FxTableItem::contains(qreal a0, qreal a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#contains

    Parameters
    ----------

    a0 : float
      Passed on as it is.

    a1 : float
      Passed on as it is.
    """
    #  bool FxTableItem::contains(qreal a0, qreal a1) const
    ritual = 'ritual_ZNK11FxTableItem8containsEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11FxTableItem8containsEdd'
    return self.uglySide.call(ritual, a0, a1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cell.SET
  def _setCell(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint FxTableItem::cell'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('cell', value, QPoint)
    #  writes the data member QPoint FxTableItem::cell
    self.uglySide.call('ritual_set_11FxTableItem4cell', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FxTableItem:
    """
    Gives a new FxTableItem made by Qt's copy constructor: a C++ FxTableItem
    of its own, which Python owns, holding what this one holds.
    """
    return FxTableItem(self)

  def __deepcopy__(self, memo: dict) -> FxTableItem:
    """As '__copy__': C++ copies a FxTableItem whole."""
    return FxTableItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickItem, QQuickTableView, bool)
  @overload(QQuickItem, NoneType, bool)
  @overload(NoneType, QQuickTableView, bool)
  @overload(NoneType, NoneType, bool)
  def __init__(
      self,
      item: Optional[QQuickItem],
      table: Optional[QQuickTableView],
      own: bool,
  ) -> None:
    """
    Notes what was given, for Qt's 'FxTableItem::FxTableItem(QQuickItem
    *item, QQuickTableView *table, bool own)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#FxTableItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    table : Optional[QQuickTableView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    own : bool
      Passed on as it is.
    """
    #  FxTableItem::FxTableItem(QQuickItem *item, QQuickTableView *table,
    #      bool own)
    self._noteCreation(FxTableItem, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN11FxTableItemC1EP10QQuickItemP15QQuickTableViewb',
        self._addressOf(item), self._addressOf(table), own))

  @overload(THIS)
  def __init__(self, other: FxTableItem) -> None:
    """
    Notes what was given, for Qt's 'FxTableItem::FxTableItem(const
    FxTableItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/fxtableitem.html#FxTableItem

    Parameters
    ----------

    other : FxTableItem
      Passed on as a value: Qt reads the C++ FxTableItem, which stays
      Python's own.
    """
    #  FxTableItem::FxTableItem(const FxTableItem &other)
    self._noteCreation(FxTableItem, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11FxTableItemC1ERKS_', self._valueOf(other)))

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


#  Qt's 'QHash<int, FxTableItem *>': the QHash from a number to FxTableItem,
#  which 'QHash[int, FxTableItem]' gives. It is completed here, in the file
#  of the class of its values.
QHash.createKind(
    int, FxTableItem, 'address',
    make='ritual_map_make_QHash_int_FxTableItem_ptr',
    put='ritual_map_put_QHash_int_FxTableItem_ptr',
    size='ritual_map_size_QHash_int_FxTableItem_ptr',
    key='ritual_map_key_QHash_int_FxTableItem_ptr',
    value='ritual_map_value_QHash_int_FxTableItem_ptr',
    has='ritual_map_has_QHash_int_FxTableItem_ptr',
    get='ritual_map_get_QHash_int_FxTableItem_ptr',
    drop='ritual_map_drop_QHash_int_FxTableItem_ptr',
)
