"""
DomWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomWidget to be private: it declares the class in a header it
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
from ..QtCore import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomAction, DomActionGroup, DomActionRef, DomColumn, DomItem
  from . import DomLayout, DomProperty, DomRow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomAction = WAIT['DomAction']
  DomActionGroup = WAIT['DomActionGroup']
  DomActionRef = WAIT['DomActionRef']
  DomColumn = WAIT['DomColumn']
  DomItem = WAIT['DomItem']
  DomLayout = WAIT['DomLayout']
  DomProperty = WAIT['DomProperty']
  DomRow = WAIT['DomRow']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomWidget(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomWidget: a plain Python object standing in front of
  one C++ DomWidget.

  What exists
  -----------

  Every function of Qt's DomWidget that has a ritual and that Python can call
  so far, 38 names in all: 'read', 'write', 'hasAttributeClass',
  'attributeClass', 'setAttributeClass', 'clearAttributeClass',
  'hasAttributeName', 'attributeName', 'setAttributeName',
  'clearAttributeName', 'hasAttributeNative', 'attributeNative',
  'setAttributeNative', 'clearAttributeNative', 'elementClass',
  'setElementClass', 'elementProperty', 'setElementProperty',
  'elementAttribute', 'setElementAttribute', 'elementRow', 'setElementRow',
  'elementColumn', 'setElementColumn', 'elementItem', 'setElementItem',
  'elementLayout', 'setElementLayout', 'elementWidget', 'setElementWidget',
  'elementAction', 'setElementAction', 'elementActionGroup',
  'setElementActionGroup', 'elementAddAction', 'setElementAddAction',
  'elementZOrder', 'setElementZOrder'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's DomWidget that Python can read are
  attributes, 19 in all: 'm_attr_class', 'm_has_attr_class', 'm_attr_name',
  'm_has_attr_name', 'm_attr_native', 'm_has_attr_native', 'm_children',
  'm_class', 'm_property', 'm_attribute', 'm_row', 'm_column', 'm_item',
  'm_layout', 'm_widget', 'm_action', 'm_actionGroup', 'm_addAction',
  'm_zOrder'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomWidget::~DomWidget()': the destructor: Python never removes a
    C++ DomWidget.

  What has no ritual
  ------------------

  4 of the 44 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomWidget is created at the first use, not by 'DomWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomWidget.
  """

  #  The enums Qt writes inside DomWidget, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomWidget::Child' of Qt, with the 12 names Qt gives in it.
    """

    Class = Kee[int](1)
    Property = Kee[int](2)
    Attribute = Kee[int](4)
    Row = Kee[int](8)
    Column = Kee[int](16)
    Item = Kee[int](32)
    Layout = Kee[int](64)
    Widget = Kee[int](128)
    Action = Kee[int](256)
    ActionGroup = Kee[int](512)
    AddAction = Kee[int](1024)
    ZOrder = Kee[int](2048)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomWidget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomWidget, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_class = Field()
  m_has_attr_class = Field()
  m_attr_name = Field()
  m_has_attr_name = Field()
  m_attr_native = Field()
  m_has_attr_native = Field()
  m_children = Field()
  m_class = Field()
  m_property = Field()
  m_attribute = Field()
  m_row = Field()
  m_column = Field()
  m_item = Field()
  m_layout = Field()
  m_widget = Field()
  m_action = Field()
  m_actionGroup = Field()
  m_addAction = Field()
  m_zOrder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_class.GET
  def _getM_attr_class(self) -> str:
    """
    Reads Qt's data member 'QString DomWidget::m_attr_class'.
    """
    #  reads the data member QString DomWidget::m_attr_class
    return self.uglySide.call('ritual_get_9DomWidget12m_attr_class')

  @m_has_attr_class.GET
  def _getM_has_attr_class(self) -> bool:
    """
    Reads Qt's data member 'bool DomWidget::m_has_attr_class'.
    """
    #  reads the data member bool DomWidget::m_has_attr_class
    return self.uglySide.call('ritual_get_9DomWidget16m_has_attr_class')

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString DomWidget::m_attr_name'.
    """
    #  reads the data member QString DomWidget::m_attr_name
    return self.uglySide.call('ritual_get_9DomWidget11m_attr_name')

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool DomWidget::m_has_attr_name'.
    """
    #  reads the data member bool DomWidget::m_has_attr_name
    return self.uglySide.call('ritual_get_9DomWidget15m_has_attr_name')

  @m_attr_native.GET
  def _getM_attr_native(self) -> bool:
    """
    Reads Qt's data member 'bool DomWidget::m_attr_native'.
    """
    #  reads the data member bool DomWidget::m_attr_native
    return self.uglySide.call('ritual_get_9DomWidget13m_attr_native')

  @m_has_attr_native.GET
  def _getM_has_attr_native(self) -> bool:
    """
    Reads Qt's data member 'bool DomWidget::m_has_attr_native'.
    """
    #  reads the data member bool DomWidget::m_has_attr_native
    return self.uglySide.call('ritual_get_9DomWidget17m_has_attr_native')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomWidget::m_children'.
    """
    #  reads the data member uint DomWidget::m_children
    return self.uglySide.call('ritual_get_9DomWidget10m_children')

  @m_class.GET
  def _getM_class(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DomWidget::m_class' in place: what it
    gives stands for the member itself, and a change made through it changes
    this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList DomWidget::m_class
    address = self.uglySide.call('ritual_get_9DomWidget7m_class')
    return QStringList._cuteInside(address, self)

  @m_property.GET
  def _getM_property(self) -> QList[DomProperty]:
    """
    Reads Qt's data member 'QList<DomProperty *> DomWidget::m_property' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomWidget. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DomProperty *> DomWidget::m_property
    address = self.uglySide.call('ritual_get_9DomWidget10m_property')
    from . import DomProperty
    return QList[DomProperty]._cuteInside(address, self)

  @m_attribute.GET
  def _getM_attribute(self) -> QList[DomProperty]:
    """
    Reads Qt's data member 'QList<DomProperty *> DomWidget::m_attribute' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomWidget. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DomProperty *> DomWidget::m_attribute
    address = self.uglySide.call('ritual_get_9DomWidget11m_attribute')
    from . import DomProperty
    return QList[DomProperty]._cuteInside(address, self)

  @m_row.GET
  def _getM_row(self) -> QList[DomRow]:
    """
    Reads Qt's data member 'QList<DomRow *> DomWidget::m_row' in place: what
    it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomRow *> DomWidget::m_row
    address = self.uglySide.call('ritual_get_9DomWidget5m_row')
    from . import DomRow
    return QList[DomRow]._cuteInside(address, self)

  @m_column.GET
  def _getM_column(self) -> QList[DomColumn]:
    """
    Reads Qt's data member 'QList<DomColumn *> DomWidget::m_column' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomColumn *> DomWidget::m_column
    address = self.uglySide.call('ritual_get_9DomWidget8m_column')
    from . import DomColumn
    return QList[DomColumn]._cuteInside(address, self)

  @m_item.GET
  def _getM_item(self) -> QList[DomItem]:
    """
    Reads Qt's data member 'QList<DomItem *> DomWidget::m_item' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomItem *> DomWidget::m_item
    address = self.uglySide.call('ritual_get_9DomWidget6m_item')
    from . import DomItem
    return QList[DomItem]._cuteInside(address, self)

  @m_layout.GET
  def _getM_layout(self) -> QList[DomLayout]:
    """
    Reads Qt's data member 'QList<DomLayout *> DomWidget::m_layout' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomLayout *> DomWidget::m_layout
    address = self.uglySide.call('ritual_get_9DomWidget8m_layout')
    from . import DomLayout
    return QList[DomLayout]._cuteInside(address, self)

  @m_widget.GET
  def _getM_widget(self) -> QList[DomWidget]:
    """
    Reads Qt's data member 'QList<DomWidget *> DomWidget::m_widget' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomWidget *> DomWidget::m_widget
    address = self.uglySide.call('ritual_get_9DomWidget8m_widget')
    return QList[DomWidget]._cuteInside(address, self)

  @m_action.GET
  def _getM_action(self) -> QList[DomAction]:
    """
    Reads Qt's data member 'QList<DomAction *> DomWidget::m_action' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomAction *> DomWidget::m_action
    address = self.uglySide.call('ritual_get_9DomWidget8m_action')
    from . import DomAction
    return QList[DomAction]._cuteInside(address, self)

  @m_actionGroup.GET
  def _getM_actionGroup(self) -> QList[DomActionGroup]:
    """
    Reads Qt's data member 'QList<DomActionGroup *> DomWidget::m_actionGroup'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DomWidget. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DomActionGroup *> DomWidget::m_actionGroup
    address = self.uglySide.call('ritual_get_9DomWidget13m_actionGroup')
    from . import DomActionGroup
    return QList[DomActionGroup]._cuteInside(address, self)

  @m_addAction.GET
  def _getM_addAction(self) -> QList[DomActionRef]:
    """
    Reads Qt's data member 'QList<DomActionRef *> DomWidget::m_addAction' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomWidget. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DomActionRef *> DomWidget::m_addAction
    address = self.uglySide.call('ritual_get_9DomWidget11m_addAction')
    from . import DomActionRef
    return QList[DomActionRef]._cuteInside(address, self)

  @m_zOrder.GET
  def _getM_zOrder(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DomWidget::m_zOrder' in place: what
    it gives stands for the member itself, and a change made through it
    changes this DomWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList DomWidget::m_zOrder
    address = self.uglySide.call('ritual_get_9DomWidget8m_zOrder')
    return QStringList._cuteInside(address, self)

  def hasAttributeClass(self) -> bool:
    """
    Calls Qt's 'bool DomWidget::hasAttributeClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#hasAttributeClass
    """
    #  bool DomWidget::hasAttributeClass() const
    return self.uglySide.call('ritual_ZNK9DomWidget17hasAttributeClassEv')

  def attributeClass(self) -> str:
    """
    Calls Qt's 'QString DomWidget::attributeClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#attributeClass

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomWidget::attributeClass() const
    return self.uglySide.call('ritual_ZNK9DomWidget14attributeClassEv')

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomWidget::hasAttributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#hasAttributeName
    """
    #  bool DomWidget::hasAttributeName() const
    return self.uglySide.call('ritual_ZNK9DomWidget16hasAttributeNameEv')

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomWidget::attributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomWidget::attributeName() const
    return self.uglySide.call('ritual_ZNK9DomWidget13attributeNameEv')

  def hasAttributeNative(self) -> bool:
    """
    Calls Qt's 'bool DomWidget::hasAttributeNative() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#hasAttributeNative
    """
    #  bool DomWidget::hasAttributeNative() const
    return self.uglySide.call('ritual_ZNK9DomWidget18hasAttributeNativeEv')

  def attributeNative(self) -> bool:
    """
    Calls Qt's 'bool DomWidget::attributeNative() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#attributeNative
    """
    #  bool DomWidget::attributeNative() const
    return self.uglySide.call('ritual_ZNK9DomWidget15attributeNativeEv')

  def elementClass(self) -> QStringList:
    """
    Calls Qt's 'QStringList DomWidget::elementClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementClass

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList DomWidget::elementClass() const
    address = self.uglySide.call('ritual_ZNK9DomWidget12elementClassEv')
    return QStringList._cuteOwning(address)

  def elementProperty(self) -> QList[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomWidget::elementProperty() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementProperty

    Returns
    -------

    QList[DomProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomProperty *> DomWidget::elementProperty() const
    address = self.uglySide.call('ritual_ZNK9DomWidget15elementPropertyEv')
    from . import DomProperty
    return QList[DomProperty]._cuteOwning(address)

  def elementAttribute(self) -> QList[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomWidget::elementAttribute() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementAttribute

    Returns
    -------

    QList[DomProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomProperty *> DomWidget::elementAttribute() const
    address = self.uglySide.call('ritual_ZNK9DomWidget16elementAttributeEv')
    from . import DomProperty
    return QList[DomProperty]._cuteOwning(address)

  def elementRow(self) -> QList[DomRow]:
    """
    Calls Qt's 'QList<DomRow *> DomWidget::elementRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementRow

    Returns
    -------

    QList[DomRow]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomRow *> DomWidget::elementRow() const
    address = self.uglySide.call('ritual_ZNK9DomWidget10elementRowEv')
    from . import DomRow
    return QList[DomRow]._cuteOwning(address)

  def elementColumn(self) -> QList[DomColumn]:
    """
    Calls Qt's 'QList<DomColumn *> DomWidget::elementColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementColumn

    Returns
    -------

    QList[DomColumn]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomColumn *> DomWidget::elementColumn() const
    address = self.uglySide.call('ritual_ZNK9DomWidget13elementColumnEv')
    from . import DomColumn
    return QList[DomColumn]._cuteOwning(address)

  def elementItem(self) -> QList[DomItem]:
    """
    Calls Qt's 'QList<DomItem *> DomWidget::elementItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementItem

    Returns
    -------

    QList[DomItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomItem *> DomWidget::elementItem() const
    address = self.uglySide.call('ritual_ZNK9DomWidget11elementItemEv')
    from . import DomItem
    return QList[DomItem]._cuteOwning(address)

  def elementLayout(self) -> QList[DomLayout]:
    """
    Calls Qt's 'QList<DomLayout *> DomWidget::elementLayout() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementLayout

    Returns
    -------

    QList[DomLayout]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomLayout *> DomWidget::elementLayout() const
    address = self.uglySide.call('ritual_ZNK9DomWidget13elementLayoutEv')
    from . import DomLayout
    return QList[DomLayout]._cuteOwning(address)

  def elementWidget(self) -> QList[DomWidget]:
    """
    Calls Qt's 'QList<DomWidget *> DomWidget::elementWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementWidget

    Returns
    -------

    QList[DomWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomWidget *> DomWidget::elementWidget() const
    address = self.uglySide.call('ritual_ZNK9DomWidget13elementWidgetEv')
    return QList[DomWidget]._cuteOwning(address)

  def elementAction(self) -> QList[DomAction]:
    """
    Calls Qt's 'QList<DomAction *> DomWidget::elementAction() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementAction

    Returns
    -------

    QList[DomAction]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomAction *> DomWidget::elementAction() const
    address = self.uglySide.call('ritual_ZNK9DomWidget13elementActionEv')
    from . import DomAction
    return QList[DomAction]._cuteOwning(address)

  def elementActionGroup(self) -> QList[DomActionGroup]:
    """
    Calls Qt's 'QList<DomActionGroup *> DomWidget::elementActionGroup()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementActionGroup

    Returns
    -------

    QList[DomActionGroup]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomActionGroup *> DomWidget::elementActionGroup() const
    address = self.uglySide.call(
        'ritual_ZNK9DomWidget18elementActionGroupEv',
    )
    from . import DomActionGroup
    return QList[DomActionGroup]._cuteOwning(address)

  def elementAddAction(self) -> QList[DomActionRef]:
    """
    Calls Qt's 'QList<DomActionRef *> DomWidget::elementAddAction() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementAddAction

    Returns
    -------

    QList[DomActionRef]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomActionRef *> DomWidget::elementAddAction() const
    address = self.uglySide.call('ritual_ZNK9DomWidget16elementAddActionEv')
    from . import DomActionRef
    return QList[DomActionRef]._cuteOwning(address)

  def elementZOrder(self) -> QStringList:
    """
    Calls Qt's 'QStringList DomWidget::elementZOrder() const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#elementZOrder

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList DomWidget::elementZOrder() const
    address = self.uglySide.call('ritual_ZNK9DomWidget13elementZOrderEv')
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_class.SET
  def _setM_attr_class(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomWidget::m_attr_class'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_class', value, str)
    #  writes the data member QString DomWidget::m_attr_class
    self.uglySide.call('ritual_set_9DomWidget12m_attr_class', value)

  @m_has_attr_class.SET
  def _setM_has_attr_class(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomWidget::m_has_attr_class'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_class', value, bool)
    #  writes the data member bool DomWidget::m_has_attr_class
    self.uglySide.call('ritual_set_9DomWidget16m_has_attr_class', value)

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomWidget::m_attr_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString DomWidget::m_attr_name
    self.uglySide.call('ritual_set_9DomWidget11m_attr_name', value)

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomWidget::m_has_attr_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool DomWidget::m_has_attr_name
    self.uglySide.call('ritual_set_9DomWidget15m_has_attr_name', value)

  @m_attr_native.SET
  def _setM_attr_native(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomWidget::m_attr_native'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_attr_native', value, bool)
    #  writes the data member bool DomWidget::m_attr_native
    self.uglySide.call('ritual_set_9DomWidget13m_attr_native', value)

  @m_has_attr_native.SET
  def _setM_has_attr_native(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomWidget::m_has_attr_native'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_native', value, bool)
    #  writes the data member bool DomWidget::m_has_attr_native
    self.uglySide.call('ritual_set_9DomWidget17m_has_attr_native', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomWidget::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomWidget::m_children
    self.uglySide.call('ritual_set_9DomWidget10m_children', value)

  @m_class.SET
  def _setM_class(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DomWidget::m_class'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_class', value, QStringList)
    #  writes the data member QStringList DomWidget::m_class
    self.uglySide.call('ritual_set_9DomWidget7m_class', self._valueOf(value))

  @m_property.SET
  def _setM_property(self, value: QList[DomProperty]) -> None:
    """
    Writes Qt's data member 'QList<DomProperty *> DomWidget::m_property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomProperty
    if isinstance(value, (list, tuple)):
      value = QList[DomProperty](value)
    if not isinstance(value, QList[DomProperty]):
      raise TypeException('m_property', value, QList[DomProperty])
    #  writes the data member QList<DomProperty *> DomWidget::m_property
    self.uglySide.call(
        'ritual_set_9DomWidget10m_property', self._valueOf(value),
    )

  @m_attribute.SET
  def _setM_attribute(self, value: QList[DomProperty]) -> None:
    """
    Writes Qt's data member 'QList<DomProperty *> DomWidget::m_attribute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomProperty
    if isinstance(value, (list, tuple)):
      value = QList[DomProperty](value)
    if not isinstance(value, QList[DomProperty]):
      raise TypeException('m_attribute', value, QList[DomProperty])
    #  writes the data member QList<DomProperty *> DomWidget::m_attribute
    self.uglySide.call(
        'ritual_set_9DomWidget11m_attribute', self._valueOf(value),
    )

  @m_row.SET
  def _setM_row(self, value: QList[DomRow]) -> None:
    """
    Writes Qt's data member 'QList<DomRow *> DomWidget::m_row'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomRow
    if isinstance(value, (list, tuple)):
      value = QList[DomRow](value)
    if not isinstance(value, QList[DomRow]):
      raise TypeException('m_row', value, QList[DomRow])
    #  writes the data member QList<DomRow *> DomWidget::m_row
    self.uglySide.call('ritual_set_9DomWidget5m_row', self._valueOf(value))

  @m_column.SET
  def _setM_column(self, value: QList[DomColumn]) -> None:
    """
    Writes Qt's data member 'QList<DomColumn *> DomWidget::m_column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomColumn
    if isinstance(value, (list, tuple)):
      value = QList[DomColumn](value)
    if not isinstance(value, QList[DomColumn]):
      raise TypeException('m_column', value, QList[DomColumn])
    #  writes the data member QList<DomColumn *> DomWidget::m_column
    self.uglySide.call(
        'ritual_set_9DomWidget8m_column', self._valueOf(value),
    )

  @m_item.SET
  def _setM_item(self, value: QList[DomItem]) -> None:
    """
    Writes Qt's data member 'QList<DomItem *> DomWidget::m_item'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomItem
    if isinstance(value, (list, tuple)):
      value = QList[DomItem](value)
    if not isinstance(value, QList[DomItem]):
      raise TypeException('m_item', value, QList[DomItem])
    #  writes the data member QList<DomItem *> DomWidget::m_item
    self.uglySide.call('ritual_set_9DomWidget6m_item', self._valueOf(value))

  @m_layout.SET
  def _setM_layout(self, value: QList[DomLayout]) -> None:
    """
    Writes Qt's data member 'QList<DomLayout *> DomWidget::m_layout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomLayout
    if isinstance(value, (list, tuple)):
      value = QList[DomLayout](value)
    if not isinstance(value, QList[DomLayout]):
      raise TypeException('m_layout', value, QList[DomLayout])
    #  writes the data member QList<DomLayout *> DomWidget::m_layout
    self.uglySide.call(
        'ritual_set_9DomWidget8m_layout', self._valueOf(value),
    )

  @m_widget.SET
  def _setM_widget(self, value: QList[DomWidget]) -> None:
    """
    Writes Qt's data member 'QList<DomWidget *> DomWidget::m_widget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DomWidget](value)
    if not isinstance(value, QList[DomWidget]):
      raise TypeException('m_widget', value, QList[DomWidget])
    #  writes the data member QList<DomWidget *> DomWidget::m_widget
    self.uglySide.call(
        'ritual_set_9DomWidget8m_widget', self._valueOf(value),
    )

  @m_action.SET
  def _setM_action(self, value: QList[DomAction]) -> None:
    """
    Writes Qt's data member 'QList<DomAction *> DomWidget::m_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomAction
    if isinstance(value, (list, tuple)):
      value = QList[DomAction](value)
    if not isinstance(value, QList[DomAction]):
      raise TypeException('m_action', value, QList[DomAction])
    #  writes the data member QList<DomAction *> DomWidget::m_action
    self.uglySide.call(
        'ritual_set_9DomWidget8m_action', self._valueOf(value),
    )

  @m_actionGroup.SET
  def _setM_actionGroup(self, value: QList[DomActionGroup]) -> None:
    """
    Writes Qt's data member 'QList<DomActionGroup *>
    DomWidget::m_actionGroup'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import DomActionGroup
    if isinstance(value, (list, tuple)):
      value = QList[DomActionGroup](value)
    if not isinstance(value, QList[DomActionGroup]):
      raise TypeException('m_actionGroup', value, QList[DomActionGroup])
    #  writes the data member QList<DomActionGroup *>
    #      DomWidget::m_actionGroup
    self.uglySide.call(
        'ritual_set_9DomWidget13m_actionGroup', self._valueOf(value),
    )

  @m_addAction.SET
  def _setM_addAction(self, value: QList[DomActionRef]) -> None:
    """
    Writes Qt's data member 'QList<DomActionRef *> DomWidget::m_addAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomActionRef
    if isinstance(value, (list, tuple)):
      value = QList[DomActionRef](value)
    if not isinstance(value, QList[DomActionRef]):
      raise TypeException('m_addAction', value, QList[DomActionRef])
    #  writes the data member QList<DomActionRef *> DomWidget::m_addAction
    self.uglySide.call(
        'ritual_set_9DomWidget11m_addAction', self._valueOf(value),
    )

  @m_zOrder.SET
  def _setM_zOrder(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DomWidget::m_zOrder'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_zOrder', value, QStringList)
    #  writes the data member QStringList DomWidget::m_zOrder
    self.uglySide.call(
        'ritual_set_9DomWidget8m_zOrder', self._valueOf(value),
    )

  @overload(str)
  def setAttributeClass(self, a: str) -> None:
    """
    Calls Qt's 'void DomWidget::setAttributeClass(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setAttributeClass

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomWidget::setAttributeClass(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget17setAttributeClassERK7QString', a,
    )

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomWidget::setAttributeName(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setAttributeName

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomWidget::setAttributeName(const QString &a)
    self.uglySide.call('ritual_ZN9DomWidget16setAttributeNameERK7QString', a)

  @overload(bool)
  def setAttributeNative(self, a: bool) -> None:
    """
    Calls Qt's 'void DomWidget::setAttributeNative(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setAttributeNative

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomWidget::setAttributeNative(bool a)
    self.uglySide.call('ritual_ZN9DomWidget18setAttributeNativeEb', a)

  @overload(QStringList)
  def setElementClass(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomWidget::setElementClass(const QStringList &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementClass

    Parameters
    ----------

    a : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementClass(const QStringList &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget15setElementClassERK5QListI7QStringE',
        self._valueOf(a),
    )

  @overload(QList[DomProperty])
  def setElementProperty(self, a: QList[DomProperty]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementProperty(const QList<DomProperty *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementProperty

    Parameters
    ----------

    a : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementProperty(const QList<DomProperty *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget18setElementPropertyERK5QListIP11DomPropertyE',
        self._valueOf(a),
    )

  @overload(QList[DomProperty])
  def setElementAttribute(self, a: QList[DomProperty]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAttribute(const QList<DomProperty
    *> &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementAttribute

    Parameters
    ----------

    a : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementAttribute(const QList<DomProperty *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget19setElementAttributeERK5QListIP11DomPropertyE',
        self._valueOf(a),
    )

  @overload(QList[DomRow])
  def setElementRow(self, a: QList[DomRow]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementRow(const QList<DomRow *> &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementRow

    Parameters
    ----------

    a : QList[DomRow]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementRow(const QList<DomRow *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget13setElementRowERK5QListIP6DomRowE',
        self._valueOf(a),
    )

  @overload(QList[DomColumn])
  def setElementColumn(self, a: QList[DomColumn]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementColumn(const QList<DomColumn *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementColumn

    Parameters
    ----------

    a : QList[DomColumn]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementColumn(const QList<DomColumn *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget16setElementColumnERK5QListIP9DomColumnE',
        self._valueOf(a),
    )

  @overload(QList[DomItem])
  def setElementItem(self, a: QList[DomItem]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementItem(const QList<DomItem *> &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementItem

    Parameters
    ----------

    a : QList[DomItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementItem(const QList<DomItem *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget14setElementItemERK5QListIP7DomItemE',
        self._valueOf(a),
    )

  @overload(QList[DomLayout])
  def setElementLayout(self, a: QList[DomLayout]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementLayout(const QList<DomLayout *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementLayout

    Parameters
    ----------

    a : QList[DomLayout]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementLayout(const QList<DomLayout *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget16setElementLayoutERK5QListIP9DomLayoutE',
        self._valueOf(a),
    )

  @overload(QList[WAIT['DomWidget']])
  def setElementWidget(self, a: QList[DomWidget]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementWidget(const QList<DomWidget *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementWidget

    Parameters
    ----------

    a : QList[DomWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementWidget(const QList<DomWidget *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget16setElementWidgetERK5QListIPS_E',
        self._valueOf(a),
    )

  @overload(QList[DomAction])
  def setElementAction(self, a: QList[DomAction]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAction(const QList<DomAction *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementAction

    Parameters
    ----------

    a : QList[DomAction]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementAction(const QList<DomAction *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget16setElementActionERK5QListIP9DomActionE',
        self._valueOf(a),
    )

  @overload(QList[DomActionGroup])
  def setElementActionGroup(self, a: QList[DomActionGroup]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementActionGroup(const
    QList<DomActionGroup *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domwidget.html#setElementActionGroup

    Parameters
    ----------

    a : QList[DomActionGroup]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementActionGroup(const QList<DomActionGroup *>
    #      &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget21setElementActionGroupERK5QListIP14DomActionGr'
        'oupE',
        self._valueOf(a),
    )

  @overload(QList[DomActionRef])
  def setElementAddAction(self, a: QList[DomActionRef]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAddAction(const QList<DomActionRef
    *> &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementAddAction

    Parameters
    ----------

    a : QList[DomActionRef]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementAddAction(const QList<DomActionRef *> &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget19setElementAddActionERK5QListIP12DomActionRefE',
        self._valueOf(a),
    )

  @overload(QStringList)
  def setElementZOrder(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomWidget::setElementZOrder(const QStringList &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#setElementZOrder

    Parameters
    ----------

    a : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomWidget::setElementZOrder(const QStringList &a)
    self.uglySide.call(
        'ritual_ZN9DomWidget16setElementZOrderERK5QListI7QStringE',
        self._valueOf(a),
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
    Notes what was given, for Qt's 'DomWidget::DomWidget()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#DomWidget
    """
    #  DomWidget::DomWidget()
    self._noteCreation(DomWidget, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN9DomWidgetC1Ev',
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
    Calls Qt's 'void DomWidget::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomWidget::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN9DomWidget4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomWidget::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomWidget::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK9DomWidget5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeClass(self) -> None:
    """
    Calls Qt's 'void DomWidget::clearAttributeClass()'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#clearAttributeClass
    """
    #  void DomWidget::clearAttributeClass()
    self.uglySide.call('ritual_ZN9DomWidget19clearAttributeClassEv')

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomWidget::clearAttributeName()'.

    Qt's own words: https://doc.qt.io/qt-6/domwidget.html#clearAttributeName
    """
    #  void DomWidget::clearAttributeName()
    self.uglySide.call('ritual_ZN9DomWidget18clearAttributeNameEv')

  def clearAttributeNative(self) -> None:
    """
    Calls Qt's 'void DomWidget::clearAttributeNative()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domwidget.html#clearAttributeNative
    """
    #  void DomWidget::clearAttributeNative()
    self.uglySide.call('ritual_ZN9DomWidget20clearAttributeNativeEv')


#  Qt's 'QList<DomWidget *>': the list of DomWidget, which 'QList[DomWidget]'
#  gives. It is made here, so that there is one as soon as there can be a
#  DomWidget.
QList.createSpecialization(
    DomWidget, 'address',
    make='ritual_list_make_DomWidget_ptr',
    add='ritual_list_add_DomWidget_ptr',
    size='ritual_list_size_DomWidget_ptr',
    at='ritual_list_at_DomWidget_ptr',
    drop='ritual_list_drop_DomWidget_ptr',
)
