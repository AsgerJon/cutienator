"""
ListModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ListModel to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQml import QV4
from . import ListLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlListModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlListModel = WAIT['QQmlListModel']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ListModel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ListModel: a plain Python object standing in front of
  one C++ ListModel.

  What exists
  -----------

  Every function of Qt's ListModel that has a ritual and that Python can call
  so far, 7 names in all: 'updateTranslations', 'roleCount',
  'getExistingRole', 'getOrCreateListRole', 'elementCount', 'move',
  'updateCacheIndices'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's ListModel that Python can read are attributes, 2
  in all: 'm_layout', 'm_modelCache'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  18 of the 27 functions Qt declares: 13 leans on 'ListElement; 3 a template;
  1 leans on 'ListLayout; 1 leans on 'ModelNodeMetaObject.

  What to expect
  --------------

  - The C++ ListModel is created at the first use, not by 'ListModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ListModel.
  - Each name of Qt's ListModel that has no cute function yet, 'append',
    'appendElement', 'destroy', 'getListProperty', 'getOrCreateModelObject',
    'getProperty', 'insert', 'insertElement', 'newElement', 'remove',
    'resolveSubModel', 'set', 'setArrayLike', 'setArrayLikeFast',
    'setExistingProperty', 'setOrCreateProperty', 'sync', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside ListModel, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class SetElement(CuteNum, scoped=True):
    """
    The enum 'ListModel::SetElement' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    WasJustInserted = Kee[int](0)
    IsCurrentlyUpdated = Kee[int](1)

  #  The classes Qt writes inside ListModel, each a class in here as in C++.

  class ElementSync(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's ListModel::ElementSync: a plain Python object
    standing in front of one C++ ListModel::ElementSync.

    C++ hands a ListModel::ElementSync around as a copy, so every C++
    ListModel::ElementSync behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's ListModel::ElementSync yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    ListModel::ElementSync that Python can read are attributes, 5 in all:
    'src', 'target', 'srcIndex', 'targetIndex', 'changedRoles'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ListModel::ElementSync::~ElementSync()': the destructor: Python
      removes its C++ ListModel::ElementSync by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ ListModel::ElementSync is created at the first use, not by
      'ListModel::ElementSync(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a ListModel::ElementSync back gives a copy the ritual
      made for Python, in a new cute ListModel::ElementSync.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'ListModel::ElementSync'

    #  Qt's '~ListModel::ElementSync()'. Naming it makes this a value class:
    #  Python owns every C++ ListModel::ElementSync behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9ListModel11ElementSyncD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's ListModel::ElementSync, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    src = Field()
    target = Field()
    srcIndex = Field()
    targetIndex = Field()
    changedRoles = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @src.GET
    def _getSrc(self) -> Optional[ListElement]:
      """
      Reads Qt's data member 'ListElement * ListModel::ElementSync::src'.
      """
      #  reads the data member ListElement * ListModel::ElementSync::src
      address = self.uglySide.call('ritual_get_9ListModel11ElementSync3src')
      from . import ListElement
      return ListElement._cuteAt(address)

    @target.GET
    def _getTarget(self) -> Optional[ListElement]:
      """
      Reads Qt's data member 'ListElement * ListModel::ElementSync::target'.
      """
      #  reads the data member ListElement * ListModel::ElementSync::target
      address = self.uglySide.call(
          'ritual_get_9ListModel11ElementSync6target',
      )
      from . import ListElement
      return ListElement._cuteAt(address)

    @srcIndex.GET
    def _getSrcIndex(self) -> int:
      """
      Reads Qt's data member 'int ListModel::ElementSync::srcIndex'.
      """
      #  reads the data member int ListModel::ElementSync::srcIndex
      return self.uglySide.call(
          'ritual_get_9ListModel11ElementSync8srcIndex',
      )

    @targetIndex.GET
    def _getTargetIndex(self) -> int:
      """
      Reads Qt's data member 'int ListModel::ElementSync::targetIndex'.
      """
      #  reads the data member int ListModel::ElementSync::targetIndex
      return self.uglySide.call(
          'ritual_get_9ListModel11ElementSync11targetIndex',
      )

    @changedRoles.GET
    def _getChangedRoles(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      ListModel::ElementSync::changedRoles' in place: what it gives stands
      for the member itself, and a change made through it changes this
      ListModel::ElementSync. It keeps this object alive while it is held.
      """
      #  reads the data member QList<int>
      #      ListModel::ElementSync::changedRoles
      address = self.uglySide.call(
          'ritual_get_9ListModel11ElementSync12changedRoles',
      )
      return QList[int]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @src.SET
    def _setSrc(self, value: ListElement) -> None:
      """
      Writes Qt's data member 'ListElement * ListModel::ElementSync::src'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import ListElement
      if not isinstance(value, (ListElement, NoneType)):
        raise TypeException('src', value, ListElement, NoneType)
      #  writes the data member ListElement * ListModel::ElementSync::src
      self.uglySide.call(
          'ritual_set_9ListModel11ElementSync3src', self._addressOf(value),
      )

    @target.SET
    def _setTarget(self, value: ListElement) -> None:
      """
      Writes Qt's data member 'ListElement * ListModel::ElementSync::target'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import ListElement
      if not isinstance(value, (ListElement, NoneType)):
        raise TypeException('target', value, ListElement, NoneType)
      #  writes the data member ListElement * ListModel::ElementSync::target
      self.uglySide.call(
          'ritual_set_9ListModel11ElementSync6target',
          self._addressOf(value),
      )

    @srcIndex.SET
    def _setSrcIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int ListModel::ElementSync::srcIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('srcIndex', value, int)
      #  writes the data member int ListModel::ElementSync::srcIndex
      self.uglySide.call(
          'ritual_set_9ListModel11ElementSync8srcIndex', value,
      )

    @targetIndex.SET
    def _setTargetIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int ListModel::ElementSync::targetIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('targetIndex', value, int)
      #  writes the data member int ListModel::ElementSync::targetIndex
      self.uglySide.call(
          'ritual_set_9ListModel11ElementSync11targetIndex', value,
      )

    @changedRoles.SET
    def _setChangedRoles(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      ListModel::ElementSync::changedRoles'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('changedRoles', value, QList[int])
      #  writes the data member QList<int>
      #      ListModel::ElementSync::changedRoles
      self.uglySide.call(
          'ritual_set_9ListModel11ElementSync12changedRoles',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ElementSync:
      """
      Gives a new ListModel::ElementSync made by Qt's copy constructor: a C++
      ListModel::ElementSync of its own, which Python owns, holding what this
      one holds.
      """
      return ListModel.ElementSync(self)

    def __deepcopy__(self, memo: dict) -> ElementSync:
      """As '__copy__': C++ copies a ListModel::ElementSync whole."""
      return ListModel.ElementSync(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'ListModel::ElementSync::ElementSync()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/listmodel-elementsync.html#ElementSync
      """
      #  ListModel::ElementSync::ElementSync()
      self._noteCreation(ListModel.ElementSync, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN9ListModel11ElementSyncC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: ListModel.ElementSync) -> None:
      """
      Notes what was given, for Qt's
      'ListModel::ElementSync::ElementSync(const ListModel::ElementSync
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/listmodel-elementsync.html#ElementSync

      Parameters
      ----------

      other : ListModel.ElementSync
        Passed on as a value: Qt reads the C++ ListModel::ElementSync, which
        stays Python's own.
      """
      #  ListModel::ElementSync::ElementSync(const ListModel::ElementSync
      #      &other)
      self._noteCreation(ListModel.ElementSync, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN9ListModel11ElementSyncC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ListModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ListModel, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_layout = Field()
  m_modelCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layout.GET
  def _getM_layout(self) -> Optional[ListLayout]:
    """
    Reads Qt's data member 'ListLayout * ListModel::m_layout'.
    """
    #  reads the data member ListLayout * ListModel::m_layout
    address = self.uglySide.call('ritual_get_9ListModel8m_layout')
    return ListLayout._cuteAt(address)

  @m_modelCache.GET
  def _getM_modelCache(self) -> Optional[QQmlListModel]:
    """
    Reads Qt's data member 'QQmlListModel * ListModel::m_modelCache'.
    """
    #  reads the data member QQmlListModel * ListModel::m_modelCache
    address = self.uglySide.call('ritual_get_9ListModel12m_modelCache')
    from . import QQmlListModel
    return QQmlListModel._cuteAt(address)

  def roleCount(self) -> int:
    """
    Calls Qt's 'int ListModel::roleCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#roleCount
    """
    #  int ListModel::roleCount() const
    return self.uglySide.call('ritual_ZNK9ListModel9roleCountEv')

  @overload(int)
  def getExistingRole(self, index: int) -> ListLayout.Role:
    """
    Calls Qt's 'const ListLayout::Role &ListModel::getExistingRole(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#getExistingRole

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    ListLayout.Role
      A new cute ListLayout::Role around the copy Qt gave back. Python owns
      it.
    """
    #  const ListLayout::Role &ListModel::getExistingRole(int index) const
    address = self.uglySide.call(
        'ritual_ZNK9ListModel15getExistingRoleEi', index,
    )
    return ListLayout.Role._cuteOwning(address)

  @overload(WAIT['QV4.String'])
  @overload(NoneType)
  def getExistingRole(
      self,
      key: Optional[QV4.String],
  ) -> Optional[ListLayout.Role]:
    """
    Calls Qt's 'const ListLayout::Role
    *ListModel::getExistingRole(QV4::String *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#getExistingRole

    Parameters
    ----------

    key : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ListLayout.Role]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const ListLayout::Role *ListModel::getExistingRole(QV4::String *key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9ListModel15getExistingRoleEPN3QV46StringE',
        self._addressOf(key),
    )
    return ListLayout.Role._cuteAt(address)

  def elementCount(self) -> int:
    """
    Calls Qt's 'int ListModel::elementCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#elementCount
    """
    #  int ListModel::elementCount() const
    return self.uglySide.call('ritual_ZNK9ListModel12elementCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layout.SET
  def _setM_layout(self, value: ListLayout) -> None:
    """
    Writes Qt's data member 'ListLayout * ListModel::m_layout'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (ListLayout, NoneType)):
      raise TypeException('m_layout', value, ListLayout, NoneType)
    #  writes the data member ListLayout * ListModel::m_layout
    self.uglySide.call(
        'ritual_set_9ListModel8m_layout', self._addressOf(value),
    )

  @m_modelCache.SET
  def _setM_modelCache(self, value: QQmlListModel) -> None:
    """
    Writes Qt's data member 'QQmlListModel * ListModel::m_modelCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlListModel
    if not isinstance(value, (QQmlListModel, NoneType)):
      raise TypeException('m_modelCache', value, QQmlListModel, NoneType)
    #  writes the data member QQmlListModel * ListModel::m_modelCache
    self.uglySide.call(
        'ritual_set_9ListModel12m_modelCache', self._addressOf(value),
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

  @overload(ListLayout, QQmlListModel)
  @overload(ListLayout, NoneType)
  @overload(NoneType, QQmlListModel)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      layout: Optional[ListLayout],
      modelCache: Optional[QQmlListModel],
  ) -> None:
    """
    Notes what was given, for Qt's 'ListModel::ListModel(ListLayout *layout,
    QQmlListModel *modelCache)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#ListModel

    Parameters
    ----------

    layout : Optional[ListLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    modelCache : Optional[QQmlListModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ListModel::ListModel(ListLayout *layout, QQmlListModel *modelCache)
    self._noteCreation(ListModel, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN9ListModelC1EP10ListLayoutP13QQmlListModel',
        self._addressOf(layout), self._addressOf(modelCache),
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

  def updateTranslations(self) -> None:
    """
    Calls Qt's 'void ListModel::updateTranslations()'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#updateTranslations
    """
    #  void ListModel::updateTranslations()
    self.uglySide.call('ritual_ZN9ListModel18updateTranslationsEv')

  @overload(str)
  def getOrCreateListRole(self, name: str) -> ListLayout.Role:
    """
    Calls Qt's 'const ListLayout::Role &ListModel::getOrCreateListRole(const
    QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#getOrCreateListRole

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    ListLayout.Role
      A new cute ListLayout::Role around the copy Qt gave back. Python owns
      it.
    """
    #  const ListLayout::Role &ListModel::getOrCreateListRole(const QString
    #      &name)
    address = self.uglySide.call(
        'ritual_ZN9ListModel19getOrCreateListRoleERK7QString', name,
    )
    return ListLayout.Role._cuteOwning(address)

  @overload(int, int, int)
  def move(self, from_: int, to: int, n: int) -> None:
    """
    Calls Qt's 'void ListModel::move(int from, int to, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#move

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    n : int
      Passed on as it is.
    """
    #  void ListModel::move(int from, int to, int n)
    self.uglySide.call('ritual_ZN9ListModel4moveEiii', from_, to, n)

  @overload()
  @overload(int)
  @overload(int, int)
  def updateCacheIndices(self, start: int = 0, end: int = -1) -> None:
    """
    Calls Qt's 'void ListModel::updateCacheIndices(int start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/listmodel.html#updateCacheIndices

    Parameters
    ----------

    start : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    end : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void ListModel::updateCacheIndices(int start, int end)
    self.uglySide.call(
        'ritual_ZN9ListModel18updateCacheIndicesEii', start, end,
    )

  @staticmethod
  def append(*__, **_) -> Never:
    """
    Qt's 'int ListModel::append(QV4::Object *object)': leans on
    'ListElement::setVariantMapProperty(ListLayout::Role const&,
    QMap<QString, QVariant>*)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.append' has no cute function yet. Qt's 'int "
        "ListModel::append(QV4::Object *object)': leans on "
        "'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def appendElement(*__, **_) -> Never:
    """
    Qt's 'int ListModel::appendElement()': leans on
    'ListElement::ListElement()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.appendElement' has no cute function yet. Qt's 'int "
        "ListModel::appendElement()': leans on "
        "'ListElement::ListElement()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def destroy(*__, **_) -> Never:
    """
    Qt's 'void ListModel::destroy()': leans on 'ListElement::ListElement()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.destroy' has no cute function yet. Qt's 'void "
        "ListModel::destroy()': leans on 'ListElement::ListElement()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def getListProperty(*__, **_) -> Never:
    """
    Qt's 'ListModel *ListModel::getListProperty(int elementIndex, const
    ListLayout::Role &role)': leans on 'ListElement::ListElement()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.getListProperty' has no cute function yet. Qt's "
        "'ListModel *ListModel::getListProperty(int elementIndex, const "
        "ListLayout::Role &role)': leans on 'ListElement::ListElement()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def getOrCreateModelObject(*__, **_) -> Never:
    """
    Qt's 'QObject *ListModel::getOrCreateModelObject(QQmlListModel *model,
    int elementIndex)': leans on
    'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'ListModel.getOrCreateModelObject' has no cute function yet. Qt's "
        "'QObject *ListModel::getOrCreateModelObject(QQmlListModel *model, "
        "int elementIndex)': leans on "
        "'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def getProperty(*__, **_) -> Never:
    """
    Qt's 'QVariant ListModel::getProperty(int elementIndex, int roleIndex,
    const QQmlListModel *owner, QV4::ExecutionEngine *eng)': leans on
    'ListElement::ListElement()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.getProperty' has no cute function yet. Qt's 'QVariant "
        "ListModel::getProperty(int elementIndex, int roleIndex, const "
        "QQmlListModel *owner, QV4::ExecutionEngine *eng)': leans on "
        "'ListElement::ListElement()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def insert(*__, **_) -> Never:
    """
    Qt's 'void ListModel::insert(int elementIndex, QV4::Object *object)':
    leans on 'ListElement::setVariantMapProperty(ListLayout::Role const&,
    QMap<QString, QVariant>*)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.insert' has no cute function yet. Qt's 'void "
        "ListModel::insert(int elementIndex, QV4::Object *object)': leans "
        "on 'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def insertElement(*__, **_) -> Never:
    """
    Qt's 'void ListModel::insertElement(int index)': leans on
    'ListElement::ListElement()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.insertElement' has no cute function yet. Qt's 'void "
        "ListModel::insertElement(int index)': leans on "
        "'ListElement::ListElement()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def newElement(*__, **_) -> Never:
    """
    Qt's 'void ListModel::newElement(int index)': leans on
    'ListElement::ListElement()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.newElement' has no cute function yet. Qt's 'void "
        "ListModel::newElement(int index)': leans on "
        "'ListElement::ListElement()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def remove(*__, **_) -> Never:
    """
    Qt's 'QList<std::function<void ()>> ListModel::remove(int index, int
    count)': leans on 'ListElement::ListElement()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.remove' has no cute function yet. Qt's "
        "'QList<std::function<void ()>> ListModel::remove(int index, int "
        "count)': leans on 'ListElement::ListElement()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def resolveSubModel(*__, **_) -> Never:
    """
    Qt's 'ListModel::resolveSubModel': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'ListModel.resolveSubModel' has no cute function yet. Qt's "
        "'ListModel::resolveSubModel': a template: a pattern and no single "
        "function.")

  @staticmethod
  def set(*__, **_) -> Never:
    """
    - Qt's 'void ListModel::set(int elementIndex, QV4::Object *object,
      QList<int> *roles)': leans on
      'ListElement::setVariantMapProperty(ListLayout::Role const&,
      QMap<QString, QVariant>*)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    - Qt's 'void ListModel::set(int elementIndex, QV4::Object *object,
      SetElement reason)': leans on
      'ListElement::setVariantMapProperty(ListLayout::Role const&,
      QMap<QString, QVariant>*)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.set' has no cute function yet. Qt's 'void "
        "ListModel::set(int elementIndex, QV4::Object *object, QList<int> "
        "*roles)': leans on "
        "'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken. Qt's "
        "'void ListModel::set(int elementIndex, QV4::Object *object, "
        "SetElement reason)': leans on "
        "'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setArrayLike(*__, **_) -> Never:
    """
    Qt's 'ListModel::setArrayLike': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'ListModel.setArrayLike' has no cute function yet. Qt's "
        "'ListModel::setArrayLike': a template: a pattern and no single "
        "function.")

  @staticmethod
  def setArrayLikeFast(*__, **_) -> Never:
    """
    Qt's 'ListModel::setArrayLikeFast': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'ListModel.setArrayLikeFast' has no cute function yet. Qt's "
        "'ListModel::setArrayLikeFast': a template: a pattern and no single "
        "function.")

  @staticmethod
  def setExistingProperty(*__, **_) -> Never:
    """
    Qt's 'int ListModel::setExistingProperty(int uid, const QString &key,
    const QV4::Value &data, QV4::ExecutionEngine *eng)': leans on
    'ListElement::setVariantMapProperty(ListLayout::Role const&,
    QMap<QString, QVariant>*)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.setExistingProperty' has no cute function yet. Qt's "
        "'int ListModel::setExistingProperty(int uid, const QString &key, "
        "const QV4::Value &data, QV4::ExecutionEngine *eng)': leans on "
        "'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setOrCreateProperty(*__, **_) -> Never:
    """
    Qt's 'int ListModel::setOrCreateProperty(int elementIndex, const QString
    &key, const QVariant &data)': leans on
    'ListLayout::getRoleOrCreate(QString const&, QVariant const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.setOrCreateProperty' has no cute function yet. Qt's "
        "'int ListModel::setOrCreateProperty(int elementIndex, const "
        "QString &key, const QVariant &data)': leans on "
        "'ListLayout::getRoleOrCreate(QString const&, QVariant const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def sync(*__, **_) -> Never:
    """
    Qt's 'bool ListModel::sync(ListModel *src, ListModel *target)': leans on
    'ListElement::setVariantMapProperty(ListLayout::Role const&,
    QMap<QString, QVariant>*)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListModel.sync' has no cute function yet. Qt's 'bool "
        "ListModel::sync(ListModel *src, ListModel *target)': leans on "
        "'ListElement::setVariantMapProperty(ListLayout::Role const&, "
        "QMap<QString, QVariant>*)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
