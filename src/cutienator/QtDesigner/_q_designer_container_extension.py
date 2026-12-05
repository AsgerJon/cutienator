"""
QDesignerContainerExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/container.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerContainerExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerContainerExtension: a plain Python object
  standing in front of one C++ QDesignerContainerExtension.

  What exists
  -----------

  Every function of Qt's QDesignerContainerExtension that has a ritual and
  that Python can call so far, 9 names in all: 'count', 'widget',
  'currentIndex', 'setCurrentIndex', 'canAddWidget', 'addWidget',
  'insertWidget', 'canRemove', 'remove'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerContainerExtension::~QDesignerContainerExtension()': the
    destructor: Python never removes a C++ QDesignerContainerExtension.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerContainerExtension is created at the first use, not by
    'QDesignerContainerExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerContainerExtension.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerContainerExtension'

  #  A C++ QDesignerContainerExtension Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerContainerExtension'

  #  The functions Qt calls itself that QDesignerContainerExtension is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'count': (
          ('_ZNK27QDesignerContainerExtension5countEv',
           ('int', 'number', ''),
           ()),
      ),
      'widget': (
          ('_ZNK27QDesignerContainerExtension6widgetEi',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('int', 'number', ''),
           )),
      ),
      'currentIndex': (
          ('_ZNK27QDesignerContainerExtension12currentIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'setCurrentIndex': (
          ('_ZN27QDesignerContainerExtension15setCurrentIndexEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'canAddWidget': (
          ('_ZNK27QDesignerContainerExtension12canAddWidgetEv',
           ('bool', 'number', ''),
           ()),
      ),
      'addWidget': (
          ('_ZN27QDesignerContainerExtension9addWidgetEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'insertWidget': (
          ('_ZN27QDesignerContainerExtension12insertWidgetEiP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'canRemove': (
          ('_ZNK27QDesignerContainerExtension9canRemoveEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'remove': (
          ('_ZN27QDesignerContainerExtension6removeEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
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

  @abstract
  def count(self) -> int:
    """
    Qt's 'int QDesignerContainerExtension::count() const', an abstract
    method: a class built on QDesignerContainerExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#count
    """

  @overload(int)
  @abstract
  def widget(self, index: int) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerContainerExtension::widget(int index) const', an
    abstract method: a class built on QDesignerContainerExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#widget

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def currentIndex(self) -> int:
    """
    Qt's 'int QDesignerContainerExtension::currentIndex() const', an abstract
    method: a class built on QDesignerContainerExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#currentIndex
    """

  @abstract
  def canAddWidget(self) -> bool:
    """
    Qt's 'bool QDesignerContainerExtension::canAddWidget() const', an
    abstract method: a class built on QDesignerContainerExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#canAddWidget
    """

  @overload(int)
  @abstract
  def canRemove(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerContainerExtension::canRemove(int index) const', an
    abstract method: a class built on QDesignerContainerExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#canRemove

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @abstract
  def setCurrentIndex(self, index: int) -> None:
    """
    Qt's 'void QDesignerContainerExtension::setCurrentIndex(int index)', an
    abstract method: a class built on QDesignerContainerExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#setCurrentIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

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
    'QDesignerContainerExtension::QDesignerContainerExtension()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html
    """
    #  QDesignerContainerExtension::QDesignerContainerExtension()
    self._noteCreation(QDesignerContainerExtension, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN27QDesignerContainerExtensionC1Ev',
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

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def addWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerContainerExtension::addWidget(QWidget *widget)', an
    abstract method: a class built on QDesignerContainerExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#addWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(int, QWidget)
  @overload(int, NoneType)
  @abstract
  def insertWidget(self, index: int, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerContainerExtension::insertWidget(int index, QWidget
    *widget)', an abstract method: a class built on
    QDesignerContainerExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#insertWidget

    Parameters
    ----------

    index : int
      Passed on as it is.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(int)
  @abstract
  def remove(self, index: int) -> None:
    """
    Qt's 'void QDesignerContainerExtension::remove(int index)', an abstract
    method: a class built on QDesignerContainerExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercontainerextension.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
