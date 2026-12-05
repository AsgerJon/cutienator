"""
QQmlJS::AST::UiImport binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiImport to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class UiImport(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiImport: a plain Python object standing
  in front of one C++ QQmlJS::AST::UiImport.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's QQmlJS::AST::UiImport
  is built on Qt's QQmlJS::AST::Node, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiImport that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiImport that Python can
  read are attributes, 9 in all: 'fileName', 'importUri', 'importId',
  'importToken', 'fileNameToken', 'asToken', 'importIdToken',
  'semicolonToken', 'version'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiImport is created at the first use, not by
    'QQmlJS::AST::UiImport(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiImport.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiImport'

  #  A C++ QQmlJS::AST::UiImport Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiImport'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiImport, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileName = Field()
  importUri = Field()
  importId = Field()
  importToken = Field()
  fileNameToken = Field()
  asToken = Field()
  importIdToken = Field()
  semicolonToken = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::UiImport::fileName'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiImport::fileName
    return self.uglySide.call('ritual_get_6QQmlJS3AST8UiImport8fileName')

  @importUri.GET
  def _getImportUri(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiImport::importUri'.
    """
    #  reads the data member UiQualifiedId * QQmlJS::AST::UiImport::importUri
    address = self.uglySide.call('ritual_get_6QQmlJS3AST8UiImport9importUri')
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @importId.GET
  def _getImportId(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::UiImport::importId'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiImport::importId
    return self.uglySide.call('ritual_get_6QQmlJS3AST8UiImport8importId')

  @importToken.GET
  def _getImportToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::importToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::UiImport. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiImport::importToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST8UiImport11importToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @fileNameToken.GET
  def _getFileNameToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::fileNameToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::UiImport. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiImport::fileNameToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST8UiImport13fileNameToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @asToken.GET
  def _getAsToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::asToken' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::UiImport. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::AST::UiImport::asToken
    address = self.uglySide.call('ritual_get_6QQmlJS3AST8UiImport7asToken')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @importIdToken.GET
  def _getImportIdToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::importIdToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::UiImport. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiImport::importIdToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST8UiImport13importIdToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @semicolonToken.GET
  def _getSemicolonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::semicolonToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::UiImport. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiImport::semicolonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST8UiImport14semicolonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @version.GET
  def _getVersion(self) -> Optional[QQmlJS.AST.UiVersionSpecifier]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiVersionSpecifier *
    QQmlJS::AST::UiImport::version'.
    """
    #  reads the data member UiVersionSpecifier *
    #      QQmlJS::AST::UiImport::version
    address = self.uglySide.call('ritual_get_6QQmlJS3AST8UiImport7version')
    return QQmlJS.AST.UiVersionSpecifier._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiImport::firstSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiimport.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiImport::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST8UiImport19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST8UiImport19firstSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::UiImport::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiimport.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiImport::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST8UiImport18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST8UiImport18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QQmlJS::AST::UiImport::fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QStringView QQmlJS::AST::UiImport::fileName
    self.uglySide.call('ritual_set_6QQmlJS3AST8UiImport8fileName', value)

  @importUri.SET
  def _setImportUri(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiImport::importUri'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'importUri', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId *
    #      QQmlJS::AST::UiImport::importUri
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport9importUri', self._addressOf(value),
    )

  @importId.SET
  def _setImportId(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QQmlJS::AST::UiImport::importId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('importId', value, str)
    #  writes the data member QStringView QQmlJS::AST::UiImport::importId
    self.uglySide.call('ritual_set_6QQmlJS3AST8UiImport8importId', value)

  @importToken.SET
  def _setImportToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::importToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('importToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiImport::importToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport11importToken', self._valueOf(value),
    )

  @fileNameToken.SET
  def _setFileNameToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::fileNameToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('fileNameToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiImport::fileNameToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport13fileNameToken',
        self._valueOf(value),
    )

  @asToken.SET
  def _setAsToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::asToken'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('asToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation QQmlJS::AST::UiImport::asToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport7asToken', self._valueOf(value),
    )

  @importIdToken.SET
  def _setImportIdToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::importIdToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('importIdToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiImport::importIdToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport13importIdToken',
        self._valueOf(value),
    )

  @semicolonToken.SET
  def _setSemicolonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiImport::semicolonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('semicolonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiImport::semicolonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport14semicolonToken',
        self._valueOf(value),
    )

  @version.SET
  def _setVersion(self, value: QQmlJS.AST.UiVersionSpecifier) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiVersionSpecifier *
    QQmlJS::AST::UiImport::version'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiVersionSpecifier, NoneType)):
      raise TypeException(
          'version', value, QQmlJS.AST.UiVersionSpecifier, NoneType)
    #  writes the data member UiVersionSpecifier *
    #      QQmlJS::AST::UiImport::version
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST8UiImport7version', self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      fileName: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiImport::UiImport(QStringView fileName)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-uiimport.html#UiImport

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiImport::UiImport(QStringView fileName)
    self._noteCreation(UiImport, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST8UiImportC1E11QStringView',
        self._addressOf(pool), fileName,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      uri: Optional[QQmlJS.AST.UiQualifiedId],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiImport::UiImport(UiQualifiedId *uri)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-uiimport.html#UiImport

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiImport::UiImport(UiQualifiedId *uri)
    self._noteCreation(UiImport, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST8UiImportC1EPNS0_13UiQualifiedIdE',
        self._addressOf(pool), self._addressOf(uri),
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
    Calls Qt's 'void QQmlJS::AST::UiImport::accept0(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-uiimport.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiImport::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST8UiImport7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST8UiImport7accept0EPNS0_11BaseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
