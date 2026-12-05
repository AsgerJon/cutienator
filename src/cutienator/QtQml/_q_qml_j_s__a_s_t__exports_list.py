"""
QQmlJS::AST::ExportsList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ExportsList to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExportsList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ExportsList: a plain Python object
  standing in front of one C++ QQmlJS::AST::ExportsList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ExportsList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ExportsList that has a ritual and that
  Python can call so far, 4 names in all: 'finish', 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQmlJS::AST::ExportsList
  that Python can read are attributes, 2 in all: 'exportSpecifier', 'next';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ExportsList is created at the first use, not by
    'QQmlJS::AST::ExportsList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ExportsList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ExportsList'

  #  A C++ QQmlJS::AST::ExportsList Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ExportsList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ExportsList, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  exportSpecifier = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportSpecifier.GET
  def _getExportSpecifier(self) -> Optional[QQmlJS.AST.ExportSpecifier]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExportSpecifier *
    QQmlJS::AST::ExportsList::exportSpecifier'.
    """
    #  reads the data member ExportSpecifier *
    #      QQmlJS::AST::ExportsList::exportSpecifier
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11ExportsList15exportSpecifier',
    )
    return QQmlJS.AST.ExportSpecifier._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[ExportsList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExportsList *
    QQmlJS::AST::ExportsList::next'.
    """
    #  reads the data member ExportsList * QQmlJS::AST::ExportsList::next
    address = self.uglySide.call('ritual_get_6QQmlJS3AST11ExportsList4next')
    return ExportsList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ExportsList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportsList::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11ExportsList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST11ExportsList19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::ExportsList::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportsList::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11ExportsList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST11ExportsList18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportSpecifier.SET
  def _setExportSpecifier(self, value: QQmlJS.AST.ExportSpecifier) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExportSpecifier *
    QQmlJS::AST::ExportsList::exportSpecifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExportSpecifier, NoneType)):
      raise TypeException(
          'exportSpecifier', value, QQmlJS.AST.ExportSpecifier, NoneType)
    #  writes the data member ExportSpecifier *
    #      QQmlJS::AST::ExportsList::exportSpecifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11ExportsList15exportSpecifier',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: ExportsList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExportsList *
    QQmlJS::AST::ExportsList::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (ExportsList, NoneType)):
      raise TypeException('next', value, ExportsList, NoneType)
    #  writes the data member ExportsList * QQmlJS::AST::ExportsList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11ExportsList4next', self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExportSpecifier'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.ExportSpecifier'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      exportSpecifier: Optional[QQmlJS.AST.ExportSpecifier],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportsList::ExportsList(ExportSpecifier
    *exportSpecifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#ExportsList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exportSpecifier : Optional[QQmlJS.AST.ExportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportsList::ExportsList(ExportSpecifier
    #      *exportSpecifier)
    self._noteCreation(ExportsList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11ExportsListC1EPNS0_15ExportSpecifierE',
        self._addressOf(pool), self._addressOf(exportSpecifier),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.ExportSpecifier'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType,
      WAIT['QQmlJS.AST.ExportSpecifier'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.ExportSpecifier'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ExportSpecifier'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[ExportsList],
      exportSpecifier: Optional[QQmlJS.AST.ExportSpecifier],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportsList::ExportsList(ExportsList *previous,
    ExportSpecifier *exportSpecifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#ExportsList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[ExportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exportSpecifier : Optional[QQmlJS.AST.ExportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportsList::ExportsList(ExportsList *previous,
    #      ExportSpecifier *exportSpecifier)
    self._noteCreation(ExportsList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11ExportsListC1EPS1_PNS0_15ExportSpecifierE',
        self._addressOf(pool), self._addressOf(previous),
        self._addressOf(exportSpecifier),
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

  def finish(self) -> Optional[ExportsList]:
    """
    Calls Qt's 'ExportsList *QQmlJS::AST::ExportsList::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#finish

    Returns
    -------

    Optional[ExportsList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExportsList *QQmlJS::AST::ExportsList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST11ExportsList6finishEv',
    )
    return ExportsList._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::ExportsList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportslist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ExportsList::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST11ExportsList7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST11ExportsList7accept0EPNS0_11BaseVisitor'
          'E')
    self.uglySide.call(ritual, self._addressOf(visitor))
