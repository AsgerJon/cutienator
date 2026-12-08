"""
DomLayoutItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomLayoutItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomLayout, DomSpacer, DomWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomLayout = WAIT['DomLayout']
  DomSpacer = WAIT['DomSpacer']
  DomWidget = WAIT['DomWidget']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomLayoutItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomLayoutItem: a plain Python object standing in
  front of one C++ DomLayoutItem.

  What exists
  -----------

  Every function of Qt's DomLayoutItem that has a ritual and that Python can
  call so far, 33 names in all: 'read', 'write', 'hasAttributeRow',
  'attributeRow', 'setAttributeRow', 'clearAttributeRow',
  'hasAttributeColumn', 'attributeColumn', 'setAttributeColumn',
  'clearAttributeColumn', 'hasAttributeRowSpan', 'attributeRowSpan',
  'setAttributeRowSpan', 'clearAttributeRowSpan', 'hasAttributeColSpan',
  'attributeColSpan', 'setAttributeColSpan', 'clearAttributeColSpan',
  'hasAttributeAlignment', 'attributeAlignment', 'setAttributeAlignment',
  'clearAttributeAlignment', 'kind', 'elementWidget', 'takeElementWidget',
  'setElementWidget', 'elementLayout', 'takeElementLayout',
  'setElementLayout', 'elementSpacer', 'takeElementSpacer',
  'setElementSpacer', 'clear'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomLayoutItem that Python can read are
  attributes, 14 in all: 'm_attr_row', 'm_has_attr_row', 'm_attr_column',
  'm_has_attr_column', 'm_attr_rowSpan', 'm_has_attr_rowSpan',
  'm_attr_colSpan', 'm_has_attr_colSpan', 'm_attr_alignment',
  'm_has_attr_alignment', 'm_kind', 'm_widget', 'm_layout', 'm_spacer'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomLayoutItem::~DomLayoutItem()': the destructor: Python never
    removes a C++ DomLayoutItem.

  What has no ritual
  ------------------

  4 of the 39 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomLayoutItem is created at the first use, not by
    'DomLayoutItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomLayoutItem.
  """

  #  The enums Qt writes inside DomLayoutItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Kind(CuteNum):
    """
    The enum 'DomLayoutItem::Kind' of Qt, with the 4 names Qt gives in it.
    """

    Unknown = Kee[int](0)
    Widget = Kee[int](1)
    Layout = Kee[int](2)
    Spacer = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomLayoutItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomLayoutItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_row = Field()
  m_has_attr_row = Field()
  m_attr_column = Field()
  m_has_attr_column = Field()
  m_attr_rowSpan = Field()
  m_has_attr_rowSpan = Field()
  m_attr_colSpan = Field()
  m_has_attr_colSpan = Field()
  m_attr_alignment = Field()
  m_has_attr_alignment = Field()
  m_kind = Field()
  m_widget = Field()
  m_layout = Field()
  m_spacer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_row.GET
  def _getM_attr_row(self) -> int:
    """
    Reads Qt's data member 'int DomLayoutItem::m_attr_row'.
    """
    #  reads the data member int DomLayoutItem::m_attr_row
    return self.uglySide.call('ritual_get_13DomLayoutItem10m_attr_row')

  @m_has_attr_row.GET
  def _getM_has_attr_row(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutItem::m_has_attr_row'.
    """
    #  reads the data member bool DomLayoutItem::m_has_attr_row
    return self.uglySide.call('ritual_get_13DomLayoutItem14m_has_attr_row')

  @m_attr_column.GET
  def _getM_attr_column(self) -> int:
    """
    Reads Qt's data member 'int DomLayoutItem::m_attr_column'.
    """
    #  reads the data member int DomLayoutItem::m_attr_column
    return self.uglySide.call('ritual_get_13DomLayoutItem13m_attr_column')

  @m_has_attr_column.GET
  def _getM_has_attr_column(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutItem::m_has_attr_column'.
    """
    #  reads the data member bool DomLayoutItem::m_has_attr_column
    return self.uglySide.call(
        'ritual_get_13DomLayoutItem17m_has_attr_column',
    )

  @m_attr_rowSpan.GET
  def _getM_attr_rowSpan(self) -> int:
    """
    Reads Qt's data member 'int DomLayoutItem::m_attr_rowSpan'.
    """
    #  reads the data member int DomLayoutItem::m_attr_rowSpan
    return self.uglySide.call('ritual_get_13DomLayoutItem14m_attr_rowSpan')

  @m_has_attr_rowSpan.GET
  def _getM_has_attr_rowSpan(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutItem::m_has_attr_rowSpan'.
    """
    #  reads the data member bool DomLayoutItem::m_has_attr_rowSpan
    return self.uglySide.call(
        'ritual_get_13DomLayoutItem18m_has_attr_rowSpan',
    )

  @m_attr_colSpan.GET
  def _getM_attr_colSpan(self) -> int:
    """
    Reads Qt's data member 'int DomLayoutItem::m_attr_colSpan'.
    """
    #  reads the data member int DomLayoutItem::m_attr_colSpan
    return self.uglySide.call('ritual_get_13DomLayoutItem14m_attr_colSpan')

  @m_has_attr_colSpan.GET
  def _getM_has_attr_colSpan(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutItem::m_has_attr_colSpan'.
    """
    #  reads the data member bool DomLayoutItem::m_has_attr_colSpan
    return self.uglySide.call(
        'ritual_get_13DomLayoutItem18m_has_attr_colSpan',
    )

  @m_attr_alignment.GET
  def _getM_attr_alignment(self) -> str:
    """
    Reads Qt's data member 'QString DomLayoutItem::m_attr_alignment'.
    """
    #  reads the data member QString DomLayoutItem::m_attr_alignment
    return self.uglySide.call('ritual_get_13DomLayoutItem16m_attr_alignment')

  @m_has_attr_alignment.GET
  def _getM_has_attr_alignment(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutItem::m_has_attr_alignment'.
    """
    #  reads the data member bool DomLayoutItem::m_has_attr_alignment
    return self.uglySide.call(
        'ritual_get_13DomLayoutItem20m_has_attr_alignment',
    )

  @m_kind.GET
  def _getM_kind(self) -> Kind:
    """
    Reads Qt's data member 'DomLayoutItem::Kind DomLayoutItem::m_kind'.
    """
    #  reads the data member Kind DomLayoutItem::m_kind
    return DomLayoutItem.Kind(self.uglySide.call(
        'ritual_get_13DomLayoutItem6m_kind',
    ))

  @m_widget.GET
  def _getM_widget(self) -> Optional[DomWidget]:
    """
    Reads Qt's data member 'DomWidget * DomLayoutItem::m_widget'.
    """
    #  reads the data member DomWidget * DomLayoutItem::m_widget
    address = self.uglySide.call('ritual_get_13DomLayoutItem8m_widget')
    from . import DomWidget
    return DomWidget._cuteAt(address)

  @m_layout.GET
  def _getM_layout(self) -> Optional[DomLayout]:
    """
    Reads Qt's data member 'DomLayout * DomLayoutItem::m_layout'.
    """
    #  reads the data member DomLayout * DomLayoutItem::m_layout
    address = self.uglySide.call('ritual_get_13DomLayoutItem8m_layout')
    from . import DomLayout
    return DomLayout._cuteAt(address)

  @m_spacer.GET
  def _getM_spacer(self) -> Optional[DomSpacer]:
    """
    Reads Qt's data member 'DomSpacer * DomLayoutItem::m_spacer'.
    """
    #  reads the data member DomSpacer * DomLayoutItem::m_spacer
    address = self.uglySide.call('ritual_get_13DomLayoutItem8m_spacer')
    from . import DomSpacer
    return DomSpacer._cuteAt(address)

  def hasAttributeRow(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutItem::hasAttributeRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#hasAttributeRow
    """
    #  bool DomLayoutItem::hasAttributeRow() const
    return self.uglySide.call('ritual_ZNK13DomLayoutItem15hasAttributeRowEv')

  def attributeRow(self) -> int:
    """
    Calls Qt's 'int DomLayoutItem::attributeRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#attributeRow
    """
    #  int DomLayoutItem::attributeRow() const
    return self.uglySide.call('ritual_ZNK13DomLayoutItem12attributeRowEv')

  def hasAttributeColumn(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutItem::hasAttributeColumn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#hasAttributeColumn
    """
    #  bool DomLayoutItem::hasAttributeColumn() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem18hasAttributeColumnEv',
    )

  def attributeColumn(self) -> int:
    """
    Calls Qt's 'int DomLayoutItem::attributeColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#attributeColumn
    """
    #  int DomLayoutItem::attributeColumn() const
    return self.uglySide.call('ritual_ZNK13DomLayoutItem15attributeColumnEv')

  def hasAttributeRowSpan(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutItem::hasAttributeRowSpan() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#hasAttributeRowSpan
    """
    #  bool DomLayoutItem::hasAttributeRowSpan() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem19hasAttributeRowSpanEv',
    )

  def attributeRowSpan(self) -> int:
    """
    Calls Qt's 'int DomLayoutItem::attributeRowSpan() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#attributeRowSpan
    """
    #  int DomLayoutItem::attributeRowSpan() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem16attributeRowSpanEv',
    )

  def hasAttributeColSpan(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutItem::hasAttributeColSpan() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#hasAttributeColSpan
    """
    #  bool DomLayoutItem::hasAttributeColSpan() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem19hasAttributeColSpanEv',
    )

  def attributeColSpan(self) -> int:
    """
    Calls Qt's 'int DomLayoutItem::attributeColSpan() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#attributeColSpan
    """
    #  int DomLayoutItem::attributeColSpan() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem16attributeColSpanEv',
    )

  def hasAttributeAlignment(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutItem::hasAttributeAlignment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#hasAttributeAlignment
    """
    #  bool DomLayoutItem::hasAttributeAlignment() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem21hasAttributeAlignmentEv',
    )

  def attributeAlignment(self) -> str:
    """
    Calls Qt's 'QString DomLayoutItem::attributeAlignment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#attributeAlignment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomLayoutItem::attributeAlignment() const
    return self.uglySide.call(
        'ritual_ZNK13DomLayoutItem18attributeAlignmentEv',
    )

  def kind(self) -> Kind:
    """
    Calls Qt's 'Kind DomLayoutItem::kind() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#kind

    Returns
    -------

    Kind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Kind(number)' gives.
    """
    #  Kind DomLayoutItem::kind() const
    return DomLayoutItem.Kind(self.uglySide.call(
        'ritual_ZNK13DomLayoutItem4kindEv',
    ))

  def elementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget *DomLayoutItem::elementWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#elementWidget

    Returns
    -------

    Optional[DomWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomWidget *DomLayoutItem::elementWidget() const
    address = self.uglySide.call(
        'ritual_ZNK13DomLayoutItem13elementWidgetEv',
    )
    from . import DomWidget
    return DomWidget._cuteAt(address)

  def elementLayout(self) -> Optional[DomLayout]:
    """
    Calls Qt's 'DomLayout *DomLayoutItem::elementLayout() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#elementLayout

    Returns
    -------

    Optional[DomLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayout *DomLayoutItem::elementLayout() const
    address = self.uglySide.call(
        'ritual_ZNK13DomLayoutItem13elementLayoutEv',
    )
    from . import DomLayout
    return DomLayout._cuteAt(address)

  def elementSpacer(self) -> Optional[DomSpacer]:
    """
    Calls Qt's 'DomSpacer *DomLayoutItem::elementSpacer() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#elementSpacer

    Returns
    -------

    Optional[DomSpacer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomSpacer *DomLayoutItem::elementSpacer() const
    address = self.uglySide.call(
        'ritual_ZNK13DomLayoutItem13elementSpacerEv',
    )
    from . import DomSpacer
    return DomSpacer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_row.SET
  def _setM_attr_row(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomLayoutItem::m_attr_row'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_row', value, int)
    #  writes the data member int DomLayoutItem::m_attr_row
    self.uglySide.call('ritual_set_13DomLayoutItem10m_attr_row', value)

  @m_has_attr_row.SET
  def _setM_has_attr_row(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutItem::m_has_attr_row'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_row', value, bool)
    #  writes the data member bool DomLayoutItem::m_has_attr_row
    self.uglySide.call('ritual_set_13DomLayoutItem14m_has_attr_row', value)

  @m_attr_column.SET
  def _setM_attr_column(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomLayoutItem::m_attr_column'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_column', value, int)
    #  writes the data member int DomLayoutItem::m_attr_column
    self.uglySide.call('ritual_set_13DomLayoutItem13m_attr_column', value)

  @m_has_attr_column.SET
  def _setM_has_attr_column(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutItem::m_has_attr_column'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_column', value, bool)
    #  writes the data member bool DomLayoutItem::m_has_attr_column
    self.uglySide.call(
        'ritual_set_13DomLayoutItem17m_has_attr_column', value,
    )

  @m_attr_rowSpan.SET
  def _setM_attr_rowSpan(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomLayoutItem::m_attr_rowSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_rowSpan', value, int)
    #  writes the data member int DomLayoutItem::m_attr_rowSpan
    self.uglySide.call('ritual_set_13DomLayoutItem14m_attr_rowSpan', value)

  @m_has_attr_rowSpan.SET
  def _setM_has_attr_rowSpan(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutItem::m_has_attr_rowSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_rowSpan', value, bool)
    #  writes the data member bool DomLayoutItem::m_has_attr_rowSpan
    self.uglySide.call(
        'ritual_set_13DomLayoutItem18m_has_attr_rowSpan', value,
    )

  @m_attr_colSpan.SET
  def _setM_attr_colSpan(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomLayoutItem::m_attr_colSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_colSpan', value, int)
    #  writes the data member int DomLayoutItem::m_attr_colSpan
    self.uglySide.call('ritual_set_13DomLayoutItem14m_attr_colSpan', value)

  @m_has_attr_colSpan.SET
  def _setM_has_attr_colSpan(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutItem::m_has_attr_colSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_colSpan', value, bool)
    #  writes the data member bool DomLayoutItem::m_has_attr_colSpan
    self.uglySide.call(
        'ritual_set_13DomLayoutItem18m_has_attr_colSpan', value,
    )

  @m_attr_alignment.SET
  def _setM_attr_alignment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomLayoutItem::m_attr_alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_alignment', value, str)
    #  writes the data member QString DomLayoutItem::m_attr_alignment
    self.uglySide.call('ritual_set_13DomLayoutItem16m_attr_alignment', value)

  @m_has_attr_alignment.SET
  def _setM_has_attr_alignment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutItem::m_has_attr_alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_alignment', value, bool)
    #  writes the data member bool DomLayoutItem::m_has_attr_alignment
    self.uglySide.call(
        'ritual_set_13DomLayoutItem20m_has_attr_alignment', value,
    )

  @m_kind.SET
  def _setM_kind(self, value: Kind) -> None:
    """
    Writes Qt's data member 'DomLayoutItem::Kind DomLayoutItem::m_kind'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, DomLayoutItem.Kind):
      raise TypeException('m_kind', value, DomLayoutItem.Kind)
    #  writes the data member Kind DomLayoutItem::m_kind
    self.uglySide.call('ritual_set_13DomLayoutItem6m_kind', value.value)

  @m_widget.SET
  def _setM_widget(self, value: DomWidget) -> None:
    """
    Writes Qt's data member 'DomWidget * DomLayoutItem::m_widget'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomWidget
    if not isinstance(value, (DomWidget, NoneType)):
      raise TypeException('m_widget', value, DomWidget, NoneType)
    #  writes the data member DomWidget * DomLayoutItem::m_widget
    self.uglySide.call(
        'ritual_set_13DomLayoutItem8m_widget', self._addressOf(value),
    )

  @m_layout.SET
  def _setM_layout(self, value: DomLayout) -> None:
    """
    Writes Qt's data member 'DomLayout * DomLayoutItem::m_layout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomLayout
    if not isinstance(value, (DomLayout, NoneType)):
      raise TypeException('m_layout', value, DomLayout, NoneType)
    #  writes the data member DomLayout * DomLayoutItem::m_layout
    self.uglySide.call(
        'ritual_set_13DomLayoutItem8m_layout', self._addressOf(value),
    )

  @m_spacer.SET
  def _setM_spacer(self, value: DomSpacer) -> None:
    """
    Writes Qt's data member 'DomSpacer * DomLayoutItem::m_spacer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomSpacer
    if not isinstance(value, (DomSpacer, NoneType)):
      raise TypeException('m_spacer', value, DomSpacer, NoneType)
    #  writes the data member DomSpacer * DomLayoutItem::m_spacer
    self.uglySide.call(
        'ritual_set_13DomLayoutItem8m_spacer', self._addressOf(value),
    )

  @overload(int)
  def setAttributeRow(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeRow(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#setAttributeRow

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomLayoutItem::setAttributeRow(int a)
    self.uglySide.call('ritual_ZN13DomLayoutItem15setAttributeRowEi', a)

  @overload(int)
  def setAttributeColumn(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeColumn(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setAttributeColumn

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomLayoutItem::setAttributeColumn(int a)
    self.uglySide.call('ritual_ZN13DomLayoutItem18setAttributeColumnEi', a)

  @overload(int)
  def setAttributeRowSpan(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeRowSpan(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setAttributeRowSpan

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomLayoutItem::setAttributeRowSpan(int a)
    self.uglySide.call('ritual_ZN13DomLayoutItem19setAttributeRowSpanEi', a)

  @overload(int)
  def setAttributeColSpan(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeColSpan(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setAttributeColSpan

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomLayoutItem::setAttributeColSpan(int a)
    self.uglySide.call('ritual_ZN13DomLayoutItem19setAttributeColSpanEi', a)

  @overload(str)
  def setAttributeAlignment(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeAlignment(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setAttributeAlignment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomLayoutItem::setAttributeAlignment(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomLayoutItem21setAttributeAlignmentERK7QString', a,
    )

  @overload(DomWidget)
  @overload(NoneType)
  def setElementWidget(self, a: Optional[DomWidget]) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementWidget(DomWidget *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setElementWidget

    Parameters
    ----------

    a : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomLayoutItem::setElementWidget(DomWidget *a)
    self.uglySide.call(
        'ritual_ZN13DomLayoutItem16setElementWidgetEP9DomWidget',
        self._addressOf(a),
    )

  @overload(DomLayout)
  @overload(NoneType)
  def setElementLayout(self, a: Optional[DomLayout]) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementLayout(DomLayout *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setElementLayout

    Parameters
    ----------

    a : Optional[DomLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomLayoutItem::setElementLayout(DomLayout *a)
    self.uglySide.call(
        'ritual_ZN13DomLayoutItem16setElementLayoutEP9DomLayout',
        self._addressOf(a),
    )

  @overload(DomSpacer)
  @overload(NoneType)
  def setElementSpacer(self, a: Optional[DomSpacer]) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementSpacer(DomSpacer *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#setElementSpacer

    Parameters
    ----------

    a : Optional[DomSpacer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomLayoutItem::setElementSpacer(DomSpacer *a)
    self.uglySide.call(
        'ritual_ZN13DomLayoutItem16setElementSpacerEP9DomSpacer',
        self._addressOf(a),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomLayoutItem::DomLayoutItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#DomLayoutItem
    """
    #  DomLayoutItem::DomLayoutItem()
    self._noteCreation(DomLayoutItem, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN13DomLayoutItemC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomLayoutItem::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomLayoutItem::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN13DomLayoutItem4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLayoutItem::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomLayoutItem::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK13DomLayoutItem5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeRow(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clearAttributeRow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#clearAttributeRow
    """
    #  void DomLayoutItem::clearAttributeRow()
    self.uglySide.call('ritual_ZN13DomLayoutItem17clearAttributeRowEv')

  def clearAttributeColumn(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clearAttributeColumn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#clearAttributeColumn
    """
    #  void DomLayoutItem::clearAttributeColumn()
    self.uglySide.call('ritual_ZN13DomLayoutItem20clearAttributeColumnEv')

  def clearAttributeRowSpan(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clearAttributeRowSpan()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#clearAttributeRowSpan
    """
    #  void DomLayoutItem::clearAttributeRowSpan()
    self.uglySide.call('ritual_ZN13DomLayoutItem21clearAttributeRowSpanEv')

  def clearAttributeColSpan(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clearAttributeColSpan()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#clearAttributeColSpan
    """
    #  void DomLayoutItem::clearAttributeColSpan()
    self.uglySide.call('ritual_ZN13DomLayoutItem21clearAttributeColSpanEv')

  def clearAttributeAlignment(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clearAttributeAlignment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#clearAttributeAlignment
    """
    #  void DomLayoutItem::clearAttributeAlignment()
    self.uglySide.call('ritual_ZN13DomLayoutItem23clearAttributeAlignmentEv')

  def takeElementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget *DomLayoutItem::takeElementWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#takeElementWidget

    Returns
    -------

    Optional[DomWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomWidget *DomLayoutItem::takeElementWidget()
    address = self.uglySide.call(
        'ritual_ZN13DomLayoutItem17takeElementWidgetEv',
    )
    from . import DomWidget
    return DomWidget._cuteAt(address)

  def takeElementLayout(self) -> Optional[DomLayout]:
    """
    Calls Qt's 'DomLayout *DomLayoutItem::takeElementLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#takeElementLayout

    Returns
    -------

    Optional[DomLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayout *DomLayoutItem::takeElementLayout()
    address = self.uglySide.call(
        'ritual_ZN13DomLayoutItem17takeElementLayoutEv',
    )
    from . import DomLayout
    return DomLayout._cuteAt(address)

  def takeElementSpacer(self) -> Optional[DomSpacer]:
    """
    Calls Qt's 'DomSpacer *DomLayoutItem::takeElementSpacer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutitem.html#takeElementSpacer

    Returns
    -------

    Optional[DomSpacer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomSpacer *DomLayoutItem::takeElementSpacer()
    address = self.uglySide.call(
        'ritual_ZN13DomLayoutItem17takeElementSpacerEv',
    )
    from . import DomSpacer
    return DomSpacer._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void DomLayoutItem::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutitem.html#clear
    """
    #  void DomLayoutItem::clear()
    self.uglySide.call('ritual_ZN13DomLayoutItem5clearEv')


#  Qt's 'QList<DomLayoutItem *>': the list of DomLayoutItem, which
#  'QList[DomLayoutItem]' gives. It is made here, so that there is one as
#  soon as there can be a DomLayoutItem.
QList.createSpecialization(
    DomLayoutItem, 'address',
    make='ritual_list_make_DomLayoutItem_ptr',
    add='ritual_list_add_DomLayoutItem_ptr',
    size='ritual_list_size_DomLayoutItem_ptr',
    at='ritual_list_at_DomLayoutItem_ptr',
    drop='ritual_list_drop_DomLayoutItem_ptr',
)
