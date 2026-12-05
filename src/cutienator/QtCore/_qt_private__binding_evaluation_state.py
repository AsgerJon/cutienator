"""
QtPrivate::BindingEvaluationState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtPrivate::BindingEvaluationState to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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

  from . import QBindingStatus, QPropertyBindingPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBindingStatus = WAIT['QBindingStatus']
  QPropertyBindingPrivate = WAIT['QPropertyBindingPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BindingEvaluationState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::BindingEvaluationState: a plain Python
  object standing in front of one C++ QtPrivate::BindingEvaluationState.

  C++ hands a QtPrivate::BindingEvaluationState around as a copy, so every
  C++ QtPrivate::BindingEvaluationState behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::BindingEvaluationState yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::BindingEvaluationState that Python can read are attributes, 3 in
  all: 'binding', 'previousState', 'currentState'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::BindingEvaluationState::~BindingEvaluationState()': the
    destructor: Python removes its C++ QtPrivate::BindingEvaluationState by
    it, and has no other use for it.
  - Qt's 'writes the data member BindingEvaluationState **
    QtPrivate::BindingEvaluationState::currentState': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::BindingEvaluationState is created at the first use,
    not by 'QtPrivate::BindingEvaluationState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::BindingEvaluationState back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::BindingEvaluationState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::BindingEvaluationState'

  #  Qt's '~QtPrivate::BindingEvaluationState()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::BindingEvaluationState
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate22BindingEvaluationStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::BindingEvaluationState, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  binding = Field()
  previousState = Field()
  currentState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @binding.GET
  def _getBinding(self) -> Optional[QPropertyBindingPrivate]:
    """
    Reads Qt's data member 'QPropertyBindingPrivate *
    QtPrivate::BindingEvaluationState::binding'.
    """
    #  reads the data member QPropertyBindingPrivate *
    #      QtPrivate::BindingEvaluationState::binding
    address = self.uglySide.call(
        'ritual_get_9QtPrivate22BindingEvaluationState7binding',
    )
    from . import QPropertyBindingPrivate
    return QPropertyBindingPrivate._cuteAt(address)

  @previousState.GET
  def _getPreviousState(self) -> Optional[BindingEvaluationState]:
    """
    Reads Qt's data member 'QtPrivate::BindingEvaluationState *
    QtPrivate::BindingEvaluationState::previousState'.
    """
    #  reads the data member BindingEvaluationState *
    #      QtPrivate::BindingEvaluationState::previousState
    address = self.uglySide.call(
        'ritual_get_9QtPrivate22BindingEvaluationState13previousState',
    )
    return BindingEvaluationState._cuteAt(address)

  @currentState.GET
  def _getCurrentState(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::BindingEvaluationState **
    QtPrivate::BindingEvaluationState::currentState'.
    """
    #  reads the data member BindingEvaluationState **
    #      QtPrivate::BindingEvaluationState::currentState
    return self.uglySide.call(
        'ritual_get_9QtPrivate22BindingEvaluationState12currentState',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @binding.SET
  def _setBinding(self, value: QPropertyBindingPrivate) -> None:
    """
    Writes Qt's data member 'QPropertyBindingPrivate *
    QtPrivate::BindingEvaluationState::binding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPropertyBindingPrivate
    if not isinstance(value, (QPropertyBindingPrivate, NoneType)):
      raise TypeException(
          'binding', value, QPropertyBindingPrivate, NoneType)
    #  writes the data member QPropertyBindingPrivate *
    #      QtPrivate::BindingEvaluationState::binding
    self.uglySide.call(
        'ritual_set_9QtPrivate22BindingEvaluationState7binding',
        self._addressOf(value),
    )

  @previousState.SET
  def _setPreviousState(self, value: BindingEvaluationState) -> None:
    """
    Writes Qt's data member 'QtPrivate::BindingEvaluationState *
    QtPrivate::BindingEvaluationState::previousState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (BindingEvaluationState, NoneType)):
      raise TypeException(
          'previousState', value, BindingEvaluationState, NoneType)
    #  writes the data member BindingEvaluationState *
    #      QtPrivate::BindingEvaluationState::previousState
    self.uglySide.call(
        'ritual_set_9QtPrivate22BindingEvaluationState13previousState',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BindingEvaluationState:
    """
    Gives a new QtPrivate::BindingEvaluationState made by Qt's copy
    constructor: a C++ QtPrivate::BindingEvaluationState of its own, which
    Python owns, holding what this one holds.
    """
    return BindingEvaluationState(self)

  def __deepcopy__(self, memo: dict) -> BindingEvaluationState:
    """As '__copy__': C++ copies a QtPrivate::BindingEvaluationState whole."""
    return BindingEvaluationState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPropertyBindingPrivate, QBindingStatus)
  @overload(QPropertyBindingPrivate, NoneType)
  @overload(NoneType, QBindingStatus)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      binding: Optional[QPropertyBindingPrivate],
      status: Optional[QBindingStatus],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::BindingEvaluationState::BindingEvaluationState(
    QPropertyBindingPrivate *binding, QBindingStatus *status)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-bindingevaluationstate.html

    Parameters
    ----------

    binding : Optional[QPropertyBindingPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    status : Optional[QBindingStatus]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtPrivate::BindingEvaluationState::BindingEvaluationState(
    #      QPropertyBindingPrivate *binding, QBindingStatus *status)
    self._noteCreation(BindingEvaluationState, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate22BindingEvaluationStateC1EP23QPropertyBindingP'
        'rivateP14QBindingStatus',
        self._addressOf(binding), self._addressOf(status),
    ))

  @overload(THIS)
  def __init__(self, other: BindingEvaluationState) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::BindingEvaluationState::BindingEvaluationState(const
    QtPrivate::BindingEvaluationState &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-bindingevaluationstate.html

    Parameters
    ----------

    other : BindingEvaluationState
      Passed on as a value: Qt reads the C++
      QtPrivate::BindingEvaluationState, which stays Python's own.
    """
    #  QtPrivate::BindingEvaluationState::BindingEvaluationState(const
    #      QtPrivate::BindingEvaluationState &other)
    self._noteCreation(BindingEvaluationState, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate22BindingEvaluationStateC1ERKS0_',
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
