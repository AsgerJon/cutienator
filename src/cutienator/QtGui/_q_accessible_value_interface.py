"""
QAccessibleValueInterface binding of the Qt C++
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
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QAccessibleValueInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleValueInterface: a plain Python object
  standing in front of one C++ QAccessibleValueInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleValueInterface that has a ritual and that
  Python can call so far, 5 names in all: 'currentValue', 'setCurrentValue',
  'maximumValue', 'minimumValue', 'minimumStepSize'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleValueInterface::~QAccessibleValueInterface()': the
    destructor: Python never removes a C++ QAccessibleValueInterface.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleValueInterface is created at the first use, not by
    'QAccessibleValueInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleValueInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleValueInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleValueInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleValueInterface'

  #  The functions Qt calls itself that QAccessibleValueInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'currentValue': (
          ('_ZNK25QAccessibleValueInterface12currentValueEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'setCurrentValue': (
          ('_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'maximumValue': (
          ('_ZNK25QAccessibleValueInterface12maximumValueEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'minimumValue': (
          ('_ZNK25QAccessibleValueInterface12minimumValueEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'minimumStepSize': (
          ('_ZNK25QAccessibleValueInterface15minimumStepSizeEv',
           ('address', 'value', 'QtCore:QVariant'),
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
  def currentValue(self) -> QVariant:
    """
    Qt's 'QVariant QAccessibleValueInterface::currentValue() const', an
    abstract method: a class built on QAccessibleValueInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html#currentValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleValueInterface, as 'super().currentValue()': Qt has no
      'currentValue' of its own to run.
    """
    #  QVariant QAccessibleValueInterface::currentValue() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleValueInterface has no 'currentValue'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleValueInterface12currentValueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @AbstractCute
  def maximumValue(self) -> QVariant:
    """
    Qt's 'QVariant QAccessibleValueInterface::maximumValue() const', an
    abstract method: a class built on QAccessibleValueInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html#maximumValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleValueInterface, as 'super().maximumValue()': Qt has no
      'maximumValue' of its own to run.
    """
    #  QVariant QAccessibleValueInterface::maximumValue() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleValueInterface has no 'maximumValue'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleValueInterface12maximumValueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @AbstractCute
  def minimumValue(self) -> QVariant:
    """
    Qt's 'QVariant QAccessibleValueInterface::minimumValue() const', an
    abstract method: a class built on QAccessibleValueInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html#minimumValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleValueInterface, as 'super().minimumValue()': Qt has no
      'minimumValue' of its own to run.
    """
    #  QVariant QAccessibleValueInterface::minimumValue() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleValueInterface has no 'minimumValue'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleValueInterface12minimumValueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @AbstractCute
  def minimumStepSize(self) -> QVariant:
    """
    Qt's 'QVariant QAccessibleValueInterface::minimumStepSize() const', an
    abstract method: a class built on QAccessibleValueInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html#minimumStepSize

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleValueInterface, as 'super().minimumStepSize()': Qt has no
      'minimumStepSize' of its own to run.
    """
    #  QVariant QAccessibleValueInterface::minimumStepSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleValueInterface has no
      'minimumStepSize' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleValueInterface15minimumStepSizeEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant)
  @AbstractCute
  def setCurrentValue(self, value: QVariant) -> None:
    """
    Qt's 'void QAccessibleValueInterface::setCurrentValue(const QVariant
    &value)', an abstract method: a class built on QAccessibleValueInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html#setCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleValueInterface, as 'super().setCurrentValue(value)': Qt has
      no 'setCurrentValue' of its own to run.
    """
    #  void QAccessibleValueInterface::setCurrentValue(const QVariant &value)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleValueInterface has no
      'setCurrentValue' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant',
        self._valueOf(value),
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
    'QAccessibleValueInterface::QAccessibleValueInterface()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblevalueinterface.html
    """
    #  QAccessibleValueInterface::QAccessibleValueInterface()
    self._noteCreation(QAccessibleValueInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QAccessibleValueInterfaceC1Ev',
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
