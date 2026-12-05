"""
QV4::InternalClassTransition binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::InternalClassTransition to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class InternalClassTransition(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::InternalClassTransition: a plain Python object
  standing in front of one C++ QV4::InternalClassTransition.

  C++ hands a QV4::InternalClassTransition around as a copy, so every C++
  QV4::InternalClassTransition behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::InternalClassTransition that has a ritual and
  that Python can call so far, 2 names in all: '__eq__', '__lt__'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::InternalClassTransition that Python can read are attributes, 2 in all:
  'lookup', 'flags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::InternalClassTransition::~InternalClassTransition()': the
    destructor: Python removes its C++ QV4::InternalClassTransition by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::InternalClassTransition is created at the first use, not by
    'QV4::InternalClassTransition(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::InternalClassTransition back gives a copy the
    ritual made for Python, in a new cute QV4::InternalClassTransition.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::InternalClassTransition'

  #  Qt's '~QV4::InternalClassTransition()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::InternalClassTransition behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV423InternalClassTransitionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::InternalClassTransition, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lookup = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lookup.GET
  def _getLookup(self) -> Optional[QV4.Heap.InternalClass]:
    """
    Reads Qt's data member 'QV4::Heap::InternalClass *
    QV4::InternalClassTransition::lookup'.
    """
    #  reads the data member Heap::InternalClass *
    #      QV4::InternalClassTransition::lookup
    address = self.uglySide.call(
        'ritual_get_3QV423InternalClassTransition6lookup',
    )
    return QV4.Heap.InternalClass._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'int QV4::InternalClassTransition::flags'.
    """
    #  reads the data member int QV4::InternalClassTransition::flags
    return self.uglySide.call(
        'ritual_get_3QV423InternalClassTransition5flags',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lookup.SET
  def _setLookup(self, value: QV4.Heap.InternalClass) -> None:
    """
    Writes Qt's data member 'QV4::Heap::InternalClass *
    QV4::InternalClassTransition::lookup'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.InternalClass, NoneType)):
      raise TypeException('lookup', value, QV4.Heap.InternalClass, NoneType)
    #  writes the data member Heap::InternalClass *
    #      QV4::InternalClassTransition::lookup
    self.uglySide.call(
        'ritual_set_3QV423InternalClassTransition6lookup',
        self._addressOf(value),
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::InternalClassTransition::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member int QV4::InternalClassTransition::flags
    self.uglySide.call(
        'ritual_set_3QV423InternalClassTransition5flags', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InternalClassTransition:
    """
    Gives a new QV4::InternalClassTransition made by Qt's copy constructor: a
    C++ QV4::InternalClassTransition of its own, which Python owns, holding
    what this one holds.
    """
    return InternalClassTransition(self)

  def __deepcopy__(self, memo: dict) -> InternalClassTransition:
    """As '__copy__': C++ copies a QV4::InternalClassTransition whole."""
    return InternalClassTransition(self)

  @overload(THIS)
  def __eq__(self, other: InternalClassTransition) -> bool:
    """
    Calls Qt's 'bool QV4::InternalClassTransition::operator==(const
    InternalClassTransition &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclasstransition.html#operator==

    Parameters
    ----------

    other : InternalClassTransition
      Passed on as a value: Qt reads the C++ QV4::InternalClassTransition,
      which stays Python's own.
    """
    #  bool QV4::InternalClassTransition::operator==(const
    #      InternalClassTransition &other) const
    return self.uglySide.call(
        'ritual_ZNK3QV423InternalClassTransitioneqERKS0_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, other: InternalClassTransition) -> bool:
    """
    Calls Qt's 'bool QV4::InternalClassTransition::operator<(const
    InternalClassTransition &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclasstransition.html#operator<

    Parameters
    ----------

    other : InternalClassTransition
      Passed on as a value: Qt reads the C++ QV4::InternalClassTransition,
      which stays Python's own.
    """
    #  bool QV4::InternalClassTransition::operator<(const
    #      InternalClassTransition &other) const
    return self.uglySide.call(
        'ritual_ZNK3QV423InternalClassTransitionltERKS0_',
        self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::InternalClassTransition::InternalClassTransition()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclasstransition.html
    """
    #  QV4::InternalClassTransition::InternalClassTransition()
    self._noteCreation(InternalClassTransition, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV423InternalClassTransitionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InternalClassTransition) -> None:
    """
    Notes what was given, for Qt's
    'QV4::InternalClassTransition::InternalClassTransition(const
    QV4::InternalClassTransition &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-internalclasstransition.html

    Parameters
    ----------

    other : InternalClassTransition
      Passed on as a value: Qt reads the C++ QV4::InternalClassTransition,
      which stays Python's own.
    """
    #  QV4::InternalClassTransition::InternalClassTransition(const
    #      QV4::InternalClassTransition &other)
    self._noteCreation(InternalClassTransition, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV423InternalClassTransitionC1ERKS0_',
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
