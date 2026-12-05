"""
QmlIR::CompiledFunctionOrExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::CompiledFunctionOrExpression to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CompiledFunctionOrExpression(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::CompiledFunctionOrExpression: a plain Python
  object standing in front of one C++ QmlIR::CompiledFunctionOrExpression.

  C++ hands a QmlIR::CompiledFunctionOrExpression around as a copy, so every
  C++ QmlIR::CompiledFunctionOrExpression behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QmlIR::CompiledFunctionOrExpression yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QmlIR::CompiledFunctionOrExpression that Python can read are attributes, 4
  in all: 'parentNode', 'node', 'nameIndex', 'next'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QmlIR::CompiledFunctionOrExpression::~CompiledFunctionOrExpression()':
    the destructor: Python removes its C++
    QmlIR::CompiledFunctionOrExpression by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::CompiledFunctionOrExpression is created at the first use,
    not by 'QmlIR::CompiledFunctionOrExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::CompiledFunctionOrExpression back gives a copy
    the ritual made for Python, in a new cute
    QmlIR::CompiledFunctionOrExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::CompiledFunctionOrExpression'

  #  Qt's '~QmlIR::CompiledFunctionOrExpression()'. Naming it makes this a
  #  value class: Python owns every C++ QmlIR::CompiledFunctionOrExpression
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR28CompiledFunctionOrExpressionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::CompiledFunctionOrExpression, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  parentNode = Field()
  node = Field()
  nameIndex = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parentNode.GET
  def _getParentNode(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QmlIR::CompiledFunctionOrExpression::parentNode'.
    """
    #  reads the data member QQmlJS::AST::Node *
    #      QmlIR::CompiledFunctionOrExpression::parentNode
    address = self.uglySide.call(
        'ritual_get_5QmlIR28CompiledFunctionOrExpression10parentNode',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  @node.GET
  def _getNode(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QmlIR::CompiledFunctionOrExpression::node'.
    """
    #  reads the data member QQmlJS::AST::Node *
    #      QmlIR::CompiledFunctionOrExpression::node
    address = self.uglySide.call(
        'ritual_get_5QmlIR28CompiledFunctionOrExpression4node',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QmlIR::CompiledFunctionOrExpression::nameIndex'.
    """
    #  reads the data member quint32
    #      QmlIR::CompiledFunctionOrExpression::nameIndex
    return self.uglySide.call(
        'ritual_get_5QmlIR28CompiledFunctionOrExpression9nameIndex',
    )

  @next.GET
  def _getNext(self) -> Optional[CompiledFunctionOrExpression]:
    """
    Reads Qt's data member 'QmlIR::CompiledFunctionOrExpression *
    QmlIR::CompiledFunctionOrExpression::next'.
    """
    #  reads the data member CompiledFunctionOrExpression *
    #      QmlIR::CompiledFunctionOrExpression::next
    address = self.uglySide.call(
        'ritual_get_5QmlIR28CompiledFunctionOrExpression4next',
    )
    return CompiledFunctionOrExpression._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parentNode.SET
  def _setParentNode(self, value: QQmlJS.AST.Node) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QmlIR::CompiledFunctionOrExpression::parentNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException('parentNode', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member QQmlJS::AST::Node *
    #      QmlIR::CompiledFunctionOrExpression::parentNode
    self.uglySide.call(
        'ritual_set_5QmlIR28CompiledFunctionOrExpression10parentNode',
        self._addressOf(value),
    )

  @node.SET
  def _setNode(self, value: QQmlJS.AST.Node) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QmlIR::CompiledFunctionOrExpression::node'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException('node', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member QQmlJS::AST::Node *
    #      QmlIR::CompiledFunctionOrExpression::node
    self.uglySide.call(
        'ritual_set_5QmlIR28CompiledFunctionOrExpression4node',
        self._addressOf(value),
    )

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QmlIR::CompiledFunctionOrExpression::nameIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member quint32
    #      QmlIR::CompiledFunctionOrExpression::nameIndex
    self.uglySide.call(
        'ritual_set_5QmlIR28CompiledFunctionOrExpression9nameIndex', value,
    )

  @next.SET
  def _setNext(self, value: CompiledFunctionOrExpression) -> None:
    """
    Writes Qt's data member 'QmlIR::CompiledFunctionOrExpression *
    QmlIR::CompiledFunctionOrExpression::next'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (CompiledFunctionOrExpression, NoneType)):
      raise TypeException(
          'next', value, CompiledFunctionOrExpression, NoneType)
    #  writes the data member CompiledFunctionOrExpression *
    #      QmlIR::CompiledFunctionOrExpression::next
    self.uglySide.call(
        'ritual_set_5QmlIR28CompiledFunctionOrExpression4next',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CompiledFunctionOrExpression:
    """
    Gives a new QmlIR::CompiledFunctionOrExpression made by Qt's copy
    constructor: a C++ QmlIR::CompiledFunctionOrExpression of its own, which
    Python owns, holding what this one holds.
    """
    return CompiledFunctionOrExpression(self)

  def __deepcopy__(self, memo: dict) -> CompiledFunctionOrExpression:
    """As '__copy__': C++ copies a QmlIR::CompiledFunctionOrExpression whole."""
    return CompiledFunctionOrExpression(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-compiledfunctionorexpression.html
    """
    #  QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression()
    self._noteCreation(
        CompiledFunctionOrExpression, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN5QmlIR28CompiledFunctionOrExpressionC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: CompiledFunctionOrExpression) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression(const
    QmlIR::CompiledFunctionOrExpression &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-compiledfunctionorexpression.html

    Parameters
    ----------

    other : CompiledFunctionOrExpression
      Passed on as a value: Qt reads the C++
      QmlIR::CompiledFunctionOrExpression, which stays Python's own.
    """
    #  QmlIR::CompiledFunctionOrExpression::CompiledFunctionOrExpression(
    #      const QmlIR::CompiledFunctionOrExpression &other)
    self._noteCreation(
        CompiledFunctionOrExpression, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN5QmlIR28CompiledFunctionOrExpressionC1ERKS0_',
            self._valueOf(other),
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


#  Qt's 'QList<QmlIR::CompiledFunctionOrExpression>': the list of
#  QmlIR::CompiledFunctionOrExpression, which
#  'QList[CompiledFunctionOrExpression]' gives. It is made here, so that
#  there is one as soon as there can be a
#  QmlIR::CompiledFunctionOrExpression.
QList.createSpecialization(
    CompiledFunctionOrExpression, 'value',
    make='ritual_list_make_QmlIR__CompiledFunctionOrExpression',
    add='ritual_list_add_QmlIR__CompiledFunctionOrExpression',
    size='ritual_list_size_QmlIR__CompiledFunctionOrExpression',
    at='ritual_list_at_QmlIR__CompiledFunctionOrExpression',
    drop='ritual_list_drop_QmlIR__CompiledFunctionOrExpression',
)
