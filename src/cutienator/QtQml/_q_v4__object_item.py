"""
QV4::ObjectItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4jsonobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::ObjectItem to be private: it declares the class in a header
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
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ObjectItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ObjectItem: a plain Python object standing in
  front of one C++ QV4::ObjectItem.

  C++ hands a QV4::ObjectItem around as a copy, so every C++ QV4::ObjectItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::ObjectItem yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QV4::ObjectItem that Python
  can read are attributes, 1 in all: 'o'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ObjectItem::~ObjectItem()': the destructor: Python removes its
    C++ QV4::ObjectItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ObjectItem is created at the first use, not by
    'QV4::ObjectItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ObjectItem back gives a copy the ritual made for
    Python, in a new cute QV4::ObjectItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ObjectItem'

  #  What C++ makes a QV4::ObjectItem of, unasked, where a QV4::ObjectItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QV4::ObjectItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.Object',)

  #  Qt's '~QV4::ObjectItem()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::ObjectItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV410ObjectItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ObjectItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  o = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @o.GET
  def _getO(self) -> Optional[QV4.Object]:
    """
    Reads Qt's data member 'const QV4::Object * QV4::ObjectItem::o'.
    """
    #  reads the data member const QV4::Object * QV4::ObjectItem::o
    address = self.uglySide.call('ritual_get_3QV410ObjectItem1o')
    return QV4.Object._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @o.SET
  def _setO(self, value: QV4.Object) -> None:
    """
    Writes Qt's data member 'const QV4::Object * QV4::ObjectItem::o'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Object, NoneType)):
      raise TypeException('o', value, QV4.Object, NoneType)
    #  writes the data member const QV4::Object * QV4::ObjectItem::o
    self.uglySide.call(
        'ritual_set_3QV410ObjectItem1o', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ObjectItem:
    """
    Gives a new QV4::ObjectItem made by Qt's copy constructor: a C++
    QV4::ObjectItem of its own, which Python owns, holding what this one
    holds.
    """
    return ObjectItem(self)

  def __deepcopy__(self, memo: dict) -> ObjectItem:
    """As '__copy__': C++ copies a QV4::ObjectItem whole."""
    return ObjectItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Object'])
  @overload(NoneType)
  def __init__(self, o: Optional[QV4.Object]) -> None:
    """
    Notes what was given, for Qt's 'QV4::ObjectItem::ObjectItem(const
    QV4::Object *o)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-objectitem.html#ObjectItem

    Parameters
    ----------

    o : Optional[QV4.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::ObjectItem::ObjectItem(const QV4::Object *o)
    self._noteCreation(ObjectItem, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410ObjectItemC1EPKNS_6ObjectE',
        self._addressOf(o),
    ))

  @overload(THIS)
  def __init__(self, other: ObjectItem) -> None:
    """
    Notes what was given, for Qt's 'QV4::ObjectItem::ObjectItem(const
    QV4::ObjectItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-objectitem.html#ObjectItem

    Parameters
    ----------

    other : ObjectItem
      Passed on as a value: Qt reads the C++ QV4::ObjectItem, which stays
      Python's own.
    """
    #  QV4::ObjectItem::ObjectItem(const QV4::ObjectItem &other)
    self._noteCreation(ObjectItem, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410ObjectItemC1ERKS0_', self._valueOf(other),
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
