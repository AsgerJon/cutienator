"""
QTreeViewItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtreeview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTreeViewItem to be private: it declares the class in a header it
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


class QTreeViewItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTreeViewItem: a plain Python object standing in
  front of one C++ QTreeViewItem.

  C++ hands a QTreeViewItem around as a copy, so every C++ QTreeViewItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTreeViewItem yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTreeViewItem that Python
  can read are attributes, 9 in all: 'index', 'parentItem', 'expanded',
  'spanning', 'hasChildren', 'hasMoreSiblings', 'total', 'level', 'height';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTreeViewItem::~QTreeViewItem()': the destructor: Python removes
    its C++ QTreeViewItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTreeViewItem is created at the first use, not by
    'QTreeViewItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTreeViewItem back gives a copy the ritual made for
    Python, in a new cute QTreeViewItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTreeViewItem'

  #  Qt's '~QTreeViewItem()'. Naming it makes this a value class: Python owns
  #  every C++ QTreeViewItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QTreeViewItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTreeViewItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  index = Field()
  parentItem = Field()
  expanded = Field()
  spanning = Field()
  hasChildren = Field()
  hasMoreSiblings = Field()
  total = Field()
  level = Field()
  height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QTreeViewItem::index' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTreeViewItem. It keeps this object alive while it is held.
    """
    #  reads the data member QModelIndex QTreeViewItem::index
    address = self.uglySide.call('ritual_get_13QTreeViewItem5index')
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @parentItem.GET
  def _getParentItem(self) -> int:
    """
    Reads Qt's data member 'int QTreeViewItem::parentItem'.
    """
    #  reads the data member int QTreeViewItem::parentItem
    return self.uglySide.call('ritual_get_13QTreeViewItem10parentItem')

  @expanded.GET
  def _getExpanded(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::expanded'.
    """
    #  reads the data member uint QTreeViewItem::expanded
    return self.uglySide.call('ritual_get_13QTreeViewItem8expanded')

  @spanning.GET
  def _getSpanning(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::spanning'.
    """
    #  reads the data member uint QTreeViewItem::spanning
    return self.uglySide.call('ritual_get_13QTreeViewItem8spanning')

  @hasChildren.GET
  def _getHasChildren(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::hasChildren'.
    """
    #  reads the data member uint QTreeViewItem::hasChildren
    return self.uglySide.call('ritual_get_13QTreeViewItem11hasChildren')

  @hasMoreSiblings.GET
  def _getHasMoreSiblings(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::hasMoreSiblings'.
    """
    #  reads the data member uint QTreeViewItem::hasMoreSiblings
    return self.uglySide.call('ritual_get_13QTreeViewItem15hasMoreSiblings')

  @total.GET
  def _getTotal(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::total'.
    """
    #  reads the data member uint QTreeViewItem::total
    return self.uglySide.call('ritual_get_13QTreeViewItem5total')

  @level.GET
  def _getLevel(self) -> int:
    """
    Reads Qt's data member 'uint QTreeViewItem::level'.
    """
    #  reads the data member uint QTreeViewItem::level
    return self.uglySide.call('ritual_get_13QTreeViewItem5level')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QTreeViewItem::height'.
    """
    #  reads the data member int QTreeViewItem::height
    return self.uglySide.call('ritual_get_13QTreeViewItem6height')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QTreeViewItem::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex QTreeViewItem::index
    self.uglySide.call(
        'ritual_set_13QTreeViewItem5index', self._valueOf(value),
    )

  @parentItem.SET
  def _setParentItem(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTreeViewItem::parentItem'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parentItem', value, int)
    #  writes the data member int QTreeViewItem::parentItem
    self.uglySide.call('ritual_set_13QTreeViewItem10parentItem', value)

  @expanded.SET
  def _setExpanded(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::expanded'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expanded', value, int)
    #  writes the data member uint QTreeViewItem::expanded
    self.uglySide.call('ritual_set_13QTreeViewItem8expanded', value)

  @spanning.SET
  def _setSpanning(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::spanning'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spanning', value, int)
    #  writes the data member uint QTreeViewItem::spanning
    self.uglySide.call('ritual_set_13QTreeViewItem8spanning', value)

  @hasChildren.SET
  def _setHasChildren(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::hasChildren'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasChildren', value, int)
    #  writes the data member uint QTreeViewItem::hasChildren
    self.uglySide.call('ritual_set_13QTreeViewItem11hasChildren', value)

  @hasMoreSiblings.SET
  def _setHasMoreSiblings(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::hasMoreSiblings'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasMoreSiblings', value, int)
    #  writes the data member uint QTreeViewItem::hasMoreSiblings
    self.uglySide.call('ritual_set_13QTreeViewItem15hasMoreSiblings', value)

  @total.SET
  def _setTotal(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::total'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('total', value, int)
    #  writes the data member uint QTreeViewItem::total
    self.uglySide.call('ritual_set_13QTreeViewItem5total', value)

  @level.SET
  def _setLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeViewItem::level'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('level', value, int)
    #  writes the data member uint QTreeViewItem::level
    self.uglySide.call('ritual_set_13QTreeViewItem5level', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTreeViewItem::height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QTreeViewItem::height
    self.uglySide.call('ritual_set_13QTreeViewItem6height', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTreeViewItem:
    """
    Gives a new QTreeViewItem made by Qt's copy constructor: a C++
    QTreeViewItem of its own, which Python owns, holding what this one holds.
    """
    return QTreeViewItem(self)

  def __deepcopy__(self, memo: dict) -> QTreeViewItem:
    """As '__copy__': C++ copies a QTreeViewItem whole."""
    return QTreeViewItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTreeViewItem::QTreeViewItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtreeviewitem.html#QTreeViewItem
    """
    #  QTreeViewItem::QTreeViewItem()
    self._noteCreation(QTreeViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QTreeViewItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTreeViewItem) -> None:
    """
    Notes what was given, for Qt's 'QTreeViewItem::QTreeViewItem(const
    QTreeViewItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtreeviewitem.html#QTreeViewItem

    Parameters
    ----------

    other : QTreeViewItem
      Passed on as a value: Qt reads the C++ QTreeViewItem, which stays
      Python's own.
    """
    #  QTreeViewItem::QTreeViewItem(const QTreeViewItem &other)
    self._noteCreation(QTreeViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QTreeViewItemC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QTreeViewItem>': the list of QTreeViewItem, which
#  'QList[QTreeViewItem]' gives. It is made here, so that there is one as
#  soon as there can be a QTreeViewItem.
QList.createSpecialization(
    QTreeViewItem, 'value',
    make='ritual_list_make_QTreeViewItem',
    add='ritual_list_add_QTreeViewItem',
    size='ritual_list_size_QTreeViewItem',
    at='ritual_list_at_QTreeViewItem',
    drop='ritual_list_drop_QTreeViewItem',
)
