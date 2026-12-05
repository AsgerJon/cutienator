"""
QtPrivate::QPropertyBindingFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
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


class QPropertyBindingFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QPropertyBindingFunction: a plain Python
  object standing in front of one C++ QtPrivate::QPropertyBindingFunction.

  C++ hands a QtPrivate::QPropertyBindingFunction around as a copy, so every
  C++ QtPrivate::QPropertyBindingFunction behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QPropertyBindingFunction yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::QPropertyBindingFunction that Python can read are attributes, 2
  in all: 'vtable', 'functor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QPropertyBindingFunction::~QPropertyBindingFunction()':
    the destructor: Python removes its C++
    QtPrivate::QPropertyBindingFunction by it, and has no other use for it.
  - Qt's 'writes the data member void *
    QtPrivate::QPropertyBindingFunction::functor': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::QPropertyBindingFunction is created at the first use,
    not by 'QtPrivate::QPropertyBindingFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QPropertyBindingFunction back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::QPropertyBindingFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QPropertyBindingFunction'

  #  Qt's '~QtPrivate::QPropertyBindingFunction()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::QPropertyBindingFunction
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate24QPropertyBindingFunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QPropertyBindingFunction, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  vtable = Field()
  functor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vtable.GET
  def _getVtable(self) -> Optional[QtPrivate.BindingFunctionVTable]:
    """
    Reads Qt's data member 'const QtPrivate::BindingFunctionVTable *
    QtPrivate::QPropertyBindingFunction::vtable'.
    """
    #  reads the data member const QtPrivate::BindingFunctionVTable *
    #      QtPrivate::QPropertyBindingFunction::vtable
    address = self.uglySide.call(
        'ritual_get_9QtPrivate24QPropertyBindingFunction6vtable',
    )
    return QtPrivate.BindingFunctionVTable._cuteAt(address)

  @functor.GET
  def _getFunctor(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QtPrivate::QPropertyBindingFunction::functor'.
    """
    #  reads the data member void *
    #      QtPrivate::QPropertyBindingFunction::functor
    return self.uglySide.call(
        'ritual_get_9QtPrivate24QPropertyBindingFunction7functor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vtable.SET
  def _setVtable(self, value: QtPrivate.BindingFunctionVTable) -> None:
    """
    Writes Qt's data member 'const QtPrivate::BindingFunctionVTable *
    QtPrivate::QPropertyBindingFunction::vtable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.BindingFunctionVTable, NoneType)):
      raise TypeException(
          'vtable', value, QtPrivate.BindingFunctionVTable, NoneType)
    #  writes the data member const QtPrivate::BindingFunctionVTable *
    #      QtPrivate::QPropertyBindingFunction::vtable
    self.uglySide.call(
        'ritual_set_9QtPrivate24QPropertyBindingFunction6vtable',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyBindingFunction:
    """
    Gives a new QtPrivate::QPropertyBindingFunction made by Qt's copy
    constructor: a C++ QtPrivate::QPropertyBindingFunction of its own, which
    Python owns, holding what this one holds.
    """
    return QPropertyBindingFunction(self)

  def __deepcopy__(self, memo: dict) -> QPropertyBindingFunction:
    """As '__copy__': C++ copies a QtPrivate::QPropertyBindingFunction whole."""
    return QPropertyBindingFunction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingfunction.html
    """
    #  QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction()
    self._noteCreation(QPropertyBindingFunction, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate24QPropertyBindingFunctionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPropertyBindingFunction) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction(const
    QtPrivate::QPropertyBindingFunction &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingfunction.html

    Parameters
    ----------

    other : QPropertyBindingFunction
      Passed on as a value: Qt reads the C++
      QtPrivate::QPropertyBindingFunction, which stays Python's own.
    """
    #  QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction(const
    #      QtPrivate::QPropertyBindingFunction &other)
    self._noteCreation(QPropertyBindingFunction, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate24QPropertyBindingFunctionC1ERKS0_',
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
