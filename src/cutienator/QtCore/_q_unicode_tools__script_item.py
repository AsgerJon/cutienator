"""
QUnicodeTools::ScriptItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qunicodetools_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUnicodeTools::ScriptItem to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QChar


class ScriptItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUnicodeTools::ScriptItem: a plain Python object
  standing in front of one C++ QUnicodeTools::ScriptItem.

  C++ hands a QUnicodeTools::ScriptItem around as a copy, so every C++
  QUnicodeTools::ScriptItem behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QUnicodeTools::ScriptItem yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QUnicodeTools::ScriptItem that Python can read are attributes, 2 in all:
  'position', 'script'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUnicodeTools::ScriptItem::~ScriptItem()': the destructor: Python
    removes its C++ QUnicodeTools::ScriptItem by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QUnicodeTools::ScriptItem is created at the first use, not by
    'QUnicodeTools::ScriptItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUnicodeTools::ScriptItem back gives a copy the
    ritual made for Python, in a new cute QUnicodeTools::ScriptItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUnicodeTools::ScriptItem'

  #  Qt's '~QUnicodeTools::ScriptItem()'. Naming it makes this a value class:
  #  Python owns every C++ QUnicodeTools::ScriptItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QUnicodeTools10ScriptItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUnicodeTools::ScriptItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  position = Field()
  script = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> int:
    """
    Reads Qt's data member 'qsizetype QUnicodeTools::ScriptItem::position'.
    """
    #  reads the data member qsizetype QUnicodeTools::ScriptItem::position
    return self.uglySide.call(
        'ritual_get_13QUnicodeTools10ScriptItem8position',
    )

  @script.GET
  def _getScript(self) -> QChar.Script:
    """
    Reads Qt's data member 'QChar::Script QUnicodeTools::ScriptItem::script'.
    """
    #  reads the data member QChar::Script QUnicodeTools::ScriptItem::script
    return QChar.Script(self.uglySide.call(
        'ritual_get_13QUnicodeTools10ScriptItem6script',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QUnicodeTools::ScriptItem::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('position', value, int)
    #  writes the data member qsizetype QUnicodeTools::ScriptItem::position
    self.uglySide.call(
        'ritual_set_13QUnicodeTools10ScriptItem8position', value,
    )

  @script.SET
  def _setScript(self, value: QChar.Script) -> None:
    """
    Writes Qt's data member 'QChar::Script
    QUnicodeTools::ScriptItem::script'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QChar.Script):
      raise TypeException('script', value, QChar.Script)
    #  writes the data member QChar::Script QUnicodeTools::ScriptItem::script
    self.uglySide.call(
        'ritual_set_13QUnicodeTools10ScriptItem6script', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScriptItem:
    """
    Gives a new QUnicodeTools::ScriptItem made by Qt's copy constructor: a
    C++ QUnicodeTools::ScriptItem of its own, which Python owns, holding what
    this one holds.
    """
    return ScriptItem(self)

  def __deepcopy__(self, memo: dict) -> ScriptItem:
    """As '__copy__': C++ copies a QUnicodeTools::ScriptItem whole."""
    return ScriptItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUnicodeTools::ScriptItem::ScriptItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetools-scriptitem.html#ScriptItem
    """
    #  QUnicodeTools::ScriptItem::ScriptItem()
    self._noteCreation(ScriptItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnicodeTools10ScriptItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ScriptItem) -> None:
    """
    Notes what was given, for Qt's
    'QUnicodeTools::ScriptItem::ScriptItem(const QUnicodeTools::ScriptItem
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetools-scriptitem.html#ScriptItem

    Parameters
    ----------

    other : ScriptItem
      Passed on as a value: Qt reads the C++ QUnicodeTools::ScriptItem, which
      stays Python's own.
    """
    #  QUnicodeTools::ScriptItem::ScriptItem(const QUnicodeTools::ScriptItem
    #      &other)
    self._noteCreation(ScriptItem, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnicodeTools10ScriptItemC1ERKS0_',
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
