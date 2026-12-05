"""
QSpiAction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiAction to be private: it declares the class in a header it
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


class QSpiAction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiAction: a plain Python object standing in front
  of one C++ QSpiAction.

  C++ hands a QSpiAction around as a copy, so every C++ QSpiAction behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiAction yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QSpiAction that Python can read
  are attributes, 3 in all: 'name', 'description', 'keyBinding'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiAction::~QSpiAction()': the destructor: Python removes its C++
    QSpiAction by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpiAction is created at the first use, not by 'QSpiAction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiAction back gives a copy the ritual made for
    Python, in a new cute QSpiAction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiAction'

  #  Qt's '~QSpiAction()'. Naming it makes this a value class: Python owns
  #  every C++ QSpiAction behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QSpiActionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiAction, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  description = Field()
  keyBinding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSpiAction::name'.
    """
    #  reads the data member QString QSpiAction::name
    return self.uglySide.call('ritual_get_10QSpiAction4name')

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QSpiAction::description'.
    """
    #  reads the data member QString QSpiAction::description
    return self.uglySide.call('ritual_get_10QSpiAction11description')

  @keyBinding.GET
  def _getKeyBinding(self) -> str:
    """
    Reads Qt's data member 'QString QSpiAction::keyBinding'.
    """
    #  reads the data member QString QSpiAction::keyBinding
    return self.uglySide.call('ritual_get_10QSpiAction10keyBinding')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiAction::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSpiAction::name
    self.uglySide.call('ritual_set_10QSpiAction4name', value)

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiAction::description'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QSpiAction::description
    self.uglySide.call('ritual_set_10QSpiAction11description', value)

  @keyBinding.SET
  def _setKeyBinding(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiAction::keyBinding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('keyBinding', value, str)
    #  writes the data member QString QSpiAction::keyBinding
    self.uglySide.call('ritual_set_10QSpiAction10keyBinding', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiAction:
    """
    Gives a new QSpiAction made by Qt's copy constructor: a C++ QSpiAction of
    its own, which Python owns, holding what this one holds.
    """
    return QSpiAction(self)

  def __deepcopy__(self, memo: dict) -> QSpiAction:
    """As '__copy__': C++ copies a QSpiAction whole."""
    return QSpiAction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpiAction::QSpiAction()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspiaction.html#QSpiAction
    """
    #  QSpiAction::QSpiAction()
    self._noteCreation(QSpiAction, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QSpiActionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpiAction) -> None:
    """
    Notes what was given, for Qt's 'QSpiAction::QSpiAction(const QSpiAction
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspiaction.html#QSpiAction

    Parameters
    ----------

    other : QSpiAction
      Passed on as a value: Qt reads the C++ QSpiAction, which stays Python's
      own.
    """
    #  QSpiAction::QSpiAction(const QSpiAction &other)
    self._noteCreation(QSpiAction, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QSpiActionC1ERKS_', self._valueOf(other),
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
