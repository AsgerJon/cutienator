"""
InfiniteGridPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means InfiniteGridPass to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class InfiniteGridPass(QSSGRenderPass):
  """
  The cute side of Qt's InfiniteGridPass: a plain Python object standing in
  front of one C++ InfiniteGridPass.

  It is built on the cute 'QSSGRenderPass', as Qt's InfiniteGridPass is built
  on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a InfiniteGridPass around as a copy, so every C++
  InfiniteGridPass behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's InfiniteGridPass that has a ritual and that Python
  can call so far, 3 names in all: 'renderPrep', 'passType', 'resetForFrame'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's InfiniteGridPass that Python
  can read are attributes, 3 in all: 'gridShader', 'ps', 'layer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'InfiniteGridPass::~InfiniteGridPass()': the destructor: Python
    removes its C++ InfiniteGridPass by it, and has no other use for it.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    InfiniteGridPass::gridShader': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'InfiniteGridPass; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ InfiniteGridPass is created at the first use, not by
    'InfiniteGridPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a InfiniteGridPass back gives a copy the ritual made
    for Python, in a new cute InfiniteGridPass.
  - Each name of Qt's InfiniteGridPass that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'InfiniteGridPass'

  #  Qt's '~InfiniteGridPass()'. Naming it makes this a value class: Python
  #  owns every C++ InfiniteGridPass behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16InfiniteGridPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's InfiniteGridPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  gridShader = Field()
  ps = Field()
  layer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gridShader.GET
  def _getGridShader(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    InfiniteGridPass::gridShader'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      InfiniteGridPass::gridShader
    address = self.uglySide.call('ritual_get_16InfiniteGridPass10gridShader')
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'InfiniteGridPass__ssp_QSSGRhiShaderPipeline')

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    InfiniteGridPass::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this InfiniteGridPass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      InfiniteGridPass::ps
    address = self.uglySide.call('ritual_get_16InfiniteGridPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @layer.GET
  def _getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer * InfiniteGridPass::layer'.
    """
    #  reads the data member QSSGRenderLayer * InfiniteGridPass::layer
    address = self.uglySide.call('ritual_get_16InfiniteGridPass5layer')
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type InfiniteGridPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/infinitegridpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type InfiniteGridPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK16InfiniteGridPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    InfiniteGridPass::ps'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      InfiniteGridPass::ps
    self.uglySide.call(
        'ritual_set_16InfiniteGridPass2ps', self._valueOf(value),
    )

  @layer.SET
  def _setLayer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer * InfiniteGridPass::layer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('layer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer * InfiniteGridPass::layer
    self.uglySide.call(
        'ritual_set_16InfiniteGridPass5layer', self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'InfiniteGridPass::InfiniteGridPass()': leans on
      'InfiniteGridPass::renderPass(QSSGRenderer&)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'InfiniteGridPass::InfiniteGridPass(const InfiniteGridPass
      &other)': leans on 'InfiniteGridPass::renderPass(QSSGRenderer&)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    """
    raise NotImplementedError(
        "'InfiniteGridPass.__init__' has no cute function yet. Qt's "
        "'InfiniteGridPass::InfiniteGridPass()': leans on "
        "'InfiniteGridPass::renderPass(QSSGRenderer&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'InfiniteGridPass::InfiniteGridPass(const "
        "InfiniteGridPass &other)': leans on "
        "'InfiniteGridPass::renderPass(QSSGRenderer&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void InfiniteGridPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/infinitegridpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void InfiniteGridPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN16InfiniteGridPass10renderPrepER12QSSGRendererR19QSSGLaye'
        'rRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void InfiniteGridPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/infinitegridpass.html#resetForFrame
    """
    #  void InfiniteGridPass::resetForFrame()
    self.uglySide.call('ritual_ZN16InfiniteGridPass13resetForFrameEv')
