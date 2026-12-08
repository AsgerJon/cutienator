"""
QTreeWidgetItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTreeWidgetItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QTreeWidgetItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTreeWidgetItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTreeWidgetItemPrivate: a plain Python object
  standing in front of one C++ QTreeWidgetItemPrivate.

  C++ hands a QTreeWidgetItemPrivate around as a copy, so every C++
  QTreeWidgetItemPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTreeWidgetItemPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'propagateDisabled',
  'updateHiddenStatus', 'sortChildren'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTreeWidgetItemPrivate that
  Python can read are attributes, 7 in all: 'q', 'display', 'disabled',
  'selected', 'hidden', 'rowGuess', 'policy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTreeWidgetItemPrivate::~QTreeWidgetItemPrivate()': the destructor:
    Python removes its C++ QTreeWidgetItemPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTreeWidgetItemPrivate is created at the first use, not by
    'QTreeWidgetItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTreeWidgetItemPrivate back gives a copy the ritual
    made for Python, in a new cute QTreeWidgetItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTreeWidgetItemPrivate'

  #  What C++ makes a QTreeWidgetItemPrivate of, unasked, where a
  #  QTreeWidgetItemPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTreeWidgetItemPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTreeWidgetItem',)

  #  Qt's '~QTreeWidgetItemPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QTreeWidgetItemPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QTreeWidgetItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTreeWidgetItemPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  display = Field()
  disabled = Field()
  selected = Field()
  hidden = Field()
  rowGuess = Field()
  policy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QTreeWidgetItem]:
    """
    Reads Qt's data member 'QTreeWidgetItem * QTreeWidgetItemPrivate::q'.
    """
    #  reads the data member QTreeWidgetItem * QTreeWidgetItemPrivate::q
    address = self.uglySide.call('ritual_get_22QTreeWidgetItemPrivate1q')
    return QTreeWidgetItem._cuteAt(address)

  @display.GET
  def _getDisplay(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QTreeWidgetItemPrivate::display' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTreeWidgetItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariantList QTreeWidgetItemPrivate::display
    address = self.uglySide.call(
        'ritual_get_22QTreeWidgetItemPrivate7display',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @disabled.GET
  def _getDisabled(self) -> int:
    """
    Reads Qt's data member 'uint QTreeWidgetItemPrivate::disabled'.
    """
    #  reads the data member uint QTreeWidgetItemPrivate::disabled
    return self.uglySide.call('ritual_get_22QTreeWidgetItemPrivate8disabled')

  @selected.GET
  def _getSelected(self) -> int:
    """
    Reads Qt's data member 'uint QTreeWidgetItemPrivate::selected'.
    """
    #  reads the data member uint QTreeWidgetItemPrivate::selected
    return self.uglySide.call('ritual_get_22QTreeWidgetItemPrivate8selected')

  @hidden.GET
  def _getHidden(self) -> int:
    """
    Reads Qt's data member 'uint QTreeWidgetItemPrivate::hidden'.
    """
    #  reads the data member uint QTreeWidgetItemPrivate::hidden
    return self.uglySide.call('ritual_get_22QTreeWidgetItemPrivate6hidden')

  @rowGuess.GET
  def _getRowGuess(self) -> int:
    """
    Reads Qt's data member 'int QTreeWidgetItemPrivate::rowGuess'.
    """
    #  reads the data member int QTreeWidgetItemPrivate::rowGuess
    return self.uglySide.call('ritual_get_22QTreeWidgetItemPrivate8rowGuess')

  @policy.GET
  def _getPolicy(self) -> QTreeWidgetItem.ChildIndicatorPolicy:
    """
    Reads Qt's data member 'QTreeWidgetItem::ChildIndicatorPolicy
    QTreeWidgetItemPrivate::policy'.
    """
    #  reads the data member QTreeWidgetItem::ChildIndicatorPolicy
    #      QTreeWidgetItemPrivate::policy
    return QTreeWidgetItem.ChildIndicatorPolicy(self.uglySide.call(
        'ritual_get_22QTreeWidgetItemPrivate6policy',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QTreeWidgetItem) -> None:
    """
    Writes Qt's data member 'QTreeWidgetItem * QTreeWidgetItemPrivate::q'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QTreeWidgetItem, NoneType)):
      raise TypeException('q', value, QTreeWidgetItem, NoneType)
    #  writes the data member QTreeWidgetItem * QTreeWidgetItemPrivate::q
    self.uglySide.call(
        'ritual_set_22QTreeWidgetItemPrivate1q', self._addressOf(value),
    )

  @display.SET
  def _setDisplay(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList QTreeWidgetItemPrivate::display'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('display', value, QList[QVariant])
    #  writes the data member QVariantList QTreeWidgetItemPrivate::display
    self.uglySide.call(
        'ritual_set_22QTreeWidgetItemPrivate7display', self._valueOf(value),
    )

  @disabled.SET
  def _setDisabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeWidgetItemPrivate::disabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('disabled', value, int)
    #  writes the data member uint QTreeWidgetItemPrivate::disabled
    self.uglySide.call('ritual_set_22QTreeWidgetItemPrivate8disabled', value)

  @selected.SET
  def _setSelected(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeWidgetItemPrivate::selected'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selected', value, int)
    #  writes the data member uint QTreeWidgetItemPrivate::selected
    self.uglySide.call('ritual_set_22QTreeWidgetItemPrivate8selected', value)

  @hidden.SET
  def _setHidden(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTreeWidgetItemPrivate::hidden'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hidden', value, int)
    #  writes the data member uint QTreeWidgetItemPrivate::hidden
    self.uglySide.call('ritual_set_22QTreeWidgetItemPrivate6hidden', value)

  @rowGuess.SET
  def _setRowGuess(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTreeWidgetItemPrivate::rowGuess'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rowGuess', value, int)
    #  writes the data member int QTreeWidgetItemPrivate::rowGuess
    self.uglySide.call('ritual_set_22QTreeWidgetItemPrivate8rowGuess', value)

  @policy.SET
  def _setPolicy(self, value: QTreeWidgetItem.ChildIndicatorPolicy) -> None:
    """
    Writes Qt's data member 'QTreeWidgetItem::ChildIndicatorPolicy
    QTreeWidgetItemPrivate::policy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTreeWidgetItem.ChildIndicatorPolicy):
      raise TypeException(
          'policy', value, QTreeWidgetItem.ChildIndicatorPolicy)
    #  writes the data member QTreeWidgetItem::ChildIndicatorPolicy
    #      QTreeWidgetItemPrivate::policy
    self.uglySide.call(
        'ritual_set_22QTreeWidgetItemPrivate6policy', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTreeWidgetItemPrivate:
    """
    Gives a new QTreeWidgetItemPrivate made by Qt's copy constructor: a C++
    QTreeWidgetItemPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QTreeWidgetItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTreeWidgetItemPrivate:
    """As '__copy__': C++ copies a QTreeWidgetItemPrivate whole."""
    return QTreeWidgetItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTreeWidgetItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QTreeWidgetItem]) -> None:
    """
    Notes what was given, for Qt's
    'QTreeWidgetItemPrivate::QTreeWidgetItemPrivate(QTreeWidgetItem *item)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemprivate.html#QTreeWidgetItemPrivate

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTreeWidgetItemPrivate::QTreeWidgetItemPrivate(QTreeWidgetItem *item)
    self._noteCreation(QTreeWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QTreeWidgetItemPrivateC1EP15QTreeWidgetItem',
        self._addressOf(item),
    ))

  @overload(THIS)
  def __init__(self, other: QTreeWidgetItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QTreeWidgetItemPrivate::QTreeWidgetItemPrivate(const
    QTreeWidgetItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemprivate.html#QTreeWidgetItemPrivate

    Parameters
    ----------

    other : QTreeWidgetItemPrivate
      Passed on as a value: Qt reads the C++ QTreeWidgetItemPrivate, which
      stays Python's own.
    """
    #  QTreeWidgetItemPrivate::QTreeWidgetItemPrivate(const
    #      QTreeWidgetItemPrivate &other)
    self._noteCreation(QTreeWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QTreeWidgetItemPrivateC1ERKS_',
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

  @overload(QTreeWidgetItem)
  @overload(NoneType)
  def propagateDisabled(self, item: Optional[QTreeWidgetItem]) -> None:
    """
    Calls Qt's 'void
    QTreeWidgetItemPrivate::propagateDisabled(QTreeWidgetItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemprivate.html#propagateDisabled

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeWidgetItemPrivate::propagateDisabled(QTreeWidgetItem *item)
    self.uglySide.call(
        'ritual_ZN22QTreeWidgetItemPrivate17propagateDisabledEP15QTreeWidge'
        'tItem',
        self._addressOf(item),
    )

  @overload(QTreeWidgetItem, bool)
  @overload(NoneType, bool)
  def updateHiddenStatus(
      self,
      item: Optional[QTreeWidgetItem],
      inserting: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QTreeWidgetItemPrivate::updateHiddenStatus(QTreeWidgetItem *item, bool
    inserting)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemprivate.html#updateHiddenStatus

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inserting : bool
      Passed on as it is.
    """
    #  void QTreeWidgetItemPrivate::updateHiddenStatus(QTreeWidgetItem *item,
    #      bool inserting)
    self.uglySide.call(
        'ritual_ZN22QTreeWidgetItemPrivate18updateHiddenStatusEP15QTreeWidg'
        'etItemb',
        self._addressOf(item), inserting,
    )

  @overload(int, Qt.SortOrder, bool)
  def sortChildren(
      self,
      column: int,
      order: Qt.SortOrder,
      climb: bool,
  ) -> None:
    """
    Calls Qt's 'void QTreeWidgetItemPrivate::sortChildren(int column,
    Qt::SortOrder order, bool climb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemprivate.html#sortChildren

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number.

    climb : bool
      Passed on as it is.
    """
    #  void QTreeWidgetItemPrivate::sortChildren(int column, Qt::SortOrder
    #      order, bool climb)
    self.uglySide.call(
        'ritual_ZN22QTreeWidgetItemPrivate12sortChildrenEiN2Qt9SortOrderEb',
        column, order.value, climb,
    )
