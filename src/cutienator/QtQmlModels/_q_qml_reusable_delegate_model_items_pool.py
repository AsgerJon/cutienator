"""
QQmlReusableDelegateModelItemsPool binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlReusableDelegateModelItemsPool to be private: it declares the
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
  from typing import Never, Optional

  from ..QtQml import QQmlComponent
  from . import QQmlDelegateModelItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponent = WAIT['QQmlComponent']
  QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlReusableDelegateModelItemsPool(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlReusableDelegateModelItemsPool: a plain Python
  object standing in front of one C++ QQmlReusableDelegateModelItemsPool.

  C++ hands a QQmlReusableDelegateModelItemsPool around as a copy, so every
  C++ QQmlReusableDelegateModelItemsPool behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QQmlReusableDelegateModelItemsPool that has a ritual
  and that Python can call so far, 3 names in all: 'insertItem', 'takeItem',
  'size'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlReusableDelegateModelItemsPool::drain(int maxPoolTime,
    std::function<void (QQmlDelegateModelItem *)> releaseItem)': takes a type
    Python has no way to hand over yet.
  - Qt's
    'QQmlReusableDelegateModelItemsPool::~QQmlReusableDelegateModelItemsPool(
    )': the destructor: Python removes its C++
    QQmlReusableDelegateModelItemsPool by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQmlReusableDelegateModelItemsPool is created at the first use,
    not by 'QQmlReusableDelegateModelItemsPool(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlReusableDelegateModelItemsPool back gives a copy
    the ritual made for Python, in a new cute
    QQmlReusableDelegateModelItemsPool.
  - Each name of Qt's QQmlReusableDelegateModelItemsPool that has no cute
    function yet, 'drain', 'reuseItem', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlReusableDelegateModelItemsPool, each a
  #  class in here as in C++.

  class PoolItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlReusableDelegateModelItemsPool::PoolItem: a
    plain Python object standing in front of one C++
    QQmlReusableDelegateModelItemsPool::PoolItem.

    C++ hands a QQmlReusableDelegateModelItemsPool::PoolItem around as a
    copy, so every C++ QQmlReusableDelegateModelItemsPool::PoolItem behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlReusableDelegateModelItemsPool::PoolItem yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQmlReusableDelegateModelItemsPool::PoolItem that Python can read
    are attributes, 2 in all: 'item', 'poolTime'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlReusableDelegateModelItemsPool::PoolItem::~PoolItem()': the
      destructor: Python removes its C++
      QQmlReusableDelegateModelItemsPool::PoolItem by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQmlReusableDelegateModelItemsPool::PoolItem is created at the
      first use, not by 'QQmlReusableDelegateModelItemsPool::PoolItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlReusableDelegateModelItemsPool::PoolItem back
      gives a copy the ritual made for Python, in a new cute
      QQmlReusableDelegateModelItemsPool::PoolItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlReusableDelegateModelItemsPool::PoolItem'

    #  Qt's '~QQmlReusableDelegateModelItemsPool::PoolItem()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQmlReusableDelegateModelItemsPool::PoolItem behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN34QQmlReusableDelegateModelItemsPool8PoolItemD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlReusableDelegateModelItemsPool::PoolItem,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    item = Field()
    poolTime = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQmlDelegateModelItem]:
      """
      Reads Qt's data member 'QQmlDelegateModelItem *
      QQmlReusableDelegateModelItemsPool::PoolItem::item'.
      """
      #  reads the data member QQmlDelegateModelItem *
      #      QQmlReusableDelegateModelItemsPool::PoolItem::item
      address = self.uglySide.call(
          'ritual_get_34QQmlReusableDelegateModelItemsPool8PoolItem4item',
      )
      from . import QQmlDelegateModelItem
      return QQmlDelegateModelItem._cuteAt(address)

    @poolTime.GET
    def _getPoolTime(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime'.
      """
      #  reads the data member int
      #      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime
      return self.uglySide.call(
          'ritual_get_34QQmlReusableDelegateModelItemsPool8PoolItem8poolTim'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QQmlDelegateModelItem) -> None:
      """
      Writes Qt's data member 'QQmlDelegateModelItem *
      QQmlReusableDelegateModelItemsPool::PoolItem::item'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQmlDelegateModelItem
      if not isinstance(value, (QQmlDelegateModelItem, NoneType)):
        raise TypeException('item', value, QQmlDelegateModelItem, NoneType)
      #  writes the data member QQmlDelegateModelItem *
      #      QQmlReusableDelegateModelItemsPool::PoolItem::item
      self.uglySide.call(
          'ritual_set_34QQmlReusableDelegateModelItemsPool8PoolItem4item',
          self._addressOf(value),
      )

    @poolTime.SET
    def _setPoolTime(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('poolTime', value, int)
      #  writes the data member int
      #      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime
      self.uglySide.call(
          'ritual_set_34QQmlReusableDelegateModelItemsPool8PoolItem8poolTim'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PoolItem:
      """
      Gives a new QQmlReusableDelegateModelItemsPool::PoolItem made by Qt's
      copy constructor: a C++ QQmlReusableDelegateModelItemsPool::PoolItem of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlReusableDelegateModelItemsPool.PoolItem(self)

    def __deepcopy__(self, memo: dict) -> PoolItem:
      """As '__copy__': C++ copies a QQmlReusableDelegateModelItemsPool::PoolItem whole."""
      return QQmlReusableDelegateModelItemsPool.PoolItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlReusableDelegateModelItemsPool::PoolItem::PoolItem()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool-poolitem.html
      """
      #  QQmlReusableDelegateModelItemsPool::PoolItem::PoolItem()
      self._noteCreation(
          QQmlReusableDelegateModelItemsPool.PoolItem,
          lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN34QQmlReusableDelegateModelItemsPool8PoolItemC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlReusableDelegateModelItemsPool.PoolItem,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlReusableDelegateModelItemsPool::PoolItem::PoolItem(const
      QQmlReusableDelegateModelItemsPool::PoolItem &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool-poolitem.html

      Parameters
      ----------

      other : QQmlReusableDelegateModelItemsPool.PoolItem
        Passed on as a value: Qt reads the C++
        QQmlReusableDelegateModelItemsPool::PoolItem, which stays Python's
        own.
      """
      #  QQmlReusableDelegateModelItemsPool::PoolItem::PoolItem(const
      #      QQmlReusableDelegateModelItemsPool::PoolItem &other)
      self._noteCreation(
          QQmlReusableDelegateModelItemsPool.PoolItem,
          lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN34QQmlReusableDelegateModelItemsPool8PoolItemC1ERKS'
              '0_',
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
  __qt_class__ = 'QQmlReusableDelegateModelItemsPool'

  #  Qt's '~QQmlReusableDelegateModelItemsPool()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlReusableDelegateModelItemsPool
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QQmlReusableDelegateModelItemsPoolD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlReusableDelegateModelItemsPool:
    """
    Gives a new QQmlReusableDelegateModelItemsPool made by Qt's copy
    constructor: a C++ QQmlReusableDelegateModelItemsPool of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlReusableDelegateModelItemsPool(self)

  def __deepcopy__(self, memo: dict) -> QQmlReusableDelegateModelItemsPool:
    """As '__copy__': C++ copies a QQmlReusableDelegateModelItemsPool whole."""
    return QQmlReusableDelegateModelItemsPool(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlReusableDelegateModelItemsPool::QQmlReusableDelegateModelItemsPool(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool.html
    """
    #  QQmlReusableDelegateModelItemsPool::
    #      QQmlReusableDelegateModelItemsPool()
    self._noteCreation(
        QQmlReusableDelegateModelItemsPool, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN34QQmlReusableDelegateModelItemsPoolC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlReusableDelegateModelItemsPool) -> None:
    """
    Notes what was given, for Qt's
    'QQmlReusableDelegateModelItemsPool::QQmlReusableDelegateModelItemsPool(
    const QQmlReusableDelegateModelItemsPool &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool.html

    Parameters
    ----------

    other : QQmlReusableDelegateModelItemsPool
      Passed on as a value: Qt reads the C++
      QQmlReusableDelegateModelItemsPool, which stays Python's own.
    """
    #  QQmlReusableDelegateModelItemsPool::
    #      QQmlReusableDelegateModelItemsPool(const
    #      QQmlReusableDelegateModelItemsPool &other)
    self._noteCreation(
        QQmlReusableDelegateModelItemsPool, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN34QQmlReusableDelegateModelItemsPoolC1ERKS_',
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

  @overload(QQmlDelegateModelItem)
  @overload(NoneType)
  def insertItem(self, modelItem: Optional[QQmlDelegateModelItem]) -> bool:
    """
    Calls Qt's 'bool
    QQmlReusableDelegateModelItemsPool::insertItem(QQmlDelegateModelItem
    *modelItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool.html#insertItem

    Parameters
    ----------

    modelItem : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlReusableDelegateModelItemsPool::insertItem(
    #      QQmlDelegateModelItem *modelItem)
    return self.uglySide.call(
        'ritual_ZN34QQmlReusableDelegateModelItemsPool10insertItemEP21QQmlD'
        'elegateModelItem',
        self._addressOf(modelItem),
    )

  @overload(QQmlComponent, int)
  @overload(NoneType, int)
  def takeItem(
      self,
      delegate: Optional[QQmlComponent],
      newIndexHint: int,
  ) -> Optional[QQmlDelegateModelItem]:
    """
    Calls Qt's 'QQmlDelegateModelItem
    *QQmlReusableDelegateModelItemsPool::takeItem(const QQmlComponent
    *delegate, int newIndexHint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool.html#takeItem

    Parameters
    ----------

    delegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newIndexHint : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlDelegateModelItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModelItem
    #      *QQmlReusableDelegateModelItemsPool::takeItem(const QQmlComponent
    #      *delegate, int newIndexHint)
    address = self.uglySide.call(
        'ritual_ZN34QQmlReusableDelegateModelItemsPool8takeItemEPK13QQmlCom'
        'ponenti',
        self._addressOf(delegate), newIndexHint,
    )
    from . import QQmlDelegateModelItem
    return QQmlDelegateModelItem._cuteAt(address)

  def size(self) -> int:
    """
    Calls Qt's 'int QQmlReusableDelegateModelItemsPool::size()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlreusabledelegatemodelitemspool.html#size
    """
    #  int QQmlReusableDelegateModelItemsPool::size()
    return self.uglySide.call(
        'ritual_ZN34QQmlReusableDelegateModelItemsPool4sizeEv',
    )

  @staticmethod
  def drain(*__, **_) -> Never:
    """
    Qt's 'void QQmlReusableDelegateModelItemsPool::drain(int maxPoolTime,
    std::function<void (QQmlDelegateModelItem *)> releaseItem)': takes a type
    Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlReusableDelegateModelItemsPool.drain' has no cute function "
        "yet. Qt's 'void QQmlReusableDelegateModelItemsPool::drain(int "
        "maxPoolTime, std::function<void (QQmlDelegateModelItem *)> "
        "releaseItem)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def reuseItem(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlReusableDelegateModelItemsPool::reuseItem(QQmlDelegateModelItem
    *item, int newModelIndex)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlReusableDelegateModelItemsPool.reuseItem' has no cute "
        "function yet. Qt's 'void "
        "QQmlReusableDelegateModelItemsPool::reuseItem(QQmlDelegateModelItem"
        " *item, int newModelIndex)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
