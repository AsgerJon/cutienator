"""
QQmlJS::AST::UiObjectBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiObjectBinding to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class UiObjectBinding(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiObjectBinding: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiObjectBinding.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiObjectBinding is built on Qt's QQmlJS::AST::UiObjectMember,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiObjectBinding that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiObjectBinding that
  Python can read are attributes, 5 in all: 'qualifiedId',
  'qualifiedTypeNameId', 'initializer', 'colonToken', 'hasOnToken'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiObjectBinding is created at the first use, not by
    'QQmlJS::AST::UiObjectBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiObjectBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiObjectBinding'

  #  A C++ QQmlJS::AST::UiObjectBinding Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiObjectBinding'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiObjectBinding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  qualifiedId = Field()
  qualifiedTypeNameId = Field()
  initializer = Field()
  colonToken = Field()
  hasOnToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qualifiedId.GET
  def _getQualifiedId(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiObjectBinding::qualifiedId'.
    """
    #  reads the data member UiQualifiedId *
    #      QQmlJS::AST::UiObjectBinding::qualifiedId
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiObjectBinding11qualifiedId',
    )
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @qualifiedTypeNameId.GET
  def _getQualifiedTypeNameId(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId'.
    """
    #  reads the data member UiQualifiedId *
    #      QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiObjectBinding19qualifiedTypeNameId',
    )
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @initializer.GET
  def _getInitializer(self) -> Optional[QQmlJS.AST.UiObjectInitializer]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectInitializer *
    QQmlJS::AST::UiObjectBinding::initializer'.
    """
    #  reads the data member UiObjectInitializer *
    #      QQmlJS::AST::UiObjectBinding::initializer
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiObjectBinding11initializer',
    )
    return QQmlJS.AST.UiObjectInitializer._cuteAt(address)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectBinding::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiObjectBinding. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiObjectBinding::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiObjectBinding10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @hasOnToken.GET
  def _getHasOnToken(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJS::AST::UiObjectBinding::hasOnToken'.
    """
    #  reads the data member bool QQmlJS::AST::UiObjectBinding::hasOnToken
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiObjectBinding10hasOnToken',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectBinding::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectbinding.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectBinding::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiObjectBinding19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiObjectBinding19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectBinding::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectbinding.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectBinding::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiObjectBinding18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiObjectBinding18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qualifiedId.SET
  def _setQualifiedId(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiObjectBinding::qualifiedId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'qualifiedId', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId *
    #      QQmlJS::AST::UiObjectBinding::qualifiedId
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiObjectBinding11qualifiedId',
        self._addressOf(value),
    )

  @qualifiedTypeNameId.SET
  def _setQualifiedTypeNameId(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'qualifiedTypeNameId', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId *
    #      QQmlJS::AST::UiObjectBinding::qualifiedTypeNameId
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiObjectBinding19qualifiedTypeNameId',
        self._addressOf(value),
    )

  @initializer.SET
  def _setInitializer(self, value: QQmlJS.AST.UiObjectInitializer) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectInitializer *
    QQmlJS::AST::UiObjectBinding::initializer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectInitializer, NoneType)):
      raise TypeException(
          'initializer', value, QQmlJS.AST.UiObjectInitializer, NoneType)
    #  writes the data member UiObjectInitializer *
    #      QQmlJS::AST::UiObjectBinding::initializer
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiObjectBinding11initializer',
        self._addressOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectBinding::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiObjectBinding::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiObjectBinding10colonToken',
        self._valueOf(value),
    )

  @hasOnToken.SET
  def _setHasOnToken(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJS::AST::UiObjectBinding::hasOnToken'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasOnToken', value, bool)
    #  writes the data member bool QQmlJS::AST::UiObjectBinding::hasOnToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiObjectBinding10hasOnToken', value,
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

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], NoneType, NoneType)
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], NoneType)
  @overload(
      NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.UiObjectInitializer'],
  )
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      qualifiedId: Optional[QQmlJS.AST.UiQualifiedId],
      qualifiedTypeNameId: Optional[QQmlJS.AST.UiQualifiedId],
      initializer: Optional[QQmlJS.AST.UiObjectInitializer],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiObjectBinding::UiObjectBinding(UiQualifiedId
    *qualifiedId, UiQualifiedId *qualifiedTypeNameId, UiObjectInitializer
    *initializer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectbinding.html#UiObjectBinding

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qualifiedId : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qualifiedTypeNameId : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    initializer : Optional[QQmlJS.AST.UiObjectInitializer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiObjectBinding::UiObjectBinding(UiQualifiedId
    #      *qualifiedId, UiQualifiedId *qualifiedTypeNameId,
    #      UiObjectInitializer *initializer)
    self._noteCreation(UiObjectBinding, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15UiObjectBindingC1EPNS0_13UiQualifiedIdES3_PN'
        'S0_19UiObjectInitializerE',
        self._addressOf(pool), self._addressOf(qualifiedId),
        self._addressOf(qualifiedTypeNameId), self._addressOf(initializer),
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
    Calls Qt's 'void QQmlJS::AST::UiObjectBinding::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectbinding.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiObjectBinding::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15UiObjectBinding7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15UiObjectBinding7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
