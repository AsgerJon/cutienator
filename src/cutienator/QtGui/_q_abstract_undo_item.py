"""
QAbstractUndoItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextdocument.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals


class QAbstractUndoItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractUndoItem: a plain Python object standing in
  front of one C++ QAbstractUndoItem.

  What exists
  -----------

  Every function of Qt's QAbstractUndoItem that has a ritual and that Python
  can call so far, 2 names in all: 'undo', 'redo'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractUndoItem::~QAbstractUndoItem()': the destructor: Python
    never removes a C++ QAbstractUndoItem.

  What to expect
  --------------

  - The C++ QAbstractUndoItem is created at the first use, not by
    'QAbstractUndoItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractUndoItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractUndoItem'

  #  A C++ QAbstractUndoItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractUndoItem'

  #  The functions Qt calls itself that QAbstractUndoItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'undo': (
          ('_ZN17QAbstractUndoItem4undoEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'redo': (
          ('_ZN17QAbstractUndoItem4redoEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QAbstractUndoItem::QAbstractUndoItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractundoitem.html#QAbstractUndoItem
    """
    #  QAbstractUndoItem::QAbstractUndoItem()
    self._noteCreation(QAbstractUndoItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QAbstractUndoItemC1Ev',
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

  @AbstractCute
  def undo(self) -> None:
    """
    Qt's 'void QAbstractUndoItem::undo()', an abstract method: a class built
    on QAbstractUndoItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractundoitem.html#undo

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractUndoItem,
      as 'super().undo()': Qt has no 'undo' of its own to run.
    """
    #  void QAbstractUndoItem::undo()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractUndoItem has no 'undo' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN17QAbstractUndoItem4undoEv')

  @AbstractCute
  def redo(self) -> None:
    """
    Qt's 'void QAbstractUndoItem::redo()', an abstract method: a class built
    on QAbstractUndoItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractundoitem.html#redo

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractUndoItem,
      as 'super().redo()': Qt has no 'redo' of its own to run.
    """
    #  void QAbstractUndoItem::redo()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractUndoItem has no 'redo' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN17QAbstractUndoItem4redoEv')
