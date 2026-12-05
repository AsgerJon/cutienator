"""
QVirtualKeyboardScopedState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVirtualKeyboardScopedState to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QVirtualKeyboardInputContextPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVirtualKeyboardScopedState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVirtualKeyboardScopedState: a plain Python object
  standing in front of one C++ QVirtualKeyboardScopedState.

  What exists
  -----------

  No function of Qt's QVirtualKeyboardScopedState yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QVirtualKeyboardScopedState that Python can read are attributes, 2 in all:
  'd', 'state'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVirtualKeyboardScopedState::~QVirtualKeyboardScopedState()': the
    destructor: Python never removes a C++ QVirtualKeyboardScopedState.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QVirtualKeyboardScopedState is created at the first use, not by
    'QVirtualKeyboardScopedState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVirtualKeyboardScopedState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVirtualKeyboardScopedState'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVirtualKeyboardScopedState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QVirtualKeyboardInputContextPrivate]:
    """
    Reads Qt's data member 'QVirtualKeyboardInputContextPrivate *
    QVirtualKeyboardScopedState::d'.
    """
    #  reads the data member QVirtualKeyboardInputContextPrivate *
    #      QVirtualKeyboardScopedState::d
    address = self.uglySide.call(
        'ritual_get_27QVirtualKeyboardScopedState1d',
    )
    return QVirtualKeyboardInputContextPrivate._cuteAt(address)

  @state.GET
  def _getState(self) -> QVirtualKeyboardInputContextPrivate.State:
    """
    Reads Qt's data member 'QVirtualKeyboardInputContextPrivate::State
    QVirtualKeyboardScopedState::state'.
    """
    #  reads the data member QVirtualKeyboardInputContextPrivate::State
    #      QVirtualKeyboardScopedState::state
    return QVirtualKeyboardInputContextPrivate.State(self.uglySide.call(
        'ritual_get_27QVirtualKeyboardScopedState5state',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QVirtualKeyboardInputContextPrivate) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputContextPrivate *
    QVirtualKeyboardScopedState::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QVirtualKeyboardInputContextPrivate, NoneType)):
      raise TypeException(
          'd', value, QVirtualKeyboardInputContextPrivate, NoneType)
    #  writes the data member QVirtualKeyboardInputContextPrivate *
    #      QVirtualKeyboardScopedState::d
    self.uglySide.call(
        'ritual_set_27QVirtualKeyboardScopedState1d', self._addressOf(value),
    )

  @state.SET
  def _setState(
      self,
      value: QVirtualKeyboardInputContextPrivate.State,
  ) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputContextPrivate::State
    QVirtualKeyboardScopedState::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QVirtualKeyboardInputContextPrivate.State):
      raise TypeException(
          'state', value, QVirtualKeyboardInputContextPrivate.State)
    #  writes the data member QVirtualKeyboardInputContextPrivate::State
    #      QVirtualKeyboardScopedState::state
    self.uglySide.call(
        'ritual_set_27QVirtualKeyboardScopedState5state', value.value,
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

  @overload(
      QVirtualKeyboardInputContextPrivate,
      QVirtualKeyboardInputContextPrivate.State,
  )
  @overload(NoneType, QVirtualKeyboardInputContextPrivate.State)
  def __init__(
      self,
      d: Optional[QVirtualKeyboardInputContextPrivate],
      state: QVirtualKeyboardInputContextPrivate.State,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QVirtualKeyboardScopedState::QVirtualKeyboardScopedState(
    QVirtualKeyboardInputContextPrivate *d,
    QVirtualKeyboardInputContextPrivate::State state)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardscopedstate.html

    Parameters
    ----------

    d : Optional[QVirtualKeyboardInputContextPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QVirtualKeyboardInputContextPrivate.State
      Passed on as its number.
    """
    #  QVirtualKeyboardScopedState::QVirtualKeyboardScopedState(
    #      QVirtualKeyboardInputContextPrivate *d,
    #      QVirtualKeyboardInputContextPrivate::State state)
    self._noteCreation(QVirtualKeyboardScopedState, lambda: Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN27QVirtualKeyboardScopedStateC1EP35QVirtualKeyboardInputC'
        'ontextPrivateNS0_5StateE',
        self._addressOf(d), state.value,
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
