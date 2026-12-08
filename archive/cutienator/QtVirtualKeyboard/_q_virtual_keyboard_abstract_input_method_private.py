"""
QVirtualKeyboardAbstractInputMethodPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardabstractinputmethod_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVirtualKeyboardAbstractInputMethodPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVirtualKeyboardAbstractInputMethodPrivate(QObjectPrivate):
  """
  The cute side of Qt's QVirtualKeyboardAbstractInputMethodPrivate: a plain
  Python object standing in front of one C++
  QVirtualKeyboardAbstractInputMethodPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QVirtualKeyboardAbstractInputMethodPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  No function of Qt's QVirtualKeyboardAbstractInputMethodPrivate yet. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QVirtualKeyboardAbstractInputMethodPrivate that Python can read are
  attributes, 1 in all: 'inputEngine'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QVirtualKeyboardAbstractInputMethodPrivate is created at the
    first use, not by 'QVirtualKeyboardAbstractInputMethodPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVirtualKeyboardAbstractInputMethodPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVirtualKeyboardAbstractInputMethodPrivate'

  #  A C++ QVirtualKeyboardAbstractInputMethodPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVirtualKeyboardAbstractInputMethodPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVirtualKeyboardAbstractInputMethodPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  inputEngine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inputEngine.GET
  def _getInputEngine(self) -> Optional[QVirtualKeyboardInputEngine]:
    """
    Reads Qt's data member 'QVirtualKeyboardInputEngine *
    QVirtualKeyboardAbstractInputMethodPrivate::inputEngine'.
    """
    #  reads the data member QVirtualKeyboardInputEngine *
    #      QVirtualKeyboardAbstractInputMethodPrivate::inputEngine
    address = self.uglySide.call(
        'ritual_get_42QVirtualKeyboardAbstractInputMethodPrivate11inputEngi'
        'ne',
    )
    from . import QVirtualKeyboardInputEngine
    return QVirtualKeyboardInputEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inputEngine.SET
  def _setInputEngine(self, value: QVirtualKeyboardInputEngine) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputEngine *
    QVirtualKeyboardAbstractInputMethodPrivate::inputEngine'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QVirtualKeyboardInputEngine
    if not isinstance(value, (QVirtualKeyboardInputEngine, NoneType)):
      raise TypeException(
          'inputEngine', value, QVirtualKeyboardInputEngine, NoneType)
    #  writes the data member QVirtualKeyboardInputEngine *
    #      QVirtualKeyboardAbstractInputMethodPrivate::inputEngine
    self.uglySide.call(
        'ritual_set_42QVirtualKeyboardAbstractInputMethodPrivate11inputEngi'
        'ne',
        self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVirtualKeyboardAbstractInputMethodPrivate::
    QVirtualKeyboardAbstractInputMethodPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardabstractinputmethodprivate.html
    """
    #  QVirtualKeyboardAbstractInputMethodPrivate::
    #      QVirtualKeyboardAbstractInputMethodPrivate()
    self._noteCreation(
        QVirtualKeyboardAbstractInputMethodPrivate, lambda: Rituals.callFrom(
            'QtVirtualKeyboard',
            'ritual_ZN42QVirtualKeyboardAbstractInputMethodPrivateC1Ev',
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
