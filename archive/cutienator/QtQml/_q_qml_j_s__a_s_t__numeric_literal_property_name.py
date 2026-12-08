"""
QQmlJS::AST::NumericLiteralPropertyName binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::NumericLiteralPropertyName to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class NumericLiteralPropertyName(QQmlJS.AST.PropertyName):
  """
  The cute side of Qt's QQmlJS::AST::NumericLiteralPropertyName: a plain
  Python object standing in front of one C++
  QQmlJS::AST::NumericLiteralPropertyName.

  It is built on the cute 'QQmlJS::AST::PropertyName', as Qt's
  QQmlJS::AST::NumericLiteralPropertyName is built on Qt's
  QQmlJS::AST::PropertyName, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::NumericLiteralPropertyName that has a
  ritual and that Python can call so far, 2 names in all: 'accept0',
  'asString'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQmlJS::AST::NumericLiteralPropertyName that Python can
  read are attributes, 1 in all: 'id'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::NumericLiteralPropertyName is created at the first
    use, not by 'QQmlJS::AST::NumericLiteralPropertyName(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::NumericLiteralPropertyName.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::NumericLiteralPropertyName'

  #  A C++ QQmlJS::AST::NumericLiteralPropertyName Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_NumericLiteralPropertyName'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::NumericLiteralPropertyName, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> float:
    """
    Reads Qt's data member 'double
    QQmlJS::AST::NumericLiteralPropertyName::id'.
    """
    #  reads the data member double
    #      QQmlJS::AST::NumericLiteralPropertyName::id
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST26NumericLiteralPropertyName2id',
    )

  def asString(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::AST::NumericLiteralPropertyName::asString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteralpropertyname.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::AST::NumericLiteralPropertyName::asString() const
    ritual = 'ritual_ZNK6QQmlJS3AST26NumericLiteralPropertyName8asStringEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST26NumericLiteralPropertyName8asStringEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QQmlJS::AST::NumericLiteralPropertyName::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('id', value, int, float)
    #  writes the data member double
    #      QQmlJS::AST::NumericLiteralPropertyName::id
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST26NumericLiteralPropertyName2id', value,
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

  @overload(WAIT['QQmlJS.MemoryPool'], float)
  @overload(NoneType, float)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool], n: float) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::NumericLiteralPropertyName::NumericLiteralPropertyName(
    double n)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteralpropertyname.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : float
      Passed on as it is.
    """
    #  QQmlJS::AST::NumericLiteralPropertyName::
    #      NumericLiteralPropertyName(double n)
    self._noteCreation(NumericLiteralPropertyName, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST26NumericLiteralPropertyNameC1Ed',
        self._addressOf(pool), n,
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

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void
    QQmlJS::AST::NumericLiteralPropertyName::accept0(BaseVisitor *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-numericliteralpropertyname.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::NumericLiteralPropertyName::accept0(BaseVisitor
    #      *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST26NumericLiteralPropertyName7accept0EPNS0_11Ba'
        'seVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST26NumericLiteralPropertyName7accept0EPNS'
          '0_11BaseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
