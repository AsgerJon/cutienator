"""
MotionVectorMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means MotionVectorMapPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MotionVectorMapPass(QSSGRenderPass):
  """
  The cute side of Qt's MotionVectorMapPass: a plain Python object standing
  in front of one C++ MotionVectorMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's MotionVectorMapPass is
  built on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a MotionVectorMapPass around as a copy, so every C++
  MotionVectorMapPass behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's MotionVectorMapPass that has a ritual and that
  Python can call so far, 2 names in all: 'passType', 'resetForFrame'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's MotionVectorMapPass that Python
  can read are attributes, 5 in all: 'rhiMotionVectorTexture', 'camera',
  'ps', 'enabled', 'motionVectorMapManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'MotionVectorMapPass::~MotionVectorMapPass()': the destructor:
    Python removes its C++ MotionVectorMapPass by it, and has no other use
    for it.
  - Qt's 'writes the data member QSSGRenderMotionVectorMapPtr
    MotionVectorMapPass::motionVectorMapManager': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 3 leans on 'QSSGRhiHelpers; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ MotionVectorMapPass is created at the first use, not by
    'MotionVectorMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a MotionVectorMapPass back gives a copy the ritual made
    for Python, in a new cute MotionVectorMapPass.
  - Each name of Qt's MotionVectorMapPass that has no cute function yet,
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
  __qt_class__ = 'MotionVectorMapPass'

  #  Qt's '~MotionVectorMapPass()'. Naming it makes this a value class:
  #  Python owns every C++ MotionVectorMapPass behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19MotionVectorMapPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's MotionVectorMapPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rhiMotionVectorTexture = Field()
  camera = Field()
  ps = Field()
  enabled = Field()
  motionVectorMapManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiMotionVectorTexture.GET
  def _getRhiMotionVectorTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    MotionVectorMapPass::rhiMotionVectorTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      MotionVectorMapPass::rhiMotionVectorTexture
    address = self.uglySide.call(
        'ritual_get_19MotionVectorMapPass22rhiMotionVectorTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @camera.GET
  def _getCamera(self) -> Optional[QSSGRenderCamera]:
    """
    Reads Qt's data member 'QSSGRenderCamera * MotionVectorMapPass::camera'.
    """
    #  reads the data member QSSGRenderCamera * MotionVectorMapPass::camera
    address = self.uglySide.call('ritual_get_19MotionVectorMapPass6camera')
    from . import QSSGRenderCamera
    return QSSGRenderCamera._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    MotionVectorMapPass::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this MotionVectorMapPass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      MotionVectorMapPass::ps
    address = self.uglySide.call('ritual_get_19MotionVectorMapPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool MotionVectorMapPass::enabled'.
    """
    #  reads the data member bool MotionVectorMapPass::enabled
    return self.uglySide.call('ritual_get_19MotionVectorMapPass7enabled')

  @motionVectorMapManager.GET
  def _getMotionVectorMapManager(
      self,
  ) -> Optional[QSSGRenderMotionVectorMap]:
    """
    Reads Qt's data member 'QSSGRenderMotionVectorMapPtr
    MotionVectorMapPass::motionVectorMapManager'.
    """
    #  reads the data member QSSGRenderMotionVectorMapPtr
    #      MotionVectorMapPass::motionVectorMapManager
    address = self.uglySide.call(
        'ritual_get_19MotionVectorMapPass22motionVectorMapManager',
    )
    from . import QSSGRenderMotionVectorMap
    return QSSGRenderMotionVectorMap._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'MotionVectorMapPass__ssp_QSSGRenderMotionVectorMap')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type MotionVectorMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/motionvectormappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type MotionVectorMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK19MotionVectorMapPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiMotionVectorTexture.SET
  def _setRhiMotionVectorTexture(
      self,
      value: QSSGRhiRenderableTexture,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    MotionVectorMapPass::rhiMotionVectorTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiMotionVectorTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      MotionVectorMapPass::rhiMotionVectorTexture
    self.uglySide.call(
        'ritual_set_19MotionVectorMapPass22rhiMotionVectorTexture',
        self._addressOf(value),
    )

  @camera.SET
  def _setCamera(self, value: QSSGRenderCamera) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera * MotionVectorMapPass::camera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderCamera
    if not isinstance(value, (QSSGRenderCamera, NoneType)):
      raise TypeException('camera', value, QSSGRenderCamera, NoneType)
    #  writes the data member QSSGRenderCamera * MotionVectorMapPass::camera
    self.uglySide.call(
        'ritual_set_19MotionVectorMapPass6camera', self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    MotionVectorMapPass::ps'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      MotionVectorMapPass::ps
    self.uglySide.call(
        'ritual_set_19MotionVectorMapPass2ps', self._valueOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool MotionVectorMapPass::enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool MotionVectorMapPass::enabled
    self.uglySide.call('ritual_set_19MotionVectorMapPass7enabled', value)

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
    - Qt's 'MotionVectorMapPass::MotionVectorMapPass()': leans on
      'QSSGRhiHelpers::bakeVertexInputLocations(
      QSSGRhiGraphicsPipelineState::InputAssemblerState*,
      QSSGRhiShaderPipeline const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'MotionVectorMapPass::MotionVectorMapPass(const
      MotionVectorMapPass &other)': leans on
      'QSSGRhiHelpers::bakeVertexInputLocations(
      QSSGRhiGraphicsPipelineState::InputAssemblerState*,
      QSSGRhiShaderPipeline const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'MotionVectorMapPass.__init__' has no cute function yet. Qt's "
        "'MotionVectorMapPass::MotionVectorMapPass()': leans on "
        "'QSSGRhiHelpers::bakeVertexInputLocations(QSSGRhiGraphicsPipelineSt"
        "ate::InputAssemblerState*, QSSGRhiShaderPipeline const&, int)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'MotionVectorMapPass::MotionVectorMapPass(const "
        "MotionVectorMapPass &other)': leans on "
        "'QSSGRhiHelpers::bakeVertexInputLocations(QSSGRhiGraphicsPipelineSt"
        "ate::InputAssemblerState*, QSSGRhiShaderPipeline const&, int)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void MotionVectorMapPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/motionvectormappass.html#resetForFrame
    """
    #  void MotionVectorMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN19MotionVectorMapPass13resetForFrameEv')
