"""
QSvgStyleProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgStyleProperty to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgStyleProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgStyleProperty: a plain Python object standing in
  front of one C++ QSvgStyleProperty.

  What exists
  -----------

  Every function of Qt's QSvgStyleProperty that has a ritual and that Python
  can call so far, 4 names in all: 'apply', 'revert', 'type', 'isDefault'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgStyleProperty::~QSvgStyleProperty()': the destructor: Python
    never removes a C++ QSvgStyleProperty.

  What to expect
  --------------

  - The C++ QSvgStyleProperty is created at the first use, not by
    'QSvgStyleProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgStyleProperty.
  """

  #  The enums Qt writes inside QSvgStyleProperty, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QSvgStyleProperty::Type' of Qt, with the 10 names Qt gives in
    it.
    """

    Quality = Kee[int](0)
    Fill = Kee[int](1)
    ViewportFill = Kee[int](2)
    Font = Kee[int](3)
    Stroke = Kee[int](4)
    Transform = Kee[int](5)
    Opacity = Kee[int](6)
    CompOp = Kee[int](7)
    Offset = Kee[int](8)
    NumTypes = Kee[int](9)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgStyleProperty'

  #  A C++ QSvgStyleProperty Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgStyleProperty'

  #  The functions Qt calls itself that QSvgStyleProperty is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'apply': (
          ('_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraS'
           'tates',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgNode'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'revert': (
          ('_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'type': (
          ('_ZNK17QSvgStyleProperty4typeEv',
           ('int', 'enum', 'QtSvg:QSvgStyleProperty.Type'),
           ()),
      ),
      'isDefault': (
          ('_ZNK17QSvgStyleProperty9isDefaultEv',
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

  @abstract
  def type(self) -> Type:
    """
    Qt's 'Type QSvgStyleProperty::type() const', an abstract method: a class
    built on QSvgStyleProperty writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstyleproperty.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QSvgStyleProperty::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstyleproperty.html#isDefault
    """
    #  bool QSvgStyleProperty::isDefault() const
    ritual = 'ritual_ZNK17QSvgStyleProperty9isDefaultEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSvgStyleProperty9isDefaultEv'
    return self.uglySide.call(ritual)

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
    Notes what was given, for Qt's 'QSvgStyleProperty::QSvgStyleProperty()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstyleproperty.html#QSvgStyleProperty
    """
    #  QSvgStyleProperty::QSvgStyleProperty()
    self._noteCreation(QSvgStyleProperty, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgStylePropertyC1Ev',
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  @abstract
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Qt's 'void QSvgStyleProperty::apply(QPainter *p, const QSvgNode *node,
    QSvgExtraStates &states)', an abstract method: a class built on
    QSvgStyleProperty writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstyleproperty.html#apply

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  @abstract
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Qt's 'void QSvgStyleProperty::revert(QPainter *p, QSvgExtraStates
    &states)', an abstract method: a class built on QSvgStyleProperty writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstyleproperty.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """


#  Qt's 'QList<QSvgStyleProperty *>': the list of QSvgStyleProperty, which
#  'QList[QSvgStyleProperty]' gives. It is made here, so that there is one as
#  soon as there can be a QSvgStyleProperty.
QList.createSpecialization(
    QSvgStyleProperty, 'address',
    make='ritual_list_make_QSvgStyleProperty_ptr',
    add='ritual_list_add_QSvgStyleProperty_ptr',
    size='ritual_list_size_QSvgStyleProperty_ptr',
    at='ritual_list_at_QSvgStyleProperty_ptr',
    drop='ritual_list_drop_QSvgStyleProperty_ptr',
)
