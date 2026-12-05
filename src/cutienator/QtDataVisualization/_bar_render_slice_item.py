"""
BarRenderSliceItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/barrenderitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means BarRenderSliceItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import BarRenderItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import LabelItem

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BarRenderSliceItem(BarRenderItem):
  """
  The cute side of Qt's BarRenderSliceItem: a plain Python object standing in
  front of one C++ BarRenderSliceItem.

  It is built on the cute 'BarRenderItem', as Qt's BarRenderSliceItem is
  built on Qt's BarRenderItem, and has everything that class has.

  C++ hands a BarRenderSliceItem around as a copy, so every C++
  BarRenderSliceItem behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's BarRenderSliceItem that has a ritual and that Python
  can call so far, 4 names in all: 'setItem', 'sliceLabelItem',
  'setSliceLabel', 'sliceLabel'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's BarRenderSliceItem that Python can
  read are attributes, 3 in all: 'm_sliceLabel', 'm_sliceLabelItem',
  'm_isNull'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BarRenderSliceItem &BarRenderSliceItem::operator=(const
    BarRenderSliceItem &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'BarRenderSliceItem::~BarRenderSliceItem()': the destructor: Python
    removes its C++ BarRenderSliceItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ BarRenderSliceItem is created at the first use, not by
    'BarRenderSliceItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BarRenderSliceItem back gives a copy the ritual made
    for Python, in a new cute BarRenderSliceItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BarRenderSliceItem'

  #  Qt's '~BarRenderSliceItem()'. Naming it makes this a value class: Python
  #  owns every C++ BarRenderSliceItem behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18BarRenderSliceItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BarRenderSliceItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sliceLabel = Field()
  m_sliceLabelItem = Field()
  m_isNull = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceLabel.GET
  def _getM_sliceLabel(self) -> str:
    """
    Reads Qt's data member 'QString BarRenderSliceItem::m_sliceLabel'.
    """
    #  reads the data member QString BarRenderSliceItem::m_sliceLabel
    return self.uglySide.call(
        'ritual_get_18BarRenderSliceItem12m_sliceLabel',
    )

  @m_sliceLabelItem.GET
  def _getM_sliceLabelItem(self) -> Optional[LabelItem]:
    """
    Reads Qt's data member 'LabelItem *
    BarRenderSliceItem::m_sliceLabelItem'.
    """
    #  reads the data member LabelItem * BarRenderSliceItem::m_sliceLabelItem
    address = self.uglySide.call(
        'ritual_get_18BarRenderSliceItem16m_sliceLabelItem',
    )
    from . import LabelItem
    return LabelItem._cuteAt(address)

  @m_isNull.GET
  def _getM_isNull(self) -> bool:
    """
    Reads Qt's data member 'bool BarRenderSliceItem::m_isNull'.
    """
    #  reads the data member bool BarRenderSliceItem::m_isNull
    return self.uglySide.call('ritual_get_18BarRenderSliceItem8m_isNull')

  def sliceLabel(self) -> str:
    """
    Calls Qt's 'const QString &BarRenderSliceItem::sliceLabel() const'.

    Qt's own words: https://doc.qt.io/qt-6/barrendersliceitem.html#sliceLabel

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &BarRenderSliceItem::sliceLabel() const
    return self.uglySide.call('ritual_ZNK18BarRenderSliceItem10sliceLabelEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceLabel.SET
  def _setM_sliceLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString BarRenderSliceItem::m_sliceLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_sliceLabel', value, str)
    #  writes the data member QString BarRenderSliceItem::m_sliceLabel
    self.uglySide.call(
        'ritual_set_18BarRenderSliceItem12m_sliceLabel', value,
    )

  @m_sliceLabelItem.SET
  def _setM_sliceLabelItem(self, value: LabelItem) -> None:
    """
    Writes Qt's data member 'LabelItem *
    BarRenderSliceItem::m_sliceLabelItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import LabelItem
    if not isinstance(value, (LabelItem, NoneType)):
      raise TypeException('m_sliceLabelItem', value, LabelItem, NoneType)
    #  writes the data member LabelItem *
    #      BarRenderSliceItem::m_sliceLabelItem
    self.uglySide.call(
        'ritual_set_18BarRenderSliceItem16m_sliceLabelItem',
        self._addressOf(value),
    )

  @m_isNull.SET
  def _setM_isNull(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool BarRenderSliceItem::m_isNull'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isNull', value, bool)
    #  writes the data member bool BarRenderSliceItem::m_isNull
    self.uglySide.call('ritual_set_18BarRenderSliceItem8m_isNull', value)

  @overload(BarRenderItem)
  def setItem(self, renderItem: BarRenderItem) -> None:
    """
    Calls Qt's 'void BarRenderSliceItem::setItem(const BarRenderItem
    &renderItem)'.

    Qt's own words: https://doc.qt.io/qt-6/barrendersliceitem.html#setItem

    Parameters
    ----------

    renderItem : BarRenderItem
      Passed on as a value: Qt reads the C++ BarRenderItem, which stays
      Python's own.
    """
    #  void BarRenderSliceItem::setItem(const BarRenderItem &renderItem)
    self.uglySide.call(
        'ritual_ZN18BarRenderSliceItem7setItemERK13BarRenderItem',
        self._valueOf(renderItem),
    )

  @overload(str)
  def setSliceLabel(self, label: str) -> None:
    """
    Calls Qt's 'void BarRenderSliceItem::setSliceLabel(const QString
    &label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barrendersliceitem.html#setSliceLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void BarRenderSliceItem::setSliceLabel(const QString &label)
    self.uglySide.call(
        'ritual_ZN18BarRenderSliceItem13setSliceLabelERK7QString', label,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BarRenderSliceItem:
    """
    Gives a new BarRenderSliceItem made by Qt's copy constructor: a C++
    BarRenderSliceItem of its own, which Python owns, holding what this one
    holds.
    """
    return BarRenderSliceItem(self)

  def __deepcopy__(self, memo: dict) -> BarRenderSliceItem:
    """As '__copy__': C++ copies a BarRenderSliceItem whole."""
    return BarRenderSliceItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'BarRenderSliceItem::BarRenderSliceItem()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/barrendersliceitem.html#BarRenderSliceItem
    """
    #  BarRenderSliceItem::BarRenderSliceItem()
    self._noteCreation(BarRenderSliceItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN18BarRenderSliceItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BarRenderSliceItem) -> None:
    """
    Notes what was given, for Qt's
    'BarRenderSliceItem::BarRenderSliceItem(const BarRenderSliceItem
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/barrendersliceitem.html#BarRenderSliceItem

    Parameters
    ----------

    other : BarRenderSliceItem
      Passed on as a value: Qt reads the C++ BarRenderSliceItem, which stays
      Python's own.
    """
    #  BarRenderSliceItem::BarRenderSliceItem(const BarRenderSliceItem
    #      &other)
    self._noteCreation(BarRenderSliceItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN18BarRenderSliceItemC1ERKS_',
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

  def sliceLabelItem(self) -> Optional[LabelItem]:
    """
    Calls Qt's 'LabelItem &BarRenderSliceItem::sliceLabelItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/barrendersliceitem.html#sliceLabelItem

    Returns
    -------

    Optional[LabelItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  LabelItem &BarRenderSliceItem::sliceLabelItem()
    address = self.uglySide.call(
        'ritual_ZN18BarRenderSliceItem14sliceLabelItemEv',
    )
    from . import LabelItem
    return LabelItem._cuteAt(address)


#  Qt's 'QList<BarRenderSliceItem>': the list of BarRenderSliceItem, which
#  'QList[BarRenderSliceItem]' gives. It is made here, so that there is one
#  as soon as there can be a BarRenderSliceItem.
QList.createSpecialization(
    BarRenderSliceItem, 'value',
    make='ritual_list_make_BarRenderSliceItem',
    add='ritual_list_add_BarRenderSliceItem',
    size='ritual_list_size_BarRenderSliceItem',
    at='ritual_list_at_BarRenderSliceItem',
    drop='ritual_list_drop_BarRenderSliceItem',
)
