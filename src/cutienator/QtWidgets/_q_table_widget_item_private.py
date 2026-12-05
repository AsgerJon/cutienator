"""
QTableWidgetItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtablewidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTableWidgetItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

  from . import QTableWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTableWidgetItem = WAIT['QTableWidgetItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTableWidgetItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTableWidgetItemPrivate: a plain Python object
  standing in front of one C++ QTableWidgetItemPrivate.

  C++ hands a QTableWidgetItemPrivate around as a copy, so every C++
  QTableWidgetItemPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTableWidgetItemPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QTableWidgetItemPrivate that Python can read are attributes, 3 in all: 'q',
  'id', 'headerItem'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTableWidgetItemPrivate::~QTableWidgetItemPrivate()': the
    destructor: Python removes its C++ QTableWidgetItemPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QTableWidgetItemPrivate is created at the first use, not by
    'QTableWidgetItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTableWidgetItemPrivate back gives a copy the ritual
    made for Python, in a new cute QTableWidgetItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTableWidgetItemPrivate'

  #  What C++ makes a QTableWidgetItemPrivate of, unasked, where a
  #  QTableWidgetItemPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QTableWidgetItemPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTableWidgetItem',)

  #  Qt's '~QTableWidgetItemPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QTableWidgetItemPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QTableWidgetItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTableWidgetItemPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  id = Field()
  headerItem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QTableWidgetItem]:
    """
    Reads Qt's data member 'QTableWidgetItem * QTableWidgetItemPrivate::q'.
    """
    #  reads the data member QTableWidgetItem * QTableWidgetItemPrivate::q
    address = self.uglySide.call('ritual_get_23QTableWidgetItemPrivate1q')
    from . import QTableWidgetItem
    return QTableWidgetItem._cuteAt(address)

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QTableWidgetItemPrivate::id'.
    """
    #  reads the data member int QTableWidgetItemPrivate::id
    return self.uglySide.call('ritual_get_23QTableWidgetItemPrivate2id')

  @headerItem.GET
  def _getHeaderItem(self) -> bool:
    """
    Reads Qt's data member 'bool QTableWidgetItemPrivate::headerItem'.
    """
    #  reads the data member bool QTableWidgetItemPrivate::headerItem
    return self.uglySide.call(
        'ritual_get_23QTableWidgetItemPrivate10headerItem',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QTableWidgetItem) -> None:
    """
    Writes Qt's data member 'QTableWidgetItem * QTableWidgetItemPrivate::q'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTableWidgetItem
    if not isinstance(value, (QTableWidgetItem, NoneType)):
      raise TypeException('q', value, QTableWidgetItem, NoneType)
    #  writes the data member QTableWidgetItem * QTableWidgetItemPrivate::q
    self.uglySide.call(
        'ritual_set_23QTableWidgetItemPrivate1q', self._addressOf(value),
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTableWidgetItemPrivate::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QTableWidgetItemPrivate::id
    self.uglySide.call('ritual_set_23QTableWidgetItemPrivate2id', value)

  @headerItem.SET
  def _setHeaderItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTableWidgetItemPrivate::headerItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('headerItem', value, bool)
    #  writes the data member bool QTableWidgetItemPrivate::headerItem
    self.uglySide.call(
        'ritual_set_23QTableWidgetItemPrivate10headerItem', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTableWidgetItemPrivate:
    """
    Gives a new QTableWidgetItemPrivate made by Qt's copy constructor: a C++
    QTableWidgetItemPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QTableWidgetItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTableWidgetItemPrivate:
    """As '__copy__': C++ copies a QTableWidgetItemPrivate whole."""
    return QTableWidgetItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTableWidgetItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QTableWidgetItem]) -> None:
    """
    Notes what was given, for Qt's
    'QTableWidgetItemPrivate::QTableWidgetItemPrivate(QTableWidgetItem
    *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitemprivate.html

    Parameters
    ----------

    item : Optional[QTableWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTableWidgetItemPrivate::QTableWidgetItemPrivate(QTableWidgetItem
    #      *item)
    self._noteCreation(QTableWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN23QTableWidgetItemPrivateC1EP16QTableWidgetItem',
        self._addressOf(item),
    ))

  @overload(THIS)
  def __init__(self, other: QTableWidgetItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QTableWidgetItemPrivate::QTableWidgetItemPrivate(const
    QTableWidgetItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitemprivate.html

    Parameters
    ----------

    other : QTableWidgetItemPrivate
      Passed on as a value: Qt reads the C++ QTableWidgetItemPrivate, which
      stays Python's own.
    """
    #  QTableWidgetItemPrivate::QTableWidgetItemPrivate(const
    #      QTableWidgetItemPrivate &other)
    self._noteCreation(QTableWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QTableWidgetItemPrivateC1ERKS_',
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
