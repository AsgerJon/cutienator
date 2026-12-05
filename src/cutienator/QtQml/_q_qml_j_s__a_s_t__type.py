"""
QQmlJS::AST::Type binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::Type to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Type(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::Type: a plain Python object standing in
  front of one C++ QQmlJS::AST::Type.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's QQmlJS::AST::Type is
  built on Qt's QQmlJS::AST::Node, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::Type that has a ritual and that Python
  can call so far, 4 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation', 'toString'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::Type that Python can read
  are attributes, 4 in all: 'typeId', 'typeArgument', 'lAngleBracketToken',
  'rAngleBracketToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::Type is created at the first use, not by
    'QQmlJS::AST::Type(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::Type.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::Type'

  #  A C++ QQmlJS::AST::Type Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_Type'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::Type, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  typeId = Field()
  typeArgument = Field()
  lAngleBracketToken = Field()
  rAngleBracketToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeId.GET
  def _getTypeId(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::Type::typeId'.
    """
    #  reads the data member UiQualifiedId * QQmlJS::AST::Type::typeId
    address = self.uglySide.call('ritual_get_6QQmlJS3AST4Type6typeId')
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @typeArgument.GET
  def _getTypeArgument(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::Type::typeArgument'.
    """
    #  reads the data member UiQualifiedId * QQmlJS::AST::Type::typeArgument
    address = self.uglySide.call('ritual_get_6QQmlJS3AST4Type12typeArgument')
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @lAngleBracketToken.GET
  def _getLAngleBracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Type::lAngleBracketToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::Type. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::Type::lAngleBracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST4Type18lAngleBracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rAngleBracketToken.GET
  def _getRAngleBracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Type::rAngleBracketToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::Type. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::Type::rAngleBracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST4Type18rAngleBracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::Type::firstSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-type.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::Type::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST4Type19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST4Type19firstSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::Type::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-type.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::Type::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST4Type18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST4Type18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  @overload()
  def toString(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::AST::Type::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-type.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::AST::Type::toString() const
    return self.uglySide.call('ritual_ZNK6QQmlJS3AST4Type8toStringEv')

  @overload(QString)
  @overload(NoneType)
  def toString(self, out: Optional[QString]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::Type::toString(QString *out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-type.html#toString

    Parameters
    ----------

    out : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::Type::toString(QString *out) const
    self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST4Type8toStringEP7QString',
        self._addressOf(out),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeId.SET
  def _setTypeId(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::Type::typeId'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'typeId', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId * QQmlJS::AST::Type::typeId
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST4Type6typeId', self._addressOf(value),
    )

  @typeArgument.SET
  def _setTypeArgument(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::Type::typeArgument'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'typeArgument', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId * QQmlJS::AST::Type::typeArgument
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST4Type12typeArgument', self._addressOf(value),
    )

  @lAngleBracketToken.SET
  def _setLAngleBracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Type::lAngleBracketToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lAngleBracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::Type::lAngleBracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST4Type18lAngleBracketToken',
        self._valueOf(value),
    )

  @rAngleBracketToken.SET
  def _setRAngleBracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Type::rAngleBracketToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rAngleBracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::Type::rAngleBracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST4Type18rAngleBracketToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], THIS,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, THIS)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], THIS)
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], NoneType)
  @overload(NoneType, NoneType, THIS)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      typeId: Optional[QQmlJS.AST.UiQualifiedId],
      typeArgument: Optional[Type] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::Type::Type(UiQualifiedId
    *typeId, Type *typeArgument)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-type.html#Type

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeId : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeArgument : Optional[Type]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::Type::Type(UiQualifiedId *typeId, Type *typeArgument)
    self._noteCreation(Type, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST4TypeC1EPNS0_13UiQualifiedIdEPS1_',
        self._addressOf(pool), self._addressOf(typeId),
        self._addressOf(typeArgument),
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
    Calls Qt's 'void QQmlJS::AST::Type::accept0(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-type.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::Type::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST4Type7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Type7accept0EPNS0_11BaseVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))
