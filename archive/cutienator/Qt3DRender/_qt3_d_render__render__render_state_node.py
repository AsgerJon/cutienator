"""
Qt3DRender::Render::RenderStateNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderstatenode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderStateNode to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderStateNode(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderStateNode: a plain Python
  object standing in front of one C++ Qt3DRender::Render::RenderStateNode.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::RenderStateNode is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderStateNode that has a
  ritual and that Python can call so far, 4 names in all: 'syncFromFrontEnd',
  'type', 'impl', 'cleanup'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::Render::RenderStateNode
  that Python can read are attributes, 1 in all: 'm_impl'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::RenderStateNode::~RenderStateNode()': the
    destructor: Python never removes a C++
    Qt3DRender::Render::RenderStateNode.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderStateNode is created at the first use,
    not by 'Qt3DRender::Render::RenderStateNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderStateNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderStateNode'

  #  A C++ Qt3DRender::Render::RenderStateNode Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_RenderStateNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderStateNode, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_impl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_impl.GET
  def _getM_impl(self) -> Qt3DRender.Render.StateVariant:
    """
    Reads Qt's data member 'Qt3DRender::Render::StateVariant
    Qt3DRender::Render::RenderStateNode::m_impl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderStateNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member StateVariant
    #      Qt3DRender::Render::RenderStateNode::m_impl
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15RenderStateNode6m_impl',
    )
    return Qt3DRender.Render.StateVariant._cuteInside(address, self)

  def type(self) -> Qt3DRender.Render.StateMask:
    """
    Calls Qt's 'StateMask Qt3DRender::Render::RenderStateNode::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderstatenode.html#type

    Returns
    -------

    Qt3DRender.Render.StateMask
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.Render.StateMask(number)' gives.
    """
    #  StateMask Qt3DRender::Render::RenderStateNode::type() const
    return Qt3DRender.Render.StateMask(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15RenderStateNode4typeEv',
    ))

  def impl(self) -> Qt3DRender.Render.StateVariant:
    """
    Calls Qt's 'StateVariant Qt3DRender::Render::RenderStateNode::impl()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderstatenode.html#impl

    Returns
    -------

    Qt3DRender.Render.StateVariant
      A new cute Qt3DRender::Render::StateVariant around the copy Qt gave
      back. Python owns it.
    """
    #  StateVariant Qt3DRender::Render::RenderStateNode::impl() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15RenderStateNode4implEv',
    )
    return Qt3DRender.Render.StateVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_impl.SET
  def _setM_impl(self, value: Qt3DRender.Render.StateVariant) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::StateVariant
    Qt3DRender::Render::RenderStateNode::m_impl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.StateVariant):
      raise TypeException('m_impl', value, Qt3DRender.Render.StateVariant)
    #  writes the data member StateVariant
    #      Qt3DRender::Render::RenderStateNode::m_impl
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15RenderStateNode6m_impl',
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
    'Qt3DRender::Render::RenderStateNode::RenderStateNode()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderstatenode.html
    """
    #  Qt3DRender::Render::RenderStateNode::RenderStateNode()
    self._noteCreation(RenderStateNode, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render15RenderStateNodeC1Ev',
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
    Calls Qt's 'void
    Qt3DRender::Render::RenderStateNode::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderstatenode.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderStateNode::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render15RenderStateNode16syncFromFrontEndEPK'
        'N8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render15RenderStateNode16syncFromFront'
          'EndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RenderStateNode::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderstatenode.html#cleanup
    """
    #  void Qt3DRender::Render::RenderStateNode::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15RenderStateNode7cleanupEv',
    )
