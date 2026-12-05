"""
QDesignerMetaDataBaseItemInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractmetadatabase.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']


class QDesignerMetaDataBaseItemInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerMetaDataBaseItemInterface: a plain Python
  object standing in front of one C++ QDesignerMetaDataBaseItemInterface.

  What exists
  -----------

  Every function of Qt's QDesignerMetaDataBaseItemInterface that has a ritual
  and that Python can call so far, 6 names in all: 'name', 'setName',
  'tabOrder', 'setTabOrder', 'enabled', 'setEnabled'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDesignerMetaDataBaseItemInterface::~QDesignerMetaDataBaseItemInterface(
    )': the destructor: Python never removes a C++
    QDesignerMetaDataBaseItemInterface.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerMetaDataBaseItemInterface is created at the first use,
    not by 'QDesignerMetaDataBaseItemInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerMetaDataBaseItemInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerMetaDataBaseItemInterface'

  #  A C++ QDesignerMetaDataBaseItemInterface Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerMetaDataBaseItemInterface'

  #  The functions Qt calls itself that QDesignerMetaDataBaseItemInterface is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK34QDesignerMetaDataBaseItemInterface4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'setName': (
          ('_ZN34QDesignerMetaDataBaseItemInterface7setNameERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'tabOrder': (
          ('_ZNK34QDesignerMetaDataBaseItemInterface8tabOrderEv',
           ('address', 'list', 'QList|QtWidgets:QWidget'),
           ()),
      ),
      'setTabOrder': (
          ('_ZN34QDesignerMetaDataBaseItemInterface11setTabOrderERK5QListIP'
           '7QWidgetE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtWidgets:QWidget'),
           )),
      ),
      'enabled': (
          ('_ZNK34QDesignerMetaDataBaseItemInterface7enabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setEnabled': (
          ('_ZN34QDesignerMetaDataBaseItemInterface10setEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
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
  def name(self) -> str:
    """
    Qt's 'QString QDesignerMetaDataBaseItemInterface::name() const', an
    abstract method: a class built on QDesignerMetaDataBaseItemInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def tabOrder(self) -> QList[QWidget]:
    """
    Qt's 'QList<QWidget *> QDesignerMetaDataBaseItemInterface::tabOrder()
    const', an abstract method: a class built on
    QDesignerMetaDataBaseItemInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html#tabOrder

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def enabled(self) -> bool:
    """
    Qt's 'bool QDesignerMetaDataBaseItemInterface::enabled() const', an
    abstract method: a class built on QDesignerMetaDataBaseItemInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html#enabled
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @abstract
  def setName(self, name: str) -> None:
    """
    Qt's 'void QDesignerMetaDataBaseItemInterface::setName(const QString
    &name)', an abstract method: a class built on
    QDesignerMetaDataBaseItemInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(QList[QWidget])
  @abstract
  def setTabOrder(self, tabOrder: QList[QWidget]) -> None:
    """
    Qt's 'void QDesignerMetaDataBaseItemInterface::setTabOrder(const
    QList<QWidget *> &tabOrder)', an abstract method: a class built on
    QDesignerMetaDataBaseItemInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html

    Parameters
    ----------

    tabOrder : QList[QWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """

  @overload(bool)
  @abstract
  def setEnabled(self, b: bool) -> None:
    """
    Qt's 'void QDesignerMetaDataBaseItemInterface::setEnabled(bool b)', an
    abstract method: a class built on QDesignerMetaDataBaseItemInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html#setEnabled

    Parameters
    ----------

    b : bool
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
    'QDesignerMetaDataBaseItemInterface::QDesignerMetaDataBaseItemInterface(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseiteminterface.html
    """
    #  QDesignerMetaDataBaseItemInterface::
    #      QDesignerMetaDataBaseItemInterface()
    self._noteCreation(
        QDesignerMetaDataBaseItemInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN34QDesignerMetaDataBaseItemInterfaceC1Ev',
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
