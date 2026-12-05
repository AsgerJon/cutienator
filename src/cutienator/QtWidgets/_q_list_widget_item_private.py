"""
QListWidgetItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QListWidgetItemPrivate to be private: it declares the class in a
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QListWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QListWidgetItem = WAIT['QListWidgetItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QListWidgetItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QListWidgetItemPrivate: a plain Python object
  standing in front of one C++ QListWidgetItemPrivate.

  C++ hands a QListWidgetItemPrivate around as a copy, so every C++
  QListWidgetItemPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QListWidgetItemPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QListWidgetItemPrivate
  that Python can read are attributes, 3 in all: 'q', 'values', 'theid'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListWidgetItemPrivate::~QListWidgetItemPrivate()': the destructor:
    Python removes its C++ QListWidgetItemPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QListWidgetItemPrivate is created at the first use, not by
    'QListWidgetItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListWidgetItemPrivate back gives a copy the ritual
    made for Python, in a new cute QListWidgetItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListWidgetItemPrivate'

  #  What C++ makes a QListWidgetItemPrivate of, unasked, where a
  #  QListWidgetItemPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QListWidgetItemPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QListWidgetItem',)

  #  Qt's '~QListWidgetItemPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QListWidgetItemPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QListWidgetItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListWidgetItemPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  values = Field()
  theid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QListWidgetItem]:
    """
    Reads Qt's data member 'QListWidgetItem * QListWidgetItemPrivate::q'.
    """
    #  reads the data member QListWidgetItem * QListWidgetItemPrivate::q
    address = self.uglySide.call('ritual_get_22QListWidgetItemPrivate1q')
    from . import QListWidgetItem
    return QListWidgetItem._cuteAt(address)

  @values.GET
  def _getValues(self) -> QList[QWidgetItemData]:
    """
    Reads Qt's data member 'QList<QWidgetItemData>
    QListWidgetItemPrivate::values' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QListWidgetItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidgetItemData>
    #      QListWidgetItemPrivate::values
    address = self.uglySide.call(
        'ritual_get_22QListWidgetItemPrivate6values',
    )
    from . import QWidgetItemData
    return QList[QWidgetItemData]._cuteInside(address, self)

  @theid.GET
  def _getTheid(self) -> int:
    """
    Reads Qt's data member 'int QListWidgetItemPrivate::theid'.
    """
    #  reads the data member int QListWidgetItemPrivate::theid
    return self.uglySide.call('ritual_get_22QListWidgetItemPrivate5theid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QListWidgetItem) -> None:
    """
    Writes Qt's data member 'QListWidgetItem * QListWidgetItemPrivate::q'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QListWidgetItem
    if not isinstance(value, (QListWidgetItem, NoneType)):
      raise TypeException('q', value, QListWidgetItem, NoneType)
    #  writes the data member QListWidgetItem * QListWidgetItemPrivate::q
    self.uglySide.call(
        'ritual_set_22QListWidgetItemPrivate1q', self._addressOf(value),
    )

  @values.SET
  def _setValues(self, value: QList[QWidgetItemData]) -> None:
    """
    Writes Qt's data member 'QList<QWidgetItemData>
    QListWidgetItemPrivate::values'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWidgetItemData
    if isinstance(value, (list, tuple)):
      value = QList[QWidgetItemData](value)
    if not isinstance(value, QList[QWidgetItemData]):
      raise TypeException('values', value, QList[QWidgetItemData])
    #  writes the data member QList<QWidgetItemData>
    #      QListWidgetItemPrivate::values
    self.uglySide.call(
        'ritual_set_22QListWidgetItemPrivate6values', self._valueOf(value),
    )

  @theid.SET
  def _setTheid(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListWidgetItemPrivate::theid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('theid', value, int)
    #  writes the data member int QListWidgetItemPrivate::theid
    self.uglySide.call('ritual_set_22QListWidgetItemPrivate5theid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QListWidgetItemPrivate:
    """
    Gives a new QListWidgetItemPrivate made by Qt's copy constructor: a C++
    QListWidgetItemPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QListWidgetItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QListWidgetItemPrivate:
    """As '__copy__': C++ copies a QListWidgetItemPrivate whole."""
    return QListWidgetItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QListWidgetItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QListWidgetItem]) -> None:
    """
    Notes what was given, for Qt's
    'QListWidgetItemPrivate::QListWidgetItemPrivate(QListWidgetItem *item)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitemprivate.html#QListWidgetItemPrivate

    Parameters
    ----------

    item : Optional[QListWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QListWidgetItemPrivate::QListWidgetItemPrivate(QListWidgetItem *item)
    self._noteCreation(QListWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QListWidgetItemPrivateC1EP15QListWidgetItem',
        self._addressOf(item),
    ))

  @overload(THIS)
  def __init__(self, other: QListWidgetItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QListWidgetItemPrivate::QListWidgetItemPrivate(const
    QListWidgetItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitemprivate.html#QListWidgetItemPrivate

    Parameters
    ----------

    other : QListWidgetItemPrivate
      Passed on as a value: Qt reads the C++ QListWidgetItemPrivate, which
      stays Python's own.
    """
    #  QListWidgetItemPrivate::QListWidgetItemPrivate(const
    #      QListWidgetItemPrivate &other)
    self._noteCreation(QListWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QListWidgetItemPrivateC1ERKS_',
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
