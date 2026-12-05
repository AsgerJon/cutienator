"""
Qt3DRender::Render::SortPolicy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/sortpolicy_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::SortPolicy to be private: it declares the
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SortPolicy(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::SortPolicy: a plain Python object
  standing in front of one C++ Qt3DRender::Render::SortPolicy.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::SortPolicy is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::SortPolicy that has a ritual and
  that Python can call so far, 2 names in all: 'syncFromFrontEnd',
  'sortTypes'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::Render::SortPolicy that Python can read are
  attributes, 1 in all: 'm_sortTypes'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::SortPolicy is created at the first use, not
    by 'Qt3DRender::Render::SortPolicy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::SortPolicy.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::SortPolicy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::SortPolicy, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sortTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sortTypes.GET
  def _getM_sortTypes(self) -> QList[Qt3DRender.QSortPolicy.SortType]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QSortPolicy::SortType>
    Qt3DRender::Render::SortPolicy::m_sortTypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::SortPolicy. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DRender::QSortPolicy::SortType>
    #      Qt3DRender::Render::SortPolicy::m_sortTypes
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10SortPolicy11m_sortTypes',
    )
    return QList[Qt3DRender.QSortPolicy.SortType]._cuteInside(address, self)

  def sortTypes(self) -> QList[Qt3DRender.QSortPolicy.SortType]:
    """
    Calls Qt's 'QList<Qt3DRender::QSortPolicy::SortType>
    Qt3DRender::Render::SortPolicy::sortTypes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-sortpolicy.html#sortTypes

    Returns
    -------

    QList[Qt3DRender.QSortPolicy.SortType]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DRender::QSortPolicy::SortType>
    #      Qt3DRender::Render::SortPolicy::sortTypes() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10SortPolicy9sortTypesEv',
    )
    return QList[Qt3DRender.QSortPolicy.SortType]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sortTypes.SET
  def _setM_sortTypes(
      self,
      value: QList[Qt3DRender.QSortPolicy.SortType],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QSortPolicy::SortType>
    Qt3DRender::Render::SortPolicy::m_sortTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QSortPolicy.SortType](value)
    if not isinstance(value, QList[Qt3DRender.QSortPolicy.SortType]):
      raise TypeException(
          'm_sortTypes', value, QList[Qt3DRender.QSortPolicy.SortType])
    #  writes the data member QList<Qt3DRender::QSortPolicy::SortType>
    #      Qt3DRender::Render::SortPolicy::m_sortTypes
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10SortPolicy11m_sortTypes',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SortPolicy::SortPolicy()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-sortpolicy.html#SortPolicy
    """
    #  Qt3DRender::Render::SortPolicy::SortPolicy()
    self._noteCreation(SortPolicy, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10SortPolicyC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SortPolicy::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-sortpolicy.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::SortPolicy::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render10SortPolicy16syncFromFrontEndEPKN8Qt3'
        'DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render10SortPolicy16syncFromFrontEndEP'
          'KN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
