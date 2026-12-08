"""
QQmlJS::AST::LabelledStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::LabelledStatement to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class LabelledStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::LabelledStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::LabelledStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::LabelledStatement is built on Qt's QQmlJS::AST::Statement, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::LabelledStatement that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::LabelledStatement that Python can read are attributes, 4 in
  all: 'label', 'statement', 'identifierToken', 'colonToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::LabelledStatement is created at the first use, not
    by 'QQmlJS::AST::LabelledStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::LabelledStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::LabelledStatement'

  #  A C++ QQmlJS::AST::LabelledStatement Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_LabelledStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::LabelledStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  label = Field()
  statement = Field()
  identifierToken = Field()
  colonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.GET
  def _getLabel(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::LabelledStatement::label'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::LabelledStatement::label
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17LabelledStatement5label',
    )

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Reads Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::LabelledStatement::statement'.
    """
    #  reads the data member Statement *
    #      QQmlJS::AST::LabelledStatement::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17LabelledStatement9statement',
    )
    return QQmlJS.AST.Statement._cuteAt(address)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::LabelledStatement::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::LabelledStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::LabelledStatement::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17LabelledStatement15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::LabelledStatement::colonToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::LabelledStatement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::LabelledStatement::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17LabelledStatement10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::LabelledStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-labelledstatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::LabelledStatement::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17LabelledStatement19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17LabelledStatement19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::LabelledStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-labelledstatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::LabelledStatement::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17LabelledStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17LabelledStatement18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.SET
  def _setLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::LabelledStatement::label'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('label', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::LabelledStatement::label
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17LabelledStatement5label', value,
    )

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Statement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Statement *
    QQmlJS::AST::LabelledStatement::statement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Statement, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Statement, NoneType)
    #  writes the data member Statement *
    #      QQmlJS::AST::LabelledStatement::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17LabelledStatement9statement',
        self._addressOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::LabelledStatement::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::LabelledStatement::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17LabelledStatement15identifierToken',
        self._valueOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::LabelledStatement::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::LabelledStatement::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17LabelledStatement10colonToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], str, QQmlJS.AST.Statement)
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType)
  @overload(NoneType, str, QQmlJS.AST.Statement)
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      l: str,
      stmt: Optional[QQmlJS.AST.Statement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::LabelledStatement::LabelledStatement(QStringView l,
    Statement *stmt)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-labelledstatement.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : str
      Passed on as it is: a QString is made of it for the call.

    stmt : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::LabelledStatement::LabelledStatement(QStringView l,
    #      Statement *stmt)
    self._noteCreation(LabelledStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17LabelledStatementC1E11QStringViewPNS0_9State'
        'mentE',
        self._addressOf(pool), l, self._addressOf(stmt),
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
    Calls Qt's 'void QQmlJS::AST::LabelledStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-labelledstatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::LabelledStatement::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17LabelledStatement7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17LabelledStatement7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
