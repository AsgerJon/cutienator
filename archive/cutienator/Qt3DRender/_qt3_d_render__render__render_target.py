"""
Qt3DRender::Render::RenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/rendertarget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::RenderTarget to be private: it declares the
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderTarget(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderTarget: a plain Python
  object standing in front of one C++ Qt3DRender::Render::RenderTarget.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::RenderTarget is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderTarget that has a ritual
  and that Python can call so far, 5 names in all: 'cleanup',
  'renderOutputs', 'isDirty', 'unsetDirty', 'syncFromFrontEnd'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::RenderTarget that Python can read are attributes, 2 in
  all: 'm_renderOutputs', 'm_dirty'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderTarget is created at the first use, not
    by 'Qt3DRender::Render::RenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderTarget.
  - Each name of Qt's Qt3DRender::Render::RenderTarget that has no cute
    function yet, 'appendRenderOutput', 'removeRenderOutput', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderTarget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderTarget, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderOutputs = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderOutputs.GET
  def _getM_renderOutputs(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderTarget::m_renderOutputs' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::RenderTarget. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderTarget::m_renderOutputs
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12RenderTarget15m_renderOutputs',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Render::RenderTarget::m_dirty'.
    """
    #  reads the data member bool Qt3DRender::Render::RenderTarget::m_dirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12RenderTarget7m_dirty',
    )

  def renderOutputs(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderTarget::renderOutputs() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html#renderOutputs

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderTarget::renderOutputs() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12RenderTarget13renderOutputsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::RenderTarget::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html#isDirty
    """
    #  bool Qt3DRender::Render::RenderTarget::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12RenderTarget7isDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderOutputs.SET
  def _setM_renderOutputs(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderTarget::m_renderOutputs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_renderOutputs', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderTarget::m_renderOutputs
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12RenderTarget15m_renderOutputs',
        self._valueOf(value),
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Render::RenderTarget::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DRender::Render::RenderTarget::m_dirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12RenderTarget7m_dirty', value,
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
    'Qt3DRender::Render::RenderTarget::RenderTarget()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html#RenderTarget
    """
    #  Qt3DRender::Render::RenderTarget::RenderTarget()
    self._noteCreation(RenderTarget, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12RenderTargetC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RenderTarget::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html#cleanup
    """
    #  void Qt3DRender::Render::RenderTarget::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12RenderTarget7cleanupEv',
    )

  def unsetDirty(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RenderTarget::unsetDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html#unsetDirty
    """
    #  void Qt3DRender::Render::RenderTarget::unsetDirty()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12RenderTarget10unsetDirtyEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RenderTarget::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendertarget.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderTarget::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render12RenderTarget16syncFromFrontEndEPKN8Q'
        't3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render12RenderTarget16syncFromFrontEnd'
          'EPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @staticmethod
  def appendRenderOutput(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DRender::Render::RenderTarget::appendRenderOutput(Qt3DCore::QNodeId
    outputId)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.RenderTarget.appendRenderOutput' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::Render::RenderTarget::appendRenderOutput(Qt3DCore::QNod"
        "eId outputId)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def removeRenderOutput(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DRender::Render::RenderTarget::removeRenderOutput(Qt3DCore::QNodeId
    outputId)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.RenderTarget.removeRenderOutput' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::Render::RenderTarget::removeRenderOutput(Qt3DCore::QNod"
        "eId outputId)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
