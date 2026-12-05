"""
QToolBarItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtoolbarlayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QToolBarItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QWidgetItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBarItem(QWidgetItem):
  """
  The cute side of Qt's QToolBarItem: a plain Python object standing in front
  of one C++ QToolBarItem.

  It is built on the cute 'QWidgetItem', as Qt's QToolBarItem is built on
  Qt's QWidgetItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QToolBarItem that has a ritual and that Python can
  call so far, 1 name in all: 'isEmpty'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QToolBarItem that Python can
  read are attributes, 2 in all: 'action', 'customWidget'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QToolBarItem is created at the first use, not by
    'QToolBarItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QToolBarItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBarItem'

  #  What C++ makes a QToolBarItem of, unasked, where a QToolBarItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QToolBarItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWidget',)

  #  A C++ QToolBarItem Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QToolBarItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  action = Field()
  customWidget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @action.GET
  def _getAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QToolBarItem::action'.
    """
    #  reads the data member QAction * QToolBarItem::action
    address = self.uglySide.call('ritual_get_12QToolBarItem6action')
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @customWidget.GET
  def _getCustomWidget(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarItem::customWidget'.
    """
    #  reads the data member bool QToolBarItem::customWidget
    return self.uglySide.call('ritual_get_12QToolBarItem12customWidget')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QToolBarItem::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbaritem.html#isEmpty
    """
    #  bool QToolBarItem::isEmpty() const
    ritual = 'ritual_ZNK12QToolBarItem7isEmptyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QToolBarItem7isEmptyEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @action.SET
  def _setAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QToolBarItem::action'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('action', value, QAction, NoneType)
    #  writes the data member QAction * QToolBarItem::action
    self.uglySide.call(
        'ritual_set_12QToolBarItem6action', self._addressOf(value),
    )

  @customWidget.SET
  def _setCustomWidget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarItem::customWidget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('customWidget', value, bool)
    #  writes the data member bool QToolBarItem::customWidget
    self.uglySide.call('ritual_set_12QToolBarItem12customWidget', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, widget: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's 'QToolBarItem::QToolBarItem(QWidget
    *widget)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbaritem.html#QToolBarItem

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QToolBarItem::QToolBarItem(QWidget *widget)
    self._noteCreation(QToolBarItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QToolBarItemC1EP7QWidget',
        self._addressOf(widget),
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


#  Qt's 'QList<QToolBarItem *>': the list of QToolBarItem, which
#  'QList[QToolBarItem]' gives. It is made here, so that there is one as soon
#  as there can be a QToolBarItem.
QList.createSpecialization(
    QToolBarItem, 'address',
    make='ritual_list_make_QToolBarItem_ptr',
    add='ritual_list_add_QToolBarItem_ptr',
    size='ritual_list_size_QToolBarItem_ptr',
    at='ritual_list_at_QToolBarItem_ptr',
    drop='ritual_list_drop_QToolBarItem_ptr',
)
