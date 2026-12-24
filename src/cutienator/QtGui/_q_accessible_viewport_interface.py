"""
QAccessibleViewportInterface binding of the Qt C++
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

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals, SoughtUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF, QSizeF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QAccessibleViewportInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleViewportInterface: a plain Python object
  standing in front of one C++ QAccessibleViewportInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleViewportInterface that has a ritual and
  that Python can call so far, 5 names in all: 'contentSize', 'position',
  'viewportSize', 'isIndexed', 'setPosition'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleViewportInterface::~QAccessibleViewportInterface()': the
    destructor: Python never removes a C++ QAccessibleViewportInterface.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleViewportInterface is created at the first use, not by
    'QAccessibleViewportInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleViewportInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleViewportInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleViewportInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleViewportInterface'

  #  The functions Qt calls itself that QAccessibleViewportInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'contentSize': (
          ('_ZNK28QAccessibleViewportInterface11contentSizeEv',
           ('address', 'value', 'QtCore:QSizeF'),
           ()),
      ),
      'position': (
          ('_ZNK28QAccessibleViewportInterface8positionEv',
           ('address', 'value', 'QtCore:QPointF'),
           ()),
      ),
      'viewportSize': (
          ('_ZNK28QAccessibleViewportInterface12viewportSizeEv',
           ('address', 'value', 'QtCore:QSizeF'),
           ()),
      ),
      'isIndexed': (
          ('_ZNK28QAccessibleViewportInterface9isIndexedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setPosition': (
          ('_ZN28QAccessibleViewportInterface11setPositionE7QPointF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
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

  @AbstractCute
  def contentSize(self) -> QSizeF:
    """
    Qt's 'QSizeF QAccessibleViewportInterface::contentSize() const', an
    abstract method: a class built on QAccessibleViewportInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html#contentSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleViewportInterface, as 'super().contentSize()': Qt has no
      'contentSize' of its own to run.
    """
    #  QSizeF QAccessibleViewportInterface::contentSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleViewportInterface has no 'contentSize'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QAccessibleViewportInterface11contentSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  @AbstractCute
  def position(self) -> QPointF:
    """
    Qt's 'QPointF QAccessibleViewportInterface::position() const', an
    abstract method: a class built on QAccessibleViewportInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleViewportInterface, as 'super().position()': Qt has no
      'position' of its own to run.
    """
    #  QPointF QAccessibleViewportInterface::position() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleViewportInterface has no 'position' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QAccessibleViewportInterface8positionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @AbstractCute
  def viewportSize(self) -> QSizeF:
    """
    Qt's 'QSizeF QAccessibleViewportInterface::viewportSize() const', an
    abstract method: a class built on QAccessibleViewportInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html#viewportSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleViewportInterface, as 'super().viewportSize()': Qt has no
      'viewportSize' of its own to run.
    """
    #  QSizeF QAccessibleViewportInterface::viewportSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleViewportInterface has no
      'viewportSize' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK28QAccessibleViewportInterface12viewportSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  @AbstractCute
  def isIndexed(self) -> bool:
    """
    Qt's 'bool QAccessibleViewportInterface::isIndexed() const', an abstract
    method: a class built on QAccessibleViewportInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html#isIndexed

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleViewportInterface, as 'super().isIndexed()': Qt has no
      'isIndexed' of its own to run.
    """
    #  bool QAccessibleViewportInterface::isIndexed() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleViewportInterface has no 'isIndexed'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK28QAccessibleViewportInterface9isIndexedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPointF)
  @AbstractCute
  def setPosition(self, position: QPointF) -> None:
    """
    Qt's 'void QAccessibleViewportInterface::setPosition(QPointF position)',
    an abstract method: a class built on QAccessibleViewportInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html#setPosition

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleViewportInterface, as 'super().setPosition(position)': Qt
      has no 'setPosition' of its own to run.
    """
    #  void QAccessibleViewportInterface::setPosition(QPointF position)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleViewportInterface has no 'setPosition'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN28QAccessibleViewportInterface11setPositionE7QPointF',
        self._valueOf(position),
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
    'QAccessibleViewportInterface::QAccessibleViewportInterface()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleviewportinterface.html
    """
    #  QAccessibleViewportInterface::QAccessibleViewportInterface()
    self._noteCreation(
        QAccessibleViewportInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QAccessibleViewportInterfaceC1Ev',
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
