"""
QQmlJS::AST::UiObjectMember binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiObjectMember to be private: it declares the class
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


class UiObjectMember(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiObjectMember: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiObjectMember.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiObjectMember is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiObjectMember that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'uiObjectMemberCast'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QQmlJS::AST::UiObjectMember
  that Python can read are attributes, 1 in all: 'annotations'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiObjectMember is created at the first use, not by
    'QQmlJS::AST::UiObjectMember(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiObjectMember.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiObjectMember'

  #  What C++ makes a QQmlJS::AST::UiObjectMember of, unasked, where a
  #  QQmlJS::AST::UiObjectMember is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::UiObjectMember is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::UiObjectMember Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiObjectMember'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiObjectMember, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  annotations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @annotations.GET
  def _getAnnotations(self) -> Optional[QQmlJS.AST.UiAnnotationList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiAnnotationList *
    QQmlJS::AST::UiObjectMember::annotations'.
    """
    #  reads the data member UiAnnotationList *
    #      QQmlJS::AST::UiObjectMember::annotations
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiObjectMember11annotations',
    )
    return QQmlJS.AST.UiAnnotationList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectMember::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmember.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectMember::firstSourceLocation()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiObjectMember19firstSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectMember::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmember.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectMember::lastSourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14UiObjectMember18lastSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @annotations.SET
  def _setAnnotations(self, value: QQmlJS.AST.UiAnnotationList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiAnnotationList *
    QQmlJS::AST::UiObjectMember::annotations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiAnnotationList, NoneType)):
      raise TypeException(
          'annotations', value, QQmlJS.AST.UiAnnotationList, NoneType)
    #  writes the data member UiAnnotationList *
    #      QQmlJS::AST::UiObjectMember::annotations
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiObjectMember11annotations',
        self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiObjectMember::UiObjectMember()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmember.html#UiObjectMember

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiObjectMember::UiObjectMember()
    self._noteCreation(UiObjectMember, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST14UiObjectMemberC1Ev',
        self._addressOf(pool),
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

  def uiObjectMemberCast(self) -> Optional[UiObjectMember]:
    """
    Calls Qt's 'UiObjectMember
    *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmember.html#uiObjectMemberCast

    Returns
    -------

    Optional[UiObjectMember]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiObjectMember *QQmlJS::AST::UiObjectMember::uiObjectMemberCast()
    ritual = 'ritual_ZN6QQmlJS3AST14UiObjectMember18uiObjectMemberCastEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14UiObjectMember18uiObjectMemberCastEv')
    address = self.uglySide.call(ritual)
    return UiObjectMember._cuteAt(address)
