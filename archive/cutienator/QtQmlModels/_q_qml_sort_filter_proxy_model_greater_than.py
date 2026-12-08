"""
QQmlSortFilterProxyModelGreaterThan binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlSortFilterProxyModelGreaterThan to be private: it declares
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAbstractItemModel, QModelIndex
  from . import QSortFilterProxyModelHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QModelIndex = WAIT['QModelIndex']
  QSortFilterProxyModelHelper = WAIT['QSortFilterProxyModelHelper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlSortFilterProxyModelGreaterThan(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSortFilterProxyModelGreaterThan: a plain Python
  object standing in front of one C++ QQmlSortFilterProxyModelGreaterThan.

  C++ hands a QQmlSortFilterProxyModelGreaterThan around as a copy, so every
  C++ QQmlSortFilterProxyModelGreaterThan behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QQmlSortFilterProxyModelGreaterThan that has a
  ritual and that Python can call so far, 1 name in all: '__call__'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlSortFilterProxyModelGreaterThan that Python can read are attributes, 4
  in all: 'sort_column', 'source_parent', 'source_model', 'proxy_model'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSortFilterProxyModelGreaterThan::
    ~QQmlSortFilterProxyModelGreaterThan()': the destructor: Python removes
    its C++ QQmlSortFilterProxyModelGreaterThan by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlSortFilterProxyModelGreaterThan is created at the first use,
    not by 'QQmlSortFilterProxyModelGreaterThan(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSortFilterProxyModelGreaterThan back gives a copy
    the ritual made for Python, in a new cute
    QQmlSortFilterProxyModelGreaterThan.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSortFilterProxyModelGreaterThan'

  #  Qt's '~QQmlSortFilterProxyModelGreaterThan()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlSortFilterProxyModelGreaterThan
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QQmlSortFilterProxyModelGreaterThanD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSortFilterProxyModelGreaterThan, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sort_column = Field()
  source_parent = Field()
  source_model = Field()
  proxy_model = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sort_column.GET
  def _getSort_column(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlSortFilterProxyModelGreaterThan::sort_column'.
    """
    #  reads the data member int
    #      QQmlSortFilterProxyModelGreaterThan::sort_column
    return self.uglySide.call(
        'ritual_get_35QQmlSortFilterProxyModelGreaterThan11sort_column',
    )

  @source_parent.GET
  def _getSource_parent(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex
    QQmlSortFilterProxyModelGreaterThan::source_parent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlSortFilterProxyModelGreaterThan. It keeps this object alive
    while it is held.
    """
    #  reads the data member QModelIndex
    #      QQmlSortFilterProxyModelGreaterThan::source_parent
    address = self.uglySide.call(
        'ritual_get_35QQmlSortFilterProxyModelGreaterThan13source_parent',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @source_model.GET
  def _getSource_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'const QAbstractItemModel *
    QQmlSortFilterProxyModelGreaterThan::source_model'.
    """
    #  reads the data member const QAbstractItemModel *
    #      QQmlSortFilterProxyModelGreaterThan::source_model
    address = self.uglySide.call(
        'ritual_get_35QQmlSortFilterProxyModelGreaterThan12source_model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @proxy_model.GET
  def _getProxy_model(self) -> Optional[QSortFilterProxyModelHelper]:
    """
    Reads Qt's data member 'const QSortFilterProxyModelHelper *
    QQmlSortFilterProxyModelGreaterThan::proxy_model'.
    """
    #  reads the data member const QSortFilterProxyModelHelper *
    #      QQmlSortFilterProxyModelGreaterThan::proxy_model
    address = self.uglySide.call(
        'ritual_get_35QQmlSortFilterProxyModelGreaterThan11proxy_model',
    )
    from . import QSortFilterProxyModelHelper
    return QSortFilterProxyModelHelper._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sort_column.SET
  def _setSort_column(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlSortFilterProxyModelGreaterThan::sort_column'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sort_column', value, int)
    #  writes the data member int
    #      QQmlSortFilterProxyModelGreaterThan::sort_column
    self.uglySide.call(
        'ritual_set_35QQmlSortFilterProxyModelGreaterThan11sort_column',
        value,
    )

  @source_parent.SET
  def _setSource_parent(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex
    QQmlSortFilterProxyModelGreaterThan::source_parent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('source_parent', value, QModelIndex)
    #  writes the data member QModelIndex
    #      QQmlSortFilterProxyModelGreaterThan::source_parent
    self.uglySide.call(
        'ritual_set_35QQmlSortFilterProxyModelGreaterThan13source_parent',
        self._valueOf(value),
    )

  @source_model.SET
  def _setSource_model(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'const QAbstractItemModel *
    QQmlSortFilterProxyModelGreaterThan::source_model'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException(
          'source_model', value, QAbstractItemModel, NoneType)
    #  writes the data member const QAbstractItemModel *
    #      QQmlSortFilterProxyModelGreaterThan::source_model
    self.uglySide.call(
        'ritual_set_35QQmlSortFilterProxyModelGreaterThan12source_model',
        self._addressOf(value),
    )

  @proxy_model.SET
  def _setProxy_model(self, value: QSortFilterProxyModelHelper) -> None:
    """
    Writes Qt's data member 'const QSortFilterProxyModelHelper *
    QQmlSortFilterProxyModelGreaterThan::proxy_model'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSortFilterProxyModelHelper
    if not isinstance(value, (QSortFilterProxyModelHelper, NoneType)):
      raise TypeException(
          'proxy_model', value, QSortFilterProxyModelHelper, NoneType)
    #  writes the data member const QSortFilterProxyModelHelper *
    #      QQmlSortFilterProxyModelGreaterThan::proxy_model
    self.uglySide.call(
        'ritual_set_35QQmlSortFilterProxyModelGreaterThan11proxy_model',
        self._addressOf(value, 'QSortFilterProxyModelHelper'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlSortFilterProxyModelGreaterThan:
    """
    Gives a new QQmlSortFilterProxyModelGreaterThan made by Qt's copy
    constructor: a C++ QQmlSortFilterProxyModelGreaterThan of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlSortFilterProxyModelGreaterThan(self)

  def __deepcopy__(self, memo: dict) -> QQmlSortFilterProxyModelGreaterThan:
    """As '__copy__': C++ copies a QQmlSortFilterProxyModelGreaterThan whole."""
    return QQmlSortFilterProxyModelGreaterThan(self)

  @overload(int, int)
  def __call__(self, r1: int, r2: int) -> bool:
    """
    Calls Qt's 'bool QQmlSortFilterProxyModelGreaterThan::operator()(int r1,
    int r2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortfilterproxymodelgreaterthan.html

    Parameters
    ----------

    r1 : int
      Passed on as it is.

    r2 : int
      Passed on as it is.
    """
    #  bool QQmlSortFilterProxyModelGreaterThan::operator()(int r1, int r2)
    #      const
    return self.uglySide.call(
        'ritual_ZNK35QQmlSortFilterProxyModelGreaterThanclEii', r1, r2,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      int, QModelIndex, QAbstractItemModel, QSortFilterProxyModelHelper,
  )
  @overload(int, QModelIndex, QAbstractItemModel, NoneType)
  @overload(int, QModelIndex, NoneType, QSortFilterProxyModelHelper)
  @overload(int, QModelIndex, NoneType, NoneType)
  def __init__(
      self,
      column: int,
      parent: QModelIndex,
      source: Optional[QAbstractItemModel],
      helper: Optional[QSortFilterProxyModelHelper],
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlSortFilterProxyModelGreaterThan::
    QQmlSortFilterProxyModelGreaterThan(int column, const QModelIndex
    &parent, const QAbstractItemModel *source, const
    QSortFilterProxyModelHelper *helper)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortfilterproxymodelgreaterthan.html

    Parameters
    ----------

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    source : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    helper : Optional[QSortFilterProxyModelHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSortFilterProxyModelGreaterThan::
    #      QQmlSortFilterProxyModelGreaterThan(int column, const QModelIndex
    #      &parent, const QAbstractItemModel *source, const
    #      QSortFilterProxyModelHelper *helper)
    self._noteCreation(
        QQmlSortFilterProxyModelGreaterThan, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN35QQmlSortFilterProxyModelGreaterThanC1EiRK11QModelIn'
            'dexPK18QAbstractItemModelPK27QSortFilterProxyModelHelper',
            column, self._valueOf(parent), self._addressOf(source),
            self._addressOf(helper, 'QSortFilterProxyModelHelper'),
        ))

  @overload(THIS)
  def __init__(self, other: QQmlSortFilterProxyModelGreaterThan) -> None:
    """
    Notes what was given, for Qt's 'QQmlSortFilterProxyModelGreaterThan::
    QQmlSortFilterProxyModelGreaterThan(const
    QQmlSortFilterProxyModelGreaterThan &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortfilterproxymodelgreaterthan.html

    Parameters
    ----------

    other : QQmlSortFilterProxyModelGreaterThan
      Passed on as a value: Qt reads the C++
      QQmlSortFilterProxyModelGreaterThan, which stays Python's own.
    """
    #  QQmlSortFilterProxyModelGreaterThan::
    #      QQmlSortFilterProxyModelGreaterThan(const
    #      QQmlSortFilterProxyModelGreaterThan &other)
    self._noteCreation(
        QQmlSortFilterProxyModelGreaterThan, lambda: Rituals.callFrom(
            'QtQmlModels',
            'ritual_ZN35QQmlSortFilterProxyModelGreaterThanC1ERKS_',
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
