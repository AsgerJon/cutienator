"""
QPostEventList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPostEventList to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QPostEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPostEvent = WAIT['QPostEvent']


class QPostEventList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPostEventList: a plain Python object standing in
  front of one C++ QPostEventList.

  What exists
  -----------

  Every function of Qt's QPostEventList that has a ritual and that Python can
  call so far, 1 name in all: 'addEvent'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QPostEventList that Python
  can read are attributes, 3 in all: 'recursion', 'startOffset',
  'insertionOffset'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QPostEventList is created at the first use, not by
    'QPostEventList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPostEventList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPostEventList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPostEventList, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  recursion = Field()
  startOffset = Field()
  insertionOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @recursion.GET
  def _getRecursion(self) -> int:
    """
    Reads Qt's data member 'int QPostEventList::recursion'.
    """
    #  reads the data member int QPostEventList::recursion
    return self.uglySide.call('ritual_get_14QPostEventList9recursion')

  @startOffset.GET
  def _getStartOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QPostEventList::startOffset'.
    """
    #  reads the data member qsizetype QPostEventList::startOffset
    return self.uglySide.call('ritual_get_14QPostEventList11startOffset')

  @insertionOffset.GET
  def _getInsertionOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QPostEventList::insertionOffset'.
    """
    #  reads the data member qsizetype QPostEventList::insertionOffset
    return self.uglySide.call('ritual_get_14QPostEventList15insertionOffset')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @recursion.SET
  def _setRecursion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPostEventList::recursion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('recursion', value, int)
    #  writes the data member int QPostEventList::recursion
    self.uglySide.call('ritual_set_14QPostEventList9recursion', value)

  @startOffset.SET
  def _setStartOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QPostEventList::startOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startOffset', value, int)
    #  writes the data member qsizetype QPostEventList::startOffset
    self.uglySide.call('ritual_set_14QPostEventList11startOffset', value)

  @insertionOffset.SET
  def _setInsertionOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QPostEventList::insertionOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('insertionOffset', value, int)
    #  writes the data member qsizetype QPostEventList::insertionOffset
    self.uglySide.call('ritual_set_14QPostEventList15insertionOffset', value)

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
    Notes what was given, for Qt's 'QPostEventList::QPostEventList()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qposteventlist.html#QPostEventList
    """
    #  QPostEventList::QPostEventList()
    self._noteCreation(QPostEventList, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QPostEventListC1Ev',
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

  @overload(QPostEvent)
  def addEvent(self, ev: QPostEvent) -> None:
    """
    Calls Qt's 'void QPostEventList::addEvent(const QPostEvent &ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qposteventlist.html#addEvent

    Parameters
    ----------

    ev : QPostEvent
      Passed on as a value: Qt reads the C++ QPostEvent, which stays Python's
      own.
    """
    #  void QPostEventList::addEvent(const QPostEvent &ev)
    self.uglySide.call(
        'ritual_ZN14QPostEventList8addEventERK10QPostEvent',
        self._valueOf(ev),
    )
