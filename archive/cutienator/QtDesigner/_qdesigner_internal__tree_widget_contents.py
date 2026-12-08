"""
qdesigner_internal::TreeWidgetContents binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::TreeWidgetContents to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QTreeWidget, QTreeWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTreeWidget = WAIT['QTreeWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TreeWidgetContents(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::TreeWidgetContents: a plain
  Python object standing in front of one C++
  qdesigner_internal::TreeWidgetContents.

  C++ hands a qdesigner_internal::TreeWidgetContents around as a copy, so
  every C++ qdesigner_internal::TreeWidgetContents behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::TreeWidgetContents that has a
  ritual and that Python can call so far, 5 names in all: 'clear',
  'fromTreeWidget', 'applyToTreeWidget', '__eq__', '__ne__'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::TreeWidgetContents that Python can read are attributes,
  2 in all: 'm_headerItem', 'm_rootItems'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::TreeWidgetContents::~TreeWidgetContents()': the
    destructor: Python removes its C++ qdesigner_internal::TreeWidgetContents
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::TreeWidgetContents is created at the first
    use, not by 'qdesigner_internal::TreeWidgetContents(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::TreeWidgetContents back gives a
    copy the ritual made for Python, in a new cute
    qdesigner_internal::TreeWidgetContents.
  """

  #  The classes Qt writes inside qdesigner_internal::TreeWidgetContents,
  #  each a class in here as in C++.

  class ItemContents(qdesigner_internal.ListContents):
    """
    The cute side of Qt's
    qdesigner_internal::TreeWidgetContents::ItemContents: a plain Python
    object standing in front of one C++
    qdesigner_internal::TreeWidgetContents::ItemContents.

    It is built on the cute 'qdesigner_internal::ListContents', as Qt's
    qdesigner_internal::TreeWidgetContents::ItemContents is built on Qt's
    qdesigner_internal::ListContents, and has everything that class has.

    C++ hands a qdesigner_internal::TreeWidgetContents::ItemContents around
    as a copy, so every C++
    qdesigner_internal::TreeWidgetContents::ItemContents behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's
    qdesigner_internal::TreeWidgetContents::ItemContents that has a ritual
    and that Python can call so far, 3 names in all: 'createTreeItem',
    '__eq__', '__ne__'. It can be made from Python, in 3 ways; see
    '__init__'. The data members of Qt's
    qdesigner_internal::TreeWidgetContents::ItemContents that Python can read
    are attributes, 2 in all: 'm_itemFlags', 'm_children'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'qdesigner_internal::TreeWidgetContents::ItemContents::~ItemContents(
      )': the destructor: Python removes its C++
      qdesigner_internal::TreeWidgetContents::ItemContents by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ qdesigner_internal::TreeWidgetContents::ItemContents is created
      at the first use, not by
      'qdesigner_internal::TreeWidgetContents::ItemContents(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      qdesigner_internal::TreeWidgetContents::ItemContents back gives a copy
      the ritual made for Python, in a new cute
      qdesigner_internal::TreeWidgetContents::ItemContents.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTreeWidgetItem = WAIT['QTreeWidgetItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'qdesigner_internal::TreeWidgetContents::ItemContents'

    #  Qt's '~qdesigner_internal::TreeWidgetContents::ItemContents()'. Naming
    #  it makes this a value class: Python owns every C++
    #  qdesigner_internal::TreeWidgetContents::ItemContents behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemContentsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  qdesigner_internal::TreeWidgetContents::ItemContents, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_itemFlags = Field()
    m_children = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_itemFlags.GET
    def _getM_itemFlags(self) -> int:
      """
      Reads Qt's data member 'int
      qdesigner_internal::TreeWidgetContents::ItemContents::m_itemFlags'.
      """
      #  reads the data member int
      #      qdesigner_internal::TreeWidgetContents::ItemContents::
      #      m_itemFlags
      return self.uglySide.call(
          'ritual_get_18qdesigner_internal18TreeWidgetContents12ItemContent'
          's11m_itemFlags',
      )

    @m_children.GET
    def _getM_children(self) -> QList[TreeWidgetContents.ItemContents]:
      """
      Reads Qt's data member
      'QList<qdesigner_internal::TreeWidgetContents::ItemContents>
      qdesigner_internal::TreeWidgetContents::ItemContents::m_children' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      qdesigner_internal::TreeWidgetContents::ItemContents. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<ItemContents>
      #      qdesigner_internal::TreeWidgetContents::ItemContents::m_children
      address = self.uglySide.call(
          'ritual_get_18qdesigner_internal18TreeWidgetContents12ItemContent'
          's10m_children',
      )
      return QList[TreeWidgetContents.ItemContents]._cuteInside(address, self)

    @overload(WAIT['qdesigner_internal.DesignerIconCache'], bool)
    @overload(NoneType, bool)
    def createTreeItem(
        self,
        iconCache: Optional[qdesigner_internal.DesignerIconCache],
        editor: bool,
    ) -> Optional[QTreeWidgetItem]:
      """
      Calls Qt's 'QTreeWidgetItem
      *qdesigner_internal::TreeWidgetContents::ItemContents::createTreeItem(
      DesignerIconCache *iconCache, bool editor) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html

      Parameters
      ----------

      iconCache : Optional[qdesigner_internal.DesignerIconCache]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      editor : bool
        Passed on as it is.

      Returns
      -------

      Optional[QTreeWidgetItem]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QTreeWidgetItem
      #      *qdesigner_internal::TreeWidgetContents::ItemContents::
      #      createTreeItem(DesignerIconCache *iconCache, bool editor) const
      address = self.uglySide.call(
          'ritual_ZNK18qdesigner_internal18TreeWidgetContents12ItemContents'
          '14createTreeItemEPNS_17DesignerIconCacheEb',
          self._addressOf(iconCache), editor,
      )
      from ..QtWidgets import QTreeWidgetItem
      return QTreeWidgetItem._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_itemFlags.SET
    def _setM_itemFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      qdesigner_internal::TreeWidgetContents::ItemContents::m_itemFlags'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_itemFlags', value, int)
      #  writes the data member int
      #      qdesigner_internal::TreeWidgetContents::ItemContents::
      #      m_itemFlags
      self.uglySide.call(
          'ritual_set_18qdesigner_internal18TreeWidgetContents12ItemContent'
          's11m_itemFlags',
          value,
      )

    @m_children.SET
    def _setM_children(
        self,
        value: QList[TreeWidgetContents.ItemContents],
    ) -> None:
      """
      Writes Qt's data member
      'QList<qdesigner_internal::TreeWidgetContents::ItemContents>
      qdesigner_internal::TreeWidgetContents::ItemContents::m_children'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[TreeWidgetContents.ItemContents](value)
      if not isinstance(value, QList[TreeWidgetContents.ItemContents]):
        raise TypeException(
            'm_children', value, QList[TreeWidgetContents.ItemContents])
      #  writes the data member QList<ItemContents>
      #      qdesigner_internal::TreeWidgetContents::ItemContents::m_children
      self.uglySide.call(
          'ritual_set_18qdesigner_internal18TreeWidgetContents12ItemContent'
          's10m_children',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ItemContents:
      """
      Gives a new qdesigner_internal::TreeWidgetContents::ItemContents made
      by Qt's copy constructor: a C++
      qdesigner_internal::TreeWidgetContents::ItemContents of its own, which
      Python owns, holding what this one holds.
      """
      return TreeWidgetContents.ItemContents(self)

    def __deepcopy__(self, memo: dict) -> ItemContents:
      """As '__copy__': C++ copies a qdesigner_internal::TreeWidgetContents::ItemContents whole."""
      return TreeWidgetContents.ItemContents(self)

    @overload(THIS)
    def __eq__(self, rhs: TreeWidgetContents.ItemContents) -> bool:
      """
      Calls Qt's 'bool operator==(const ItemContents &lhs, const ItemContents
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html

      Parameters
      ----------

      rhs : TreeWidgetContents.ItemContents
        Passed on as a value: Qt reads the C++
        qdesigner_internal::TreeWidgetContents::ItemContents, which stays
        Python's own.
      """
      #  bool operator==(const ItemContents &lhs, const ItemContents &rhs)
      return Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internaleqERKNS_18TreeWidgetContents12ItemC'
          'ontentsES3_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: TreeWidgetContents.ItemContents) -> bool:
      """
      Calls Qt's 'bool operator!=(const ItemContents &lhs, const ItemContents
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html

      Parameters
      ----------

      rhs : TreeWidgetContents.ItemContents
        Passed on as a value: Qt reads the C++
        qdesigner_internal::TreeWidgetContents::ItemContents, which stays
        Python's own.
      """
      #  bool operator!=(const ItemContents &lhs, const ItemContents &rhs)
      return Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internalneERKNS_18TreeWidgetContents12ItemC'
          'ontentsES3_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html
      """
      #  qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents()
      self._noteCreation(
          TreeWidgetContents.ItemContents, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemConte'
              'ntsC1Ev',
          ))

    @overload(QTreeWidgetItem, bool)
    @overload(NoneType, bool)
    def __init__(
        self,
        item: Optional[QTreeWidgetItem],
        editor: bool,
    ) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents(
      const QTreeWidgetItem *item, bool editor)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html

      Parameters
      ----------

      item : Optional[QTreeWidgetItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      editor : bool
        Passed on as it is.
      """
      #  qdesigner_internal::TreeWidgetContents::ItemContents::
      #      ItemContents(const QTreeWidgetItem *item, bool editor)
      self._noteCreation(
          TreeWidgetContents.ItemContents, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemConte'
              'ntsC1EPK15QTreeWidgetItemb',
              self._addressOf(item), editor,
          ))

    @overload(THIS)
    def __init__(self, other: TreeWidgetContents.ItemContents) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents(
      const qdesigner_internal::TreeWidgetContents::ItemContents &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents-itemcontents.html

      Parameters
      ----------

      other : TreeWidgetContents.ItemContents
        Passed on as a value: Qt reads the C++
        qdesigner_internal::TreeWidgetContents::ItemContents, which stays
        Python's own.
      """
      #  qdesigner_internal::TreeWidgetContents::ItemContents::
      #      ItemContents(const
      #      qdesigner_internal::TreeWidgetContents::ItemContents &other)
      self._noteCreation(
          TreeWidgetContents.ItemContents, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemConte'
              'ntsC1ERKS1_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<qdesigner_internal::TreeWidgetContents::ItemContents>': the
  #  list of qdesigner_internal::TreeWidgetContents::ItemContents, which
  #  'QList[ItemContents]' gives. It is made here, so that there is one as
  #  soon as there can be a
  #  qdesigner_internal::TreeWidgetContents::ItemContents.
  QList.createSpecialization(
      ItemContents, 'value',
      make='ritual_list_make_qdesigner_internal__TreeWidgetContents__ItemContents',
      add='ritual_list_add_qdesigner_internal__TreeWidgetContents__ItemContents',
      size='ritual_list_size_qdesigner_internal__TreeWidgetContents__ItemContents',
      at='ritual_list_at_qdesigner_internal__TreeWidgetContents__ItemContents',
      drop='ritual_list_drop_qdesigner_internal__TreeWidgetContents__ItemContents',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::TreeWidgetContents'

  #  Qt's '~qdesigner_internal::TreeWidgetContents()'. Naming it makes this a
  #  value class: Python owns every C++
  #  qdesigner_internal::TreeWidgetContents behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal18TreeWidgetContentsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::TreeWidgetContents, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_headerItem = Field()
  m_rootItems = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_headerItem.GET
  def _getM_headerItem(self) -> qdesigner_internal.ListContents:
    """
    Reads Qt's data member 'qdesigner_internal::ListContents
    qdesigner_internal::TreeWidgetContents::m_headerItem' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::TreeWidgetContents. It keeps this object alive
    while it is held.
    """
    #  reads the data member ListContents
    #      qdesigner_internal::TreeWidgetContents::m_headerItem
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18TreeWidgetContents12m_headerItem',
    )
    return qdesigner_internal.ListContents._cuteInside(address, self)

  @m_rootItems.GET
  def _getM_rootItems(self) -> QList[ItemContents]:
    """
    Reads Qt's data member
    'QList<qdesigner_internal::TreeWidgetContents::ItemContents>
    qdesigner_internal::TreeWidgetContents::m_rootItems' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::TreeWidgetContents. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<ItemContents>
    #      qdesigner_internal::TreeWidgetContents::m_rootItems
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18TreeWidgetContents11m_rootItems',
    )
    return QList[qdesigner_internal.TreeWidgetContents.ItemContents]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_headerItem.SET
  def _setM_headerItem(self, value: qdesigner_internal.ListContents) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::ListContents
    qdesigner_internal::TreeWidgetContents::m_headerItem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.ListContents):
      raise TypeException(
          'm_headerItem', value, qdesigner_internal.ListContents)
    #  writes the data member ListContents
    #      qdesigner_internal::TreeWidgetContents::m_headerItem
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18TreeWidgetContents12m_headerItem',
        self._valueOf(value),
    )

  @m_rootItems.SET
  def _setM_rootItems(self, value: QList[ItemContents]) -> None:
    """
    Writes Qt's data member
    'QList<qdesigner_internal::TreeWidgetContents::ItemContents>
    qdesigner_internal::TreeWidgetContents::m_rootItems'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[qdesigner_internal.TreeWidgetContents.ItemContents](value)
    if not isinstance(value, QList[qdesigner_internal.TreeWidgetContents.ItemContents]):
      raise TypeException(
          'm_rootItems', value, QList[qdesigner_internal.TreeWidgetContents.ItemContents])
    #  writes the data member QList<ItemContents>
    #      qdesigner_internal::TreeWidgetContents::m_rootItems
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18TreeWidgetContents11m_rootItems',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TreeWidgetContents:
    """
    Gives a new qdesigner_internal::TreeWidgetContents made by Qt's copy
    constructor: a C++ qdesigner_internal::TreeWidgetContents of its own,
    which Python owns, holding what this one holds.
    """
    return TreeWidgetContents(self)

  def __deepcopy__(self, memo: dict) -> TreeWidgetContents:
    """As '__copy__': C++ copies a qdesigner_internal::TreeWidgetContents whole."""
    return TreeWidgetContents(self)

  @overload(THIS)
  def __eq__(self, rhs: TreeWidgetContents) -> bool:
    """
    Calls Qt's 'bool operator==(const TreeWidgetContents &lhs, const
    TreeWidgetContents &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html

    Parameters
    ----------

    rhs : TreeWidgetContents
      Passed on as a value: Qt reads the C++
      qdesigner_internal::TreeWidgetContents, which stays Python's own.
    """
    #  bool operator==(const TreeWidgetContents &lhs, const
    #      TreeWidgetContents &rhs)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internaleqERKNS_18TreeWidgetContentsES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: TreeWidgetContents) -> bool:
    """
    Calls Qt's 'bool operator!=(const TreeWidgetContents &lhs, const
    TreeWidgetContents &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html

    Parameters
    ----------

    rhs : TreeWidgetContents
      Passed on as a value: Qt reads the C++
      qdesigner_internal::TreeWidgetContents, which stays Python's own.
    """
    #  bool operator!=(const TreeWidgetContents &lhs, const
    #      TreeWidgetContents &rhs)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internalneERKNS_18TreeWidgetContentsES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::TreeWidgetContents::TreeWidgetContents()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html
    """
    #  qdesigner_internal::TreeWidgetContents::TreeWidgetContents()
    self._noteCreation(TreeWidgetContents, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18TreeWidgetContentsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TreeWidgetContents) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::TreeWidgetContents::TreeWidgetContents(const
    qdesigner_internal::TreeWidgetContents &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html

    Parameters
    ----------

    other : TreeWidgetContents
      Passed on as a value: Qt reads the C++
      qdesigner_internal::TreeWidgetContents, which stays Python's own.
    """
    #  qdesigner_internal::TreeWidgetContents::TreeWidgetContents(const
    #      qdesigner_internal::TreeWidgetContents &other)
    self._noteCreation(TreeWidgetContents, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18TreeWidgetContentsC1ERKS0_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::TreeWidgetContents::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html#clear
    """
    #  void qdesigner_internal::TreeWidgetContents::clear()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal18TreeWidgetContents5clearEv',
    )

  @overload(QTreeWidget, bool)
  @overload(NoneType, bool)
  def fromTreeWidget(
      self,
      treeWidget: Optional[QTreeWidget],
      editor: bool,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::TreeWidgetContents::fromTreeWidget(const QTreeWidget
    *treeWidget, bool editor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html

    Parameters
    ----------

    treeWidget : Optional[QTreeWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    editor : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::TreeWidgetContents::fromTreeWidget(const
    #      QTreeWidget *treeWidget, bool editor)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal18TreeWidgetContents14fromTreeWidgetE'
        'PK11QTreeWidgetb',
        self._addressOf(treeWidget), editor,
    )

  @overload(QTreeWidget, WAIT['qdesigner_internal.DesignerIconCache'], bool)
  @overload(QTreeWidget, NoneType, bool)
  @overload(NoneType, WAIT['qdesigner_internal.DesignerIconCache'], bool)
  @overload(NoneType, NoneType, bool)
  def applyToTreeWidget(
      self,
      treeWidget: Optional[QTreeWidget],
      iconCache: Optional[qdesigner_internal.DesignerIconCache],
      editor: bool,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::TreeWidgetContents::applyToTreeWidget(QTreeWidget
    *treeWidget, DesignerIconCache *iconCache, bool editor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-treewidgetcontents.html

    Parameters
    ----------

    treeWidget : Optional[QTreeWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    iconCache : Optional[qdesigner_internal.DesignerIconCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    editor : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::TreeWidgetContents::applyToTreeWidget(
    #      QTreeWidget *treeWidget, DesignerIconCache *iconCache, bool
    #      editor) const
    self.uglySide.call(
        'ritual_ZNK18qdesigner_internal18TreeWidgetContents17applyToTreeWid'
        'getEP11QTreeWidgetPNS_17DesignerIconCacheEb',
        self._addressOf(treeWidget), self._addressOf(iconCache), editor,
    )
