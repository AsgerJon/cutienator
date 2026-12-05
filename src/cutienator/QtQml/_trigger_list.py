"""
TriggerList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means TriggerList to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QPropertyChangeTrigger

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlJavaScriptExpression
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJavaScriptExpression = WAIT['QQmlJavaScriptExpression']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TriggerList(QPropertyChangeTrigger):
  """
  The cute side of Qt's TriggerList: a plain Python object standing in front
  of one C++ TriggerList.

  It is built on the cute 'QPropertyChangeTrigger', as Qt's TriggerList is
  built on Qt's QPropertyChangeTrigger, and has everything that class has.

  What exists
  -----------

  No function of Qt's TriggerList yet. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's TriggerList that Python can read
  are attributes, 1 in all: 'next'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ TriggerList is created at the first use, not by
    'TriggerList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ TriggerList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TriggerList'

  #  What C++ makes a TriggerList of, unasked, where a TriggerList is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a TriggerList is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QQmlJavaScriptExpression',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's TriggerList, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[TriggerList]:
    """
    Reads Qt's data member 'TriggerList * TriggerList::next'.
    """
    #  reads the data member TriggerList * TriggerList::next
    address = self.uglySide.call('ritual_get_11TriggerList4next')
    return TriggerList._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: TriggerList) -> None:
    """
    Writes Qt's data member 'TriggerList * TriggerList::next'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (TriggerList, NoneType)):
      raise TypeException('next', value, TriggerList, NoneType)
    #  writes the data member TriggerList * TriggerList::next
    self.uglySide.call(
        'ritual_set_11TriggerList4next', self._addressOf(value),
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

  @overload(QQmlJavaScriptExpression)
  @overload(NoneType)
  def __init__(self, expression: Optional[QQmlJavaScriptExpression]) -> None:
    """
    Notes what was given, for Qt's
    'TriggerList::TriggerList(QQmlJavaScriptExpression *expression)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/triggerlist.html#TriggerList

    Parameters
    ----------

    expression : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  TriggerList::TriggerList(QQmlJavaScriptExpression *expression)
    self._noteCreation(TriggerList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11TriggerListC1EP24QQmlJavaScriptExpression',
        self._addressOf(expression, 'QQmlJavaScriptExpression'),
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
