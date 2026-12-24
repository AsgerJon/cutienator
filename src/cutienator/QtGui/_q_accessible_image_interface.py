"""
QAccessibleImageInterface binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPoint, QSize


class QAccessibleImageInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleImageInterface: a plain Python object
  standing in front of one C++ QAccessibleImageInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleImageInterface that has a ritual and that
  Python can call so far, 3 names in all: 'imageDescription', 'imageSize',
  'imagePosition'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleImageInterface::~QAccessibleImageInterface()': the
    destructor: Python never removes a C++ QAccessibleImageInterface.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleImageInterface is created at the first use, not by
    'QAccessibleImageInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleImageInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleImageInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleImageInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleImageInterface'

  #  The functions Qt calls itself that QAccessibleImageInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'imageDescription': (
          ('_ZNK25QAccessibleImageInterface16imageDescriptionEv',
           ('address', 'text', ''),
           ()),
      ),
      'imageSize': (
          ('_ZNK25QAccessibleImageInterface9imageSizeEv',
           ('address', 'value', 'QtCore:QSize'),
           ()),
      ),
      'imagePosition': (
          ('_ZNK25QAccessibleImageInterface13imagePositionEv',
           ('address', 'value', 'QtCore:QPoint'),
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
  def imageDescription(self) -> str:
    """
    Qt's 'QString QAccessibleImageInterface::imageDescription() const', an
    abstract method: a class built on QAccessibleImageInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleimageinterface.html#imageDescription

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleImageInterface, as 'super().imageDescription()': Qt has no
      'imageDescription' of its own to run.
    """
    #  QString QAccessibleImageInterface::imageDescription() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleImageInterface has no
      'imageDescription' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleImageInterface16imageDescriptionEv',
    )

  @AbstractCute
  def imageSize(self) -> QSize:
    """
    Qt's 'QSize QAccessibleImageInterface::imageSize() const', an abstract
    method: a class built on QAccessibleImageInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleimageinterface.html#imageSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleImageInterface, as 'super().imageSize()': Qt has no
      'imageSize' of its own to run.
    """
    #  QSize QAccessibleImageInterface::imageSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleImageInterface has no 'imageSize' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleImageInterface9imageSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @AbstractCute
  def imagePosition(self) -> QPoint:
    """
    Qt's 'QPoint QAccessibleImageInterface::imagePosition() const', an
    abstract method: a class built on QAccessibleImageInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleimageinterface.html#imagePosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleImageInterface, as 'super().imagePosition()': Qt has no
      'imagePosition' of its own to run.
    """
    #  QPoint QAccessibleImageInterface::imagePosition() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleImageInterface has no 'imagePosition'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleImageInterface13imagePositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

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
    'QAccessibleImageInterface::QAccessibleImageInterface()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleimageinterface.html
    """
    #  QAccessibleImageInterface::QAccessibleImageInterface()
    self._noteCreation(QAccessibleImageInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QAccessibleImageInterfaceC1Ev',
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
