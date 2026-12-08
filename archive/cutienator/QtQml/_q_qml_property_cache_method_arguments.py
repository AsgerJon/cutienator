"""
QQmlPropertyCacheMethodArguments binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertycachemethodarguments_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlPropertyCacheMethodArguments to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyCacheMethodArguments(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyCacheMethodArguments: a plain Python
  object standing in front of one C++ QQmlPropertyCacheMethodArguments.

  C++ hands a QQmlPropertyCacheMethodArguments around as a copy, so every C++
  QQmlPropertyCacheMethodArguments behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlPropertyCacheMethodArguments yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPropertyCacheMethodArguments that Python can read are attributes, 2 in
  all: 'next', 'names'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPropertyCacheMethodArguments::~QQmlPropertyCacheMethodArguments()':
    the destructor: Python removes its C++ QQmlPropertyCacheMethodArguments
    by it, and has no other use for it.
  - Qt's 'writes the data member QList<QByteArray> *
    QQmlPropertyCacheMethodArguments::names': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPropertyCacheMethodArguments is created at the first use, not
    by 'QQmlPropertyCacheMethodArguments(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyCacheMethodArguments back gives a copy
    the ritual made for Python, in a new cute
    QQmlPropertyCacheMethodArguments.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyCacheMethodArguments'

  #  Qt's '~QQmlPropertyCacheMethodArguments()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPropertyCacheMethodArguments behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QQmlPropertyCacheMethodArgumentsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyCacheMethodArguments, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  next = Field()
  names = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[QQmlPropertyCacheMethodArguments]:
    """
    Reads Qt's data member 'QQmlPropertyCacheMethodArguments *
    QQmlPropertyCacheMethodArguments::next'.
    """
    #  reads the data member QQmlPropertyCacheMethodArguments *
    #      QQmlPropertyCacheMethodArguments::next
    address = self.uglySide.call(
        'ritual_get_32QQmlPropertyCacheMethodArguments4next',
    )
    return QQmlPropertyCacheMethodArguments._cuteAt(address)

  @names.GET
  def _getNames(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QByteArray> *
    QQmlPropertyCacheMethodArguments::names'.
    """
    #  reads the data member QList<QByteArray> *
    #      QQmlPropertyCacheMethodArguments::names
    return self.uglySide.call(
        'ritual_get_32QQmlPropertyCacheMethodArguments5names',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: QQmlPropertyCacheMethodArguments) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCacheMethodArguments *
    QQmlPropertyCacheMethodArguments::next'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlPropertyCacheMethodArguments, NoneType)):
      raise TypeException(
          'next', value, QQmlPropertyCacheMethodArguments, NoneType)
    #  writes the data member QQmlPropertyCacheMethodArguments *
    #      QQmlPropertyCacheMethodArguments::next
    self.uglySide.call(
        'ritual_set_32QQmlPropertyCacheMethodArguments4next',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyCacheMethodArguments:
    """
    Gives a new QQmlPropertyCacheMethodArguments made by Qt's copy
    constructor: a C++ QQmlPropertyCacheMethodArguments of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlPropertyCacheMethodArguments(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyCacheMethodArguments:
    """As '__copy__': C++ copies a QQmlPropertyCacheMethodArguments whole."""
    return QQmlPropertyCacheMethodArguments(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCacheMethodArguments::QQmlPropertyCacheMethodArguments()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachemethodarguments.html
    """
    #  QQmlPropertyCacheMethodArguments::QQmlPropertyCacheMethodArguments()
    self._noteCreation(
        QQmlPropertyCacheMethodArguments, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN32QQmlPropertyCacheMethodArgumentsC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyCacheMethodArguments) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCacheMethodArguments::QQmlPropertyCacheMethodArguments(const
    QQmlPropertyCacheMethodArguments &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachemethodarguments.html

    Parameters
    ----------

    other : QQmlPropertyCacheMethodArguments
      Passed on as a value: Qt reads the C++
      QQmlPropertyCacheMethodArguments, which stays Python's own.
    """
    #  QQmlPropertyCacheMethodArguments::
    #      QQmlPropertyCacheMethodArguments(const
    #      QQmlPropertyCacheMethodArguments &other)
    self._noteCreation(
        QQmlPropertyCacheMethodArguments, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN32QQmlPropertyCacheMethodArgumentsC1ERKS_',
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
