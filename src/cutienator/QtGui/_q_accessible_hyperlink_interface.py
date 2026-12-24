"""
QAccessibleHyperlinkInterface binding of the Qt C++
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


class QAccessibleHyperlinkInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleHyperlinkInterface: a plain Python object
  standing in front of one C++ QAccessibleHyperlinkInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleHyperlinkInterface that has a ritual and
  that Python can call so far, 5 names in all: 'anchor', 'anchorTarget',
  'startIndex', 'endIndex', 'isValid'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleHyperlinkInterface::~QAccessibleHyperlinkInterface()':
    the destructor: Python never removes a C++ QAccessibleHyperlinkInterface.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleHyperlinkInterface is created at the first use, not by
    'QAccessibleHyperlinkInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleHyperlinkInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleHyperlinkInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleHyperlinkInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleHyperlinkInterface'

  #  The functions Qt calls itself that QAccessibleHyperlinkInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'anchor': (
          ('_ZNK29QAccessibleHyperlinkInterface6anchorEv',
           ('address', 'text', ''),
           ()),
      ),
      'anchorTarget': (
          ('_ZNK29QAccessibleHyperlinkInterface12anchorTargetEv',
           ('address', 'text', ''),
           ()),
      ),
      'startIndex': (
          ('_ZNK29QAccessibleHyperlinkInterface10startIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'endIndex': (
          ('_ZNK29QAccessibleHyperlinkInterface8endIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'isValid': (
          ('_ZNK29QAccessibleHyperlinkInterface7isValidEv',
           ('bool', 'number', ''),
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

  @AbstractCute
  def anchor(self) -> str:
    """
    Qt's 'QString QAccessibleHyperlinkInterface::anchor() const', an abstract
    method: a class built on QAccessibleHyperlinkInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html#anchor

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleHyperlinkInterface, as 'super().anchor()': Qt has no
      'anchor' of its own to run.
    """
    #  QString QAccessibleHyperlinkInterface::anchor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleHyperlinkInterface has no 'anchor' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleHyperlinkInterface6anchorEv',
    )

  @AbstractCute
  def anchorTarget(self) -> str:
    """
    Qt's 'QString QAccessibleHyperlinkInterface::anchorTarget() const', an
    abstract method: a class built on QAccessibleHyperlinkInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html#anchorTarget

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleHyperlinkInterface, as 'super().anchorTarget()': Qt has no
      'anchorTarget' of its own to run.
    """
    #  QString QAccessibleHyperlinkInterface::anchorTarget() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleHyperlinkInterface has no
      'anchorTarget' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleHyperlinkInterface12anchorTargetEv',
    )

  @AbstractCute
  def startIndex(self) -> int:
    """
    Qt's 'int QAccessibleHyperlinkInterface::startIndex() const', an abstract
    method: a class built on QAccessibleHyperlinkInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html#startIndex

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleHyperlinkInterface, as 'super().startIndex()': Qt has no
      'startIndex' of its own to run.
    """
    #  int QAccessibleHyperlinkInterface::startIndex() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleHyperlinkInterface has no 'startIndex'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleHyperlinkInterface10startIndexEv',
    )

  @AbstractCute
  def endIndex(self) -> int:
    """
    Qt's 'int QAccessibleHyperlinkInterface::endIndex() const', an abstract
    method: a class built on QAccessibleHyperlinkInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html#endIndex

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleHyperlinkInterface, as 'super().endIndex()': Qt has no
      'endIndex' of its own to run.
    """
    #  int QAccessibleHyperlinkInterface::endIndex() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleHyperlinkInterface has no 'endIndex'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleHyperlinkInterface8endIndexEv',
    )

  @AbstractCute
  def isValid(self) -> bool:
    """
    Qt's 'bool QAccessibleHyperlinkInterface::isValid() const', an abstract
    method: a class built on QAccessibleHyperlinkInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html#isValid

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleHyperlinkInterface, as 'super().isValid()': Qt has no
      'isValid' of its own to run.
    """
    #  bool QAccessibleHyperlinkInterface::isValid() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleHyperlinkInterface has no 'isValid' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleHyperlinkInterface7isValidEv',
    )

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
    'QAccessibleHyperlinkInterface::QAccessibleHyperlinkInterface()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblehyperlinkinterface.html
    """
    #  QAccessibleHyperlinkInterface::QAccessibleHyperlinkInterface()
    self._noteCreation(
        QAccessibleHyperlinkInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QAccessibleHyperlinkInterfaceC1Ev',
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
