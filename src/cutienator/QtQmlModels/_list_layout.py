"""
ListLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ListLayout to be private: it declares the class in a header it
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ListLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ListLayout: a plain Python object standing in front
  of one C++ ListLayout.

  C++ hands a ListLayout around as a copy, so every C++ ListLayout behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ListLayout that has a ritual and that Python can
  call so far, 3 names in all: 'getExistingRole', 'roleCount', 'sync'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  ListLayout that Python can read are attributes, 3 in all: 'currentBlock',
  'currentBlockOffset', 'roles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ListLayout::~ListLayout()': the destructor: Python removes its C++
    ListLayout by it, and has no other use for it.
  - Qt's 'const Role &ListLayout::getRoleOrCreate(QV4::String *key,
    Role::DataType type)': names the enum 'ListLayout::Role::DataType', whose
    class cannot be named here.
  - Qt's 'const Role &ListLayout::createRole(const QString &key,
    Role::DataType type)': names the enum 'ListLayout::Role::DataType', whose
    class cannot be named here.
  - Qt's 'ListLayout::ListLayout(const ListLayout &other)': takes in Python
    what 'ListLayout::ListLayout(const ListLayout *other)' takes.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'ListLayout.

  What to expect
  --------------

  - The C++ ListLayout is created at the first use, not by 'ListLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ListLayout back gives a copy the ritual made for
    Python, in a new cute ListLayout.
  - Each name of Qt's ListLayout that has no cute function yet, 'createRole',
    'getRoleOrCreate', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside ListLayout, each a class in here as in C++.

  class Role(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's ListLayout::Role: a plain Python object standing in
    front of one C++ ListLayout::Role.

    C++ hands a ListLayout::Role around as a copy, so every C++
    ListLayout::Role behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's ListLayout::Role yet. It can be made from Python, in
    2 ways; see '__init__'. The data members of Qt's ListLayout::Role that
    Python can read are attributes, 6 in all: 'name', 'type', 'blockIndex',
    'blockOffset', 'index', 'subLayout'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ListLayout::Role::~Role()': the destructor: Python removes its
      C++ ListLayout::Role by it, and has no other use for it.
    - Qt's 'ListLayout::Role::Role(const ListLayout::Role &other)': takes in
      Python what 'ListLayout::Role::Role(const Role *other)' takes.

    What to expect
    --------------

    - The C++ ListLayout::Role is created at the first use, not by
      'ListLayout::Role(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a ListLayout::Role back gives a copy the ritual made
      for Python, in a new cute ListLayout::Role.
    """

    #  The enums Qt writes inside ListLayout::Role, each a class in here as
    #  in C++, and the names Qt has for the combinations of its flags enums.

    class DataType(CuteNum):
      """
      The enum 'ListLayout::Role::DataType' of Qt, with the 11 names Qt gives
      in it.
      """

      Invalid = Kee[int](-1)
      String = Kee[int](0)
      Number = Kee[int](1)
      Bool = Kee[int](2)
      List = Kee[int](3)
      QObject = Kee[int](4)
      VariantMap = Kee[int](5)
      DateTime = Kee[int](6)
      Url = Kee[int](7)
      Function = Kee[int](8)
      MaxDataType = Kee[int](9)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'ListLayout::Role'

    #  Qt's '~ListLayout::Role()'. Naming it makes this a value class: Python
    #  owns every C++ ListLayout::Role behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN10ListLayout4RoleD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's ListLayout::Role, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    type = Field()
    blockIndex = Field()
    blockOffset = Field()
    index = Field()
    subLayout = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString ListLayout::Role::name'.
      """
      #  reads the data member QString ListLayout::Role::name
      return self.uglySide.call('ritual_get_10ListLayout4Role4name')

    @type.GET
    def _getType(self) -> DataType:
      """
      Reads Qt's data member 'ListLayout::Role::DataType
      ListLayout::Role::type'.
      """
      #  reads the data member DataType ListLayout::Role::type
      return ListLayout.Role.DataType(self.uglySide.call(
          'ritual_get_10ListLayout4Role4type',
      ))

    @blockIndex.GET
    def _getBlockIndex(self) -> int:
      """
      Reads Qt's data member 'int ListLayout::Role::blockIndex'.
      """
      #  reads the data member int ListLayout::Role::blockIndex
      return self.uglySide.call('ritual_get_10ListLayout4Role10blockIndex')

    @blockOffset.GET
    def _getBlockOffset(self) -> int:
      """
      Reads Qt's data member 'int ListLayout::Role::blockOffset'.
      """
      #  reads the data member int ListLayout::Role::blockOffset
      return self.uglySide.call('ritual_get_10ListLayout4Role11blockOffset')

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int ListLayout::Role::index'.
      """
      #  reads the data member int ListLayout::Role::index
      return self.uglySide.call('ritual_get_10ListLayout4Role5index')

    @subLayout.GET
    def _getSubLayout(self) -> Optional[ListLayout]:
      """
      Reads Qt's data member 'ListLayout * ListLayout::Role::subLayout'.
      """
      #  reads the data member ListLayout * ListLayout::Role::subLayout
      address = self.uglySide.call('ritual_get_10ListLayout4Role9subLayout')
      return ListLayout._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString ListLayout::Role::name'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString ListLayout::Role::name
      self.uglySide.call('ritual_set_10ListLayout4Role4name', value)

    @type.SET
    def _setType(self, value: DataType) -> None:
      """
      Writes Qt's data member 'ListLayout::Role::DataType
      ListLayout::Role::type'. Anything but what the member holds is refused
      with 'TypeException'.
      """
      if not isinstance(value, ListLayout.Role.DataType):
        raise TypeException('type', value, ListLayout.Role.DataType)
      #  writes the data member DataType ListLayout::Role::type
      self.uglySide.call('ritual_set_10ListLayout4Role4type', value.value)

    @blockIndex.SET
    def _setBlockIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int ListLayout::Role::blockIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('blockIndex', value, int)
      #  writes the data member int ListLayout::Role::blockIndex
      self.uglySide.call('ritual_set_10ListLayout4Role10blockIndex', value)

    @blockOffset.SET
    def _setBlockOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int ListLayout::Role::blockOffset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('blockOffset', value, int)
      #  writes the data member int ListLayout::Role::blockOffset
      self.uglySide.call('ritual_set_10ListLayout4Role11blockOffset', value)

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int ListLayout::Role::index'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int ListLayout::Role::index
      self.uglySide.call('ritual_set_10ListLayout4Role5index', value)

    @subLayout.SET
    def _setSubLayout(self, value: ListLayout) -> None:
      """
      Writes Qt's data member 'ListLayout * ListLayout::Role::subLayout'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (ListLayout, NoneType)):
        raise TypeException('subLayout', value, ListLayout, NoneType)
      #  writes the data member ListLayout * ListLayout::Role::subLayout
      self.uglySide.call(
          'ritual_set_10ListLayout4Role9subLayout', self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'ListLayout::Role::Role()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/listlayout-role.html#Role
      """
      #  ListLayout::Role::Role()
      self._noteCreation(ListLayout.Role, lambda: Rituals.call(
          'ritual_ZN10ListLayout4RoleC1Ev',
      ))

    @overload(THIS)
    @overload(NoneType)
    def __init__(self, other: Optional[ListLayout.Role]) -> None:
      """
      Notes what was given, for Qt's 'ListLayout::Role::Role(const Role
      *other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/listlayout-role.html#Role

      Parameters
      ----------

      other : Optional[ListLayout.Role]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ListLayout::Role::Role(const Role *other)
      self._noteCreation(ListLayout.Role, lambda: Rituals.call(
          'ritual_ZN10ListLayout4RoleC1EPKS0_', self._addressOf(other),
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

  #  Qt's 'QList<ListLayout::Role *>': the list of ListLayout::Role, which
  #  'QList[Role]' gives. It is made here, so that there is one as soon as
  #  there can be a ListLayout::Role.
  QList.createKind(
      Role, 'address',
      make='ritual_list_make_ListLayout__Role_ptr',
      add='ritual_list_add_ListLayout__Role_ptr',
      size='ritual_list_size_ListLayout__Role_ptr',
      at='ritual_list_at_ListLayout__Role_ptr',
      drop='ritual_list_drop_ListLayout__Role_ptr',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  @overload(THIS, NoneType)
  @overload(NoneType, THIS)
  @overload(NoneType, NoneType)
  def sync(src: Optional[ListLayout], target: Optional[ListLayout]) -> None:
    """
    Calls Qt's 'void ListLayout::sync(ListLayout *src, ListLayout *target)'.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#sync

    Parameters
    ----------

    src : Optional[ListLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[ListLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ListLayout::sync(ListLayout *src, ListLayout *target)
    Rituals.call(
        'ritual_ZN10ListLayout4syncEPS_S0_',
        CuteMixin._addressOf(src), CuteMixin._addressOf(target),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ListLayout'

  #  Qt's '~ListLayout()'. Naming it makes this a value class: Python owns
  #  every C++ ListLayout behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10ListLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ListLayout, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  currentBlock = Field()
  currentBlockOffset = Field()
  roles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentBlock.GET
  def _getCurrentBlock(self) -> int:
    """
    Reads Qt's data member 'int ListLayout::currentBlock'.
    """
    #  reads the data member int ListLayout::currentBlock
    return self.uglySide.call('ritual_get_10ListLayout12currentBlock')

  @currentBlockOffset.GET
  def _getCurrentBlockOffset(self) -> int:
    """
    Reads Qt's data member 'int ListLayout::currentBlockOffset'.
    """
    #  reads the data member int ListLayout::currentBlockOffset
    return self.uglySide.call('ritual_get_10ListLayout18currentBlockOffset')

  @roles.GET
  def _getRoles(self) -> QList[Role]:
    """
    Reads Qt's data member 'QList<ListLayout::Role *> ListLayout::roles' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ListLayout. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Role *> ListLayout::roles
    address = self.uglySide.call('ritual_get_10ListLayout5roles')
    return QList[ListLayout.Role]._cuteInside(address, self)

  @overload(int)
  def getExistingRole(self, index: int) -> Role:
    """
    Calls Qt's 'const Role &ListLayout::getExistingRole(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#getExistingRole

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Role
      A new cute ListLayout::Role around the copy Qt gave back. Python owns
      it.
    """
    #  const Role &ListLayout::getExistingRole(int index) const
    address = self.uglySide.call(
        'ritual_ZNK10ListLayout15getExistingRoleEi', index,
    )
    return ListLayout.Role._cuteOwning(address)

  @overload(str)
  def getExistingRole(self, key: str) -> Optional[Role]:
    """
    Calls Qt's 'const Role *ListLayout::getExistingRole(const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#getExistingRole

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[Role]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Role *ListLayout::getExistingRole(const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK10ListLayout15getExistingRoleERK7QString', key,
    )
    return ListLayout.Role._cuteAt(address)

  @overload(WAIT['QV4.String'])
  @overload(NoneType)
  def getExistingRole(self, key: Optional[QV4.String]) -> Optional[Role]:
    """
    Calls Qt's 'const Role *ListLayout::getExistingRole(QV4::String *key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#getExistingRole

    Parameters
    ----------

    key : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Role]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Role *ListLayout::getExistingRole(QV4::String *key) const
    address = self.uglySide.call(
        'ritual_ZNK10ListLayout15getExistingRoleEPN3QV46StringE',
        self._addressOf(key),
    )
    return ListLayout.Role._cuteAt(address)

  def roleCount(self) -> int:
    """
    Calls Qt's 'int ListLayout::roleCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#roleCount
    """
    #  int ListLayout::roleCount() const
    return self.uglySide.call('ritual_ZNK10ListLayout9roleCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentBlock.SET
  def _setCurrentBlock(self, value: int) -> None:
    """
    Writes Qt's data member 'int ListLayout::currentBlock'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentBlock', value, int)
    #  writes the data member int ListLayout::currentBlock
    self.uglySide.call('ritual_set_10ListLayout12currentBlock', value)

  @currentBlockOffset.SET
  def _setCurrentBlockOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int ListLayout::currentBlockOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentBlockOffset', value, int)
    #  writes the data member int ListLayout::currentBlockOffset
    self.uglySide.call('ritual_set_10ListLayout18currentBlockOffset', value)

  @roles.SET
  def _setRoles(self, value: QList[Role]) -> None:
    """
    Writes Qt's data member 'QList<ListLayout::Role *> ListLayout::roles'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[ListLayout.Role](value)
    if not isinstance(value, QList[ListLayout.Role]):
      raise TypeException('roles', value, QList[ListLayout.Role])
    #  writes the data member QList<Role *> ListLayout::roles
    self.uglySide.call('ritual_set_10ListLayout5roles', self._valueOf(value))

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
    Notes what was given, for Qt's 'ListLayout::ListLayout()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#ListLayout
    """
    #  ListLayout::ListLayout()
    self._noteCreation(ListLayout, lambda: Rituals.call(
        'ritual_ZN10ListLayoutC1Ev',
    ))

  @overload(THIS)
  @overload(NoneType)
  def __init__(self, other: Optional[ListLayout]) -> None:
    """
    Notes what was given, for Qt's 'ListLayout::ListLayout(const ListLayout
    *other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/listlayout.html#ListLayout

    Parameters
    ----------

    other : Optional[ListLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ListLayout::ListLayout(const ListLayout *other)
    self._noteCreation(ListLayout, lambda: Rituals.call(
        'ritual_ZN10ListLayoutC1EPKS_', self._addressOf(other),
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
  def createRole(*__, **_) -> Never:
    """
    Qt's 'const Role &ListLayout::createRole(const QString &key,
    Role::DataType type)': names the enum 'ListLayout::Role::DataType', whose
    class cannot be named here.
    """
    raise NotImplementedError(
        "'ListLayout.createRole' has no cute function yet. Qt's 'const Role "
        "&ListLayout::createRole(const QString &key, Role::DataType type)': "
        "names the enum 'ListLayout::Role::DataType', whose class cannot be "
        "named here.")

  @staticmethod
  def getRoleOrCreate(*__, **_) -> Never:
    """
    - Qt's 'const Role &ListLayout::getRoleOrCreate(QV4::String *key,
      Role::DataType type)': names the enum 'ListLayout::Role::DataType',
      whose class cannot be named here.
    - Qt's 'const Role &ListLayout::getRoleOrCreate(const QString &key,
      Role::DataType type)': Qt's library has no name for it, and its code in
      Qt's source does not compile apart from its file: use of undeclared
      identifier 'roleTypeName'.
    - Qt's 'const Role *ListLayout::getRoleOrCreate(const QString &key, const
      QVariant &data)': leans on 'ListLayout::getRoleOrCreate(QString const&,
      ListLayout::Role::DataType)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ListLayout.getRoleOrCreate' has no cute function yet. Qt's 'const "
        "Role &ListLayout::getRoleOrCreate(QV4::String *key, Role::DataType "
        "type)': names the enum 'ListLayout::Role::DataType', whose class "
        "cannot be named here. Qt's 'const Role "
        "&ListLayout::getRoleOrCreate(const QString &key, Role::DataType "
        "type)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'roleTypeName'. Qt's 'const Role "
        "*ListLayout::getRoleOrCreate(const QString &key, const QVariant "
        "&data)': leans on 'ListLayout::getRoleOrCreate(QString const&, "
        "ListLayout::Role::DataType)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
