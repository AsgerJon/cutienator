"""
QQmlNotifyList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlnotifylist_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlNotifyList to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

  from . import QQmlNotifierEndpoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlNotifierEndpoint = WAIT['QQmlNotifierEndpoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlNotifyList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlNotifyList: a plain Python object standing in
  front of one C++ QQmlNotifyList.

  C++ hands a QQmlNotifyList around as a copy, so every C++ QQmlNotifyList
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlNotifyList that has a ritual and that Python can
  call so far, 1 name in all: 'layout'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlNotifyList that Python
  can read are attributes, 4 in all: 'todo', 'notifies', 'maximumTodoIndex',
  'notifiesSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlNotifyList::~QQmlNotifyList()': the destructor: Python removes
    its C++ QQmlNotifyList by it, and has no other use for it.
  - Qt's 'writes the data member QQmlNotifierEndpoint **
    QQmlNotifyList::notifies': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlNotifyList is created at the first use, not by
    'QQmlNotifyList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlNotifyList back gives a copy the ritual made for
    Python, in a new cute QQmlNotifyList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlNotifyList'

  #  Qt's '~QQmlNotifyList()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlNotifyList behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QQmlNotifyListD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlNotifyList, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  todo = Field()
  notifies = Field()
  maximumTodoIndex = Field()
  notifiesSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @todo.GET
  def _getTodo(self) -> Optional[QQmlNotifierEndpoint]:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint * QQmlNotifyList::todo'.
    """
    #  reads the data member QQmlNotifierEndpoint * QQmlNotifyList::todo
    address = self.uglySide.call('ritual_get_14QQmlNotifyList4todo')
    from . import QQmlNotifierEndpoint
    return QQmlNotifierEndpoint._cuteAt(address)

  @notifies.GET
  def _getNotifies(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint **
    QQmlNotifyList::notifies'.
    """
    #  reads the data member QQmlNotifierEndpoint ** QQmlNotifyList::notifies
    return self.uglySide.call('ritual_get_14QQmlNotifyList8notifies')

  @maximumTodoIndex.GET
  def _getMaximumTodoIndex(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlNotifyList::maximumTodoIndex'.
    """
    #  reads the data member quint16 QQmlNotifyList::maximumTodoIndex
    return self.uglySide.call(
        'ritual_get_14QQmlNotifyList16maximumTodoIndex',
    )

  @notifiesSize.GET
  def _getNotifiesSize(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlNotifyList::notifiesSize'.
    """
    #  reads the data member quint16 QQmlNotifyList::notifiesSize
    return self.uglySide.call('ritual_get_14QQmlNotifyList12notifiesSize')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @todo.SET
  def _setTodo(self, value: QQmlNotifierEndpoint) -> None:
    """
    Writes Qt's data member 'QQmlNotifierEndpoint * QQmlNotifyList::todo'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlNotifierEndpoint
    if not isinstance(value, (QQmlNotifierEndpoint, NoneType)):
      raise TypeException('todo', value, QQmlNotifierEndpoint, NoneType)
    #  writes the data member QQmlNotifierEndpoint * QQmlNotifyList::todo
    self.uglySide.call(
        'ritual_set_14QQmlNotifyList4todo',
        self._addressOf(value, 'QQmlNotifierEndpoint'),
    )

  @maximumTodoIndex.SET
  def _setMaximumTodoIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlNotifyList::maximumTodoIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumTodoIndex', value, int)
    #  writes the data member quint16 QQmlNotifyList::maximumTodoIndex
    self.uglySide.call(
        'ritual_set_14QQmlNotifyList16maximumTodoIndex', value,
    )

  @notifiesSize.SET
  def _setNotifiesSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlNotifyList::notifiesSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('notifiesSize', value, int)
    #  writes the data member quint16 QQmlNotifyList::notifiesSize
    self.uglySide.call('ritual_set_14QQmlNotifyList12notifiesSize', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlNotifyList:
    """
    Gives a new QQmlNotifyList made by Qt's copy constructor: a C++
    QQmlNotifyList of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlNotifyList(self)

  def __deepcopy__(self, memo: dict) -> QQmlNotifyList:
    """As '__copy__': C++ copies a QQmlNotifyList whole."""
    return QQmlNotifyList(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlNotifyList::QQmlNotifyList()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifylist.html#QQmlNotifyList
    """
    #  QQmlNotifyList::QQmlNotifyList()
    self._noteCreation(QQmlNotifyList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlNotifyListC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlNotifyList) -> None:
    """
    Notes what was given, for Qt's 'QQmlNotifyList::QQmlNotifyList(const
    QQmlNotifyList &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifylist.html#QQmlNotifyList

    Parameters
    ----------

    other : QQmlNotifyList
      Passed on as a value: Qt reads the C++ QQmlNotifyList, which stays
      Python's own.
    """
    #  QQmlNotifyList::QQmlNotifyList(const QQmlNotifyList &other)
    self._noteCreation(QQmlNotifyList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlNotifyListC1ERKS_', self._valueOf(other),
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

  @overload()
  def layout(self) -> None:
    """
    Calls Qt's 'void QQmlNotifyList::layout()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifylist.html#layout
    """
    #  void QQmlNotifyList::layout()
    self.uglySide.call('ritual_ZN14QQmlNotifyList6layoutEv')

  @overload(QQmlNotifierEndpoint)
  @overload(NoneType)
  def layout(self, endpoint: Optional[QQmlNotifierEndpoint]) -> None:
    """
    Calls Qt's 'void QQmlNotifyList::layout(QQmlNotifierEndpoint *endpoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifylist.html#layout

    Parameters
    ----------

    endpoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlNotifyList::layout(QQmlNotifierEndpoint *endpoint)
    self.uglySide.call(
        'ritual_ZN14QQmlNotifyList6layoutEP20QQmlNotifierEndpoint',
        self._addressOf(endpoint, 'QQmlNotifierEndpoint'),
    )
