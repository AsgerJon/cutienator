"""
QKeyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qkeysequence_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QKeyBinding to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QKeySequence


class QKeyBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QKeyBinding: a plain Python object standing in front
  of one C++ QKeyBinding.

  C++ hands a QKeyBinding around as a copy, so every C++ QKeyBinding behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QKeyBinding yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QKeyBinding that Python can read
  are attributes, 4 in all: 'standardKey', 'priority', 'shortcut',
  'platform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QKeyBinding::~QKeyBinding()': the destructor: Python removes its
    C++ QKeyBinding by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QKeyBinding is created at the first use, not by
    'QKeyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QKeyBinding back gives a copy the ritual made for
    Python, in a new cute QKeyBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QKeyBinding'

  #  Qt's '~QKeyBinding()'. Naming it makes this a value class: Python owns
  #  every C++ QKeyBinding behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QKeyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QKeyBinding, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  standardKey = Field()
  priority = Field()
  shortcut = Field()
  platform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @standardKey.GET
  def _getStandardKey(self) -> QKeySequence.StandardKey:
    """
    Reads Qt's data member 'QKeySequence::StandardKey
    QKeyBinding::standardKey'.
    """
    #  reads the data member QKeySequence::StandardKey
    #      QKeyBinding::standardKey
    return QKeySequence.StandardKey(self.uglySide.call(
        'ritual_get_11QKeyBinding11standardKey',
    ))

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'uchar QKeyBinding::priority'.
    """
    #  reads the data member uchar QKeyBinding::priority
    return self.uglySide.call('ritual_get_11QKeyBinding8priority')

  @shortcut.GET
  def _getShortcut(self) -> QKeyCombination:
    """
    Reads Qt's data member 'QKeyCombination QKeyBinding::shortcut' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QKeyBinding. It keeps this object alive while it is held.
    """
    #  reads the data member QKeyCombination QKeyBinding::shortcut
    address = self.uglySide.call('ritual_get_11QKeyBinding8shortcut')
    from ..QtCore import QKeyCombination
    return QKeyCombination._cuteInside(address, self)

  @platform.GET
  def _getPlatform(self) -> int:
    """
    Reads Qt's data member 'uint QKeyBinding::platform'.
    """
    #  reads the data member uint QKeyBinding::platform
    return self.uglySide.call('ritual_get_11QKeyBinding8platform')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @standardKey.SET
  def _setStandardKey(self, value: QKeySequence.StandardKey) -> None:
    """
    Writes Qt's data member 'QKeySequence::StandardKey
    QKeyBinding::standardKey'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QKeySequence.StandardKey):
      raise TypeException('standardKey', value, QKeySequence.StandardKey)
    #  writes the data member QKeySequence::StandardKey
    #      QKeyBinding::standardKey
    self.uglySide.call('ritual_set_11QKeyBinding11standardKey', value.value)

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QKeyBinding::priority'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member uchar QKeyBinding::priority
    self.uglySide.call('ritual_set_11QKeyBinding8priority', value)

  @shortcut.SET
  def _setShortcut(self, value: QKeyCombination) -> None:
    """
    Writes Qt's data member 'QKeyCombination QKeyBinding::shortcut'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QKeyCombination
    if not isinstance(value, QKeyCombination):
      raise TypeException('shortcut', value, QKeyCombination)
    #  writes the data member QKeyCombination QKeyBinding::shortcut
    self.uglySide.call(
        'ritual_set_11QKeyBinding8shortcut', self._valueOf(value),
    )

  @platform.SET
  def _setPlatform(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QKeyBinding::platform'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('platform', value, int)
    #  writes the data member uint QKeyBinding::platform
    self.uglySide.call('ritual_set_11QKeyBinding8platform', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QKeyBinding:
    """
    Gives a new QKeyBinding made by Qt's copy constructor: a C++ QKeyBinding
    of its own, which Python owns, holding what this one holds.
    """
    return QKeyBinding(self)

  def __deepcopy__(self, memo: dict) -> QKeyBinding:
    """As '__copy__': C++ copies a QKeyBinding whole."""
    return QKeyBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QKeyBinding::QKeyBinding()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qkeybinding.html#QKeyBinding
    """
    #  QKeyBinding::QKeyBinding()
    self._noteCreation(QKeyBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QKeyBindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QKeyBinding) -> None:
    """
    Notes what was given, for Qt's 'QKeyBinding::QKeyBinding(const
    QKeyBinding &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qkeybinding.html#QKeyBinding

    Parameters
    ----------

    other : QKeyBinding
      Passed on as a value: Qt reads the C++ QKeyBinding, which stays
      Python's own.
    """
    #  QKeyBinding::QKeyBinding(const QKeyBinding &other)
    self._noteCreation(QKeyBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QKeyBindingC1ERKS_', self._valueOf(other),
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
