"""
QAccessibleEditableTextInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals, SoughtUgly


class QAccessibleEditableTextInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleEditableTextInterface: a plain Python
  object standing in front of one C++ QAccessibleEditableTextInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleEditableTextInterface that has a ritual
  and that Python can call so far, 3 names in all: 'deleteText',
  'insertText', 'replaceText'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAccessibleEditableTextInterface::~QAccessibleEditableTextInterface()':
    the destructor: Python never removes a C++
    QAccessibleEditableTextInterface.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleEditableTextInterface is created at the first use, not
    by 'QAccessibleEditableTextInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleEditableTextInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleEditableTextInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleEditableTextInterface Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleEditableTextInterface'

  #  The functions Qt calls itself that QAccessibleEditableTextInterface is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'deleteText': (
          ('_ZN32QAccessibleEditableTextInterface10deleteTextEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'insertText': (
          ('_ZN32QAccessibleEditableTextInterface10insertTextEiRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'text', ''),
           )),
      ),
      'replaceText': (
          ('_ZN32QAccessibleEditableTextInterface11replaceTextEiiRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'text', ''),
           )),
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
    Notes what was given, for Qt's
    'QAccessibleEditableTextInterface::QAccessibleEditableTextInterface()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleeditabletextinterface.html
    """
    #  QAccessibleEditableTextInterface::QAccessibleEditableTextInterface()
    self._noteCreation(
        QAccessibleEditableTextInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN32QAccessibleEditableTextInterfaceC1Ev',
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

  @overload(int, int)
  @AbstractCute
  def deleteText(self, startOffset: int, endOffset: int) -> None:
    """
    Qt's 'void QAccessibleEditableTextInterface::deleteText(int startOffset,
    int endOffset)', an abstract method: a class built on
    QAccessibleEditableTextInterface writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleeditabletextinterface.html#deleteText

    Parameters
    ----------

    startOffset : int
      Passed on as it is.

    endOffset : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleEditableTextInterface, as 'super().deleteText(startOffset,
      endOffset)': Qt has no 'deleteText' of its own to run.
    """
    #  void QAccessibleEditableTextInterface::deleteText(int startOffset, int
    #      endOffset)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleEditableTextInterface has no
      'deleteText' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN32QAccessibleEditableTextInterface10deleteTextEii',
        startOffset, endOffset,
    )

  @overload(int, str)
  @AbstractCute
  def insertText(self, offset: int, text: str) -> None:
    """
    Qt's 'void QAccessibleEditableTextInterface::insertText(int offset, const
    QString &text)', an abstract method: a class built on
    QAccessibleEditableTextInterface writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleeditabletextinterface.html#insertText

    Parameters
    ----------

    offset : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleEditableTextInterface, as 'super().insertText(offset,
      text)': Qt has no 'insertText' of its own to run.
    """
    #  void QAccessibleEditableTextInterface::insertText(int offset, const
    #      QString &text)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleEditableTextInterface has no
      'insertText' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN32QAccessibleEditableTextInterface10insertTextEiRK7QStrin'
        'g',
        offset, text,
    )

  @overload(int, int, str)
  @AbstractCute
  def replaceText(self, startOffset: int, endOffset: int, text: str) -> None:
    """
    Qt's 'void QAccessibleEditableTextInterface::replaceText(int startOffset,
    int endOffset, const QString &text)', an abstract method: a class built
    on QAccessibleEditableTextInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleeditabletextinterface.html#replaceText

    Parameters
    ----------

    startOffset : int
      Passed on as it is.

    endOffset : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleEditableTextInterface, as 'super().replaceText(startOffset,
      endOffset, text)': Qt has no 'replaceText' of its own to run.
    """
    #  void QAccessibleEditableTextInterface::replaceText(int startOffset,
    #      int endOffset, const QString &text)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleEditableTextInterface has no
      'replaceText' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN32QAccessibleEditableTextInterface11replaceTextEiiRK7QStr'
        'ing',
        startOffset, endOffset, text,
    )
