"""
QWebEngineHistoryItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginehistory.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDateTime, QUrl


class QWebEngineHistoryItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineHistoryItem: a plain Python object standing
  in front of one C++ QWebEngineHistoryItem.

  C++ hands a QWebEngineHistoryItem around as a copy, so every C++
  QWebEngineHistoryItem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWebEngineHistoryItem that has a ritual and that
  Python can call so far, 7 names in all: 'originalUrl', 'url', 'title',
  'lastVisited', 'iconUrl', 'isValid', 'swap'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineHistoryItem::QWebEngineHistoryItem(QWebEngineHistoryItem
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QWebEngineHistoryItem &QWebEngineHistoryItem::operator=(const
    QWebEngineHistoryItem &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QWebEngineHistoryItem
    &QWebEngineHistoryItem::operator=(QWebEngineHistoryItem &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QWebEngineHistoryItem::~QWebEngineHistoryItem()': the destructor:
    Python removes its C++ QWebEngineHistoryItem by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineHistoryItem is created by 'QWebEngineHistoryItem(...)'
    at once, as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineHistoryItem back gives a copy the ritual
    made for Python, in a new cute QWebEngineHistoryItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineHistoryItem'

  #  Qt's '~QWebEngineHistoryItem()'. Naming it makes this a value class:
  #  Python owns every C++ QWebEngineHistoryItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QWebEngineHistoryItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def originalUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineHistoryItem::originalUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistoryitem.html#originalUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineHistoryItem::originalUrl() const
    address = self.uglySide.call(
        'ritual_ZNK21QWebEngineHistoryItem11originalUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineHistoryItem::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistoryitem.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineHistoryItem::url() const
    address = self.uglySide.call('ritual_ZNK21QWebEngineHistoryItem3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def title(self) -> str:
    """
    Calls Qt's 'QString QWebEngineHistoryItem::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistoryitem.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineHistoryItem::title() const
    return self.uglySide.call('ritual_ZNK21QWebEngineHistoryItem5titleEv')

  def lastVisited(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QWebEngineHistoryItem::lastVisited() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistoryitem.html#lastVisited

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QWebEngineHistoryItem::lastVisited() const
    address = self.uglySide.call(
        'ritual_ZNK21QWebEngineHistoryItem11lastVisitedEv',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def iconUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebEngineHistoryItem::iconUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistoryitem.html#iconUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebEngineHistoryItem::iconUrl() const
    address = self.uglySide.call(
        'ritual_ZNK21QWebEngineHistoryItem7iconUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineHistoryItem::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistoryitem.html#isValid
    """
    #  bool QWebEngineHistoryItem::isValid() const
    return self.uglySide.call('ritual_ZNK21QWebEngineHistoryItem7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineHistoryItem:
    """
    Gives a new QWebEngineHistoryItem made by Qt's copy constructor: a C++
    QWebEngineHistoryItem of its own, which Python owns, holding what this
    one holds.
    """
    return QWebEngineHistoryItem(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineHistoryItem:
    """As '__copy__': C++ copies a QWebEngineHistoryItem whole."""
    return QWebEngineHistoryItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QWebEngineHistoryItem) -> None:
    """
    Calls Qt's 'QWebEngineHistoryItem::QWebEngineHistoryItem(const
    QWebEngineHistoryItem &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistoryitem.html#QWebEngineHistoryItem

    Parameters
    ----------

    other : QWebEngineHistoryItem
      Passed on as a value: Qt reads the C++ QWebEngineHistoryItem, which
      stays Python's own.
    """
    #  QWebEngineHistoryItem::QWebEngineHistoryItem(const
    #      QWebEngineHistoryItem &other)
    self._noteCreation(QWebEngineHistoryItem, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN21QWebEngineHistoryItemC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QWebEngineHistoryItem) -> None:
    """
    Calls Qt's 'void QWebEngineHistoryItem::swap(QWebEngineHistoryItem
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistoryitem.html#swap

    Parameters
    ----------

    other : QWebEngineHistoryItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QWebEngineHistoryItem::swap(QWebEngineHistoryItem &other)
    self.uglySide.call(
        'ritual_ZN21QWebEngineHistoryItem4swapERS_', self._addressOf(other),
    )


#  Qt's 'QList<QWebEngineHistoryItem>': the list of QWebEngineHistoryItem,
#  which 'QList[QWebEngineHistoryItem]' gives. It is made here, so that there
#  is one as soon as there can be a QWebEngineHistoryItem.
QList.createSpecialization(
    QWebEngineHistoryItem, 'value',
    make='ritual_list_make_QWebEngineHistoryItem',
    add='ritual_list_add_QWebEngineHistoryItem',
    size='ritual_list_size_QWebEngineHistoryItem',
    at='ritual_list_at_QWebEngineHistoryItem',
    drop='ritual_list_drop_QWebEngineHistoryItem',
)
