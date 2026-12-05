"""
QDesignerMemberSheetExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/membersheet.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray


class QDesignerMemberSheetExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerMemberSheetExtension: a plain Python object
  standing in front of one C++ QDesignerMemberSheetExtension.

  What exists
  -----------

  Every function of Qt's QDesignerMemberSheetExtension that has a ritual and
  that Python can call so far, 14 names in all: 'count', 'indexOf',
  'memberName', 'memberGroup', 'setMemberGroup', 'isVisible', 'setVisible',
  'isSignal', 'isSlot', 'inheritedFromWidget', 'declaredInClass',
  'signature', 'parameterTypes', 'parameterNames'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerMemberSheetExtension::~QDesignerMemberSheetExtension()':
    the destructor: Python never removes a C++ QDesignerMemberSheetExtension.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerMemberSheetExtension is created at the first use, not by
    'QDesignerMemberSheetExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerMemberSheetExtension.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerMemberSheetExtension'

  #  A C++ QDesignerMemberSheetExtension Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerMemberSheetExtension'

  #  The functions Qt calls itself that QDesignerMemberSheetExtension is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'count': (
          ('_ZNK29QDesignerMemberSheetExtension5countEv',
           ('int', 'number', ''),
           ()),
      ),
      'indexOf': (
          ('_ZNK29QDesignerMemberSheetExtension7indexOfERK7QString',
           ('int', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'memberName': (
          ('_ZNK29QDesignerMemberSheetExtension10memberNameEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'memberGroup': (
          ('_ZNK29QDesignerMemberSheetExtension11memberGroupEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setMemberGroup': (
          ('_ZN29QDesignerMemberSheetExtension14setMemberGroupEiRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'text', ''),
           )),
      ),
      'isVisible': (
          ('_ZNK29QDesignerMemberSheetExtension9isVisibleEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setVisible': (
          ('_ZN29QDesignerMemberSheetExtension10setVisibleEib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'isSignal': (
          ('_ZNK29QDesignerMemberSheetExtension8isSignalEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isSlot': (
          ('_ZNK29QDesignerMemberSheetExtension6isSlotEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'inheritedFromWidget': (
          ('_ZNK29QDesignerMemberSheetExtension19inheritedFromWidgetEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'declaredInClass': (
          ('_ZNK29QDesignerMemberSheetExtension15declaredInClassEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'signature': (
          ('_ZNK29QDesignerMemberSheetExtension9signatureEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'parameterTypes': (
          ('_ZNK29QDesignerMemberSheetExtension14parameterTypesEi',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'parameterNames': (
          ('_ZNK29QDesignerMemberSheetExtension14parameterNamesEi',
           ('address', 'list', 'QList|QtCore:QByteArray'),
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
    Qt's 'int QDesignerMemberSheetExtension::count() const', an abstract
    method: a class built on QDesignerMemberSheetExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#count
    """

  @overload(str)
  @abstract
  def indexOf(self, name: str) -> int:
    """
    Qt's 'int QDesignerMemberSheetExtension::indexOf(const QString &name)
    const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#indexOf

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(int)
  @abstract
  def memberName(self, index: int) -> str:
    """
    Qt's 'QString QDesignerMemberSheetExtension::memberName(int index)
    const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#memberName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def memberGroup(self, index: int) -> str:
    """
    Qt's 'QString QDesignerMemberSheetExtension::memberGroup(int index)
    const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#memberGroup

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def isVisible(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerMemberSheetExtension::isVisible(int index) const', an
    abstract method: a class built on QDesignerMemberSheetExtension writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#isVisible

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def isSignal(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerMemberSheetExtension::isSignal(int index) const', an
    abstract method: a class built on QDesignerMemberSheetExtension writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#isSignal

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def isSlot(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerMemberSheetExtension::isSlot(int index) const', an
    abstract method: a class built on QDesignerMemberSheetExtension writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#isSlot

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def inheritedFromWidget(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerMemberSheetExtension::inheritedFromWidget(int index)
    const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def declaredInClass(self, index: int) -> str:
    """
    Qt's 'QString QDesignerMemberSheetExtension::declaredInClass(int index)
    const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#declaredInClass

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def signature(self, index: int) -> str:
    """
    Qt's 'QString QDesignerMemberSheetExtension::signature(int index) const',
    an abstract method: a class built on QDesignerMemberSheetExtension writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#signature

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def parameterTypes(self, index: int) -> QList[QByteArray]:
    """
    Qt's 'QList<QByteArray> QDesignerMemberSheetExtension::parameterTypes(int
    index) const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#parameterTypes

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(int)
  @abstract
  def parameterNames(self, index: int) -> QList[QByteArray]:
    """
    Qt's 'QList<QByteArray> QDesignerMemberSheetExtension::parameterNames(int
    index) const', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#parameterNames

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, str)
  @abstract
  def setMemberGroup(self, index: int, group: str) -> None:
    """
    Qt's 'void QDesignerMemberSheetExtension::setMemberGroup(int index, const
    QString &group)', an abstract method: a class built on
    QDesignerMemberSheetExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#setMemberGroup

    Parameters
    ----------

    index : int
      Passed on as it is.

    group : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(int, bool)
  @abstract
  def setVisible(self, index: int, b: bool) -> None:
    """
    Qt's 'void QDesignerMemberSheetExtension::setVisible(int index, bool b)',
    an abstract method: a class built on QDesignerMemberSheetExtension writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html#setVisible

    Parameters
    ----------

    index : int
      Passed on as it is.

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
    'QDesignerMemberSheetExtension::QDesignerMemberSheetExtension()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermembersheetextension.html
    """
    #  QDesignerMemberSheetExtension::QDesignerMemberSheetExtension()
    self._noteCreation(
        QDesignerMemberSheetExtension, lambda: Rituals.callFrom(
            'QtDesigner', 'ritual_ZN29QDesignerMemberSheetExtensionC1Ev',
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
