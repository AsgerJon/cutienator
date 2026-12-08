"""
QSSGPipelineStateOverrideCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGPipelineStateOverrideCommand to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QRhiGraphicsPipeline
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGPipelineStateOverrideCommand(QSSGCommand):
  """
  The cute side of Qt's QSSGPipelineStateOverrideCommand: a plain Python
  object standing in front of one C++ QSSGPipelineStateOverrideCommand.

  It is built on the cute 'QSSGCommand', as Qt's
  QSSGPipelineStateOverrideCommand is built on Qt's QSSGCommand, and has
  everything that class has.

  C++ hands a QSSGPipelineStateOverrideCommand around as a copy, so every C++
  QSSGPipelineStateOverrideCommand behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGPipelineStateOverrideCommand that has a ritual
  and that Python can call so far, 1 name in all: 'addDebug'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGPipelineStateOverrideCommand that Python can read are attributes, 21 in
  all: 'm_depthTestEnabled', 'm_depthWriteEnabled', 'm_blendEnabled',
  'm_usesStencilReference', 'm_usesScissor', 'm_depthFunction', 'm_cullMode',
  'm_polygonMode', 'm_stencilOpFrontState', 'm_stencilWriteMask',
  'm_stencilReference', 'm_viewport', 'm_scissor', 'm_targetBlend0',
  'm_targetBlend1', 'm_targetBlend2', 'm_targetBlend3', 'm_targetBlend4',
  'm_targetBlend5', 'm_targetBlend6', 'm_targetBlend7'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSSGPipelineStateOverrideCommand::~QSSGPipelineStateOverrideCommand()':
    the destructor: Python removes its C++ QSSGPipelineStateOverrideCommand
    by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_depthTestEnabled': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_depthWriteEnabled': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_blendEnabled': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_usesStencilReference': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_usesScissor': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::CompareOp>
    QSSGPipelineStateOverrideCommand::m_depthFunction': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::CullMode>
    QSSGPipelineStateOverrideCommand::m_cullMode': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::PolygonMode>
    QSSGPipelineStateOverrideCommand::m_polygonMode': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::StencilOpState>
    QSSGPipelineStateOverrideCommand::m_stencilOpFrontState': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<quint32>
    QSSGPipelineStateOverrideCommand::m_stencilWriteMask': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<quint32>
    QSSGPipelineStateOverrideCommand::m_stencilReference': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QRhiViewport>
    QSSGPipelineStateOverrideCommand::m_viewport': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QRhiScissor>
    QSSGPipelineStateOverrideCommand::m_scissor': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend0': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend1': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend2': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend3': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend4': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend5': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend6': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend7': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGPipelineStateOverrideCommand is created at the first use, not
    by 'QSSGPipelineStateOverrideCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGPipelineStateOverrideCommand back gives a copy
    the ritual made for Python, in a new cute
    QSSGPipelineStateOverrideCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGPipelineStateOverrideCommand'

  #  Qt's '~QSSGPipelineStateOverrideCommand()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGPipelineStateOverrideCommand behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QSSGPipelineStateOverrideCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGPipelineStateOverrideCommand, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_depthTestEnabled = Field()
  m_depthWriteEnabled = Field()
  m_blendEnabled = Field()
  m_usesStencilReference = Field()
  m_usesScissor = Field()
  m_depthFunction = Field()
  m_cullMode = Field()
  m_polygonMode = Field()
  m_stencilOpFrontState = Field()
  m_stencilWriteMask = Field()
  m_stencilReference = Field()
  m_viewport = Field()
  m_scissor = Field()
  m_targetBlend0 = Field()
  m_targetBlend1 = Field()
  m_targetBlend2 = Field()
  m_targetBlend3 = Field()
  m_targetBlend4 = Field()
  m_targetBlend5 = Field()
  m_targetBlend6 = Field()
  m_targetBlend7 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_depthTestEnabled.GET
  def _getM_depthTestEnabled(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_depthTestEnabled'.
    """
    #  reads the data member std::optional<bool>
    #      QSSGPipelineStateOverrideCommand::m_depthTestEnabled
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand18m_depthTestEnabled',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_depthWriteEnabled.GET
  def _getM_depthWriteEnabled(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_depthWriteEnabled'.
    """
    #  reads the data member std::optional<bool>
    #      QSSGPipelineStateOverrideCommand::m_depthWriteEnabled
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand19m_depthWriteEnabled',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_blendEnabled.GET
  def _getM_blendEnabled(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_blendEnabled'.
    """
    #  reads the data member std::optional<bool>
    #      QSSGPipelineStateOverrideCommand::m_blendEnabled
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_blendEnabled',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_usesStencilReference.GET
  def _getM_usesStencilReference(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_usesStencilReference'.
    """
    #  reads the data member std::optional<bool>
    #      QSSGPipelineStateOverrideCommand::m_usesStencilReference
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand22m_usesStencilRefere'
        'nce',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_usesScissor.GET
  def _getM_usesScissor(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QSSGPipelineStateOverrideCommand::m_usesScissor'.
    """
    #  reads the data member std::optional<bool>
    #      QSSGPipelineStateOverrideCommand::m_usesScissor
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand13m_usesScissor',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_depthFunction.GET
  def _getM_depthFunction(self) -> Optional[QRhiGraphicsPipeline.CompareOp]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::CompareOp>
    QSSGPipelineStateOverrideCommand::m_depthFunction'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::CompareOp>
    #      QSSGPipelineStateOverrideCommand::m_depthFunction
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand15m_depthFunction',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QRhiGraphicsPipeline.CompareOp(found)

  @m_cullMode.GET
  def _getM_cullMode(self) -> Optional[QRhiGraphicsPipeline.CullMode]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::CullMode>
    QSSGPipelineStateOverrideCommand::m_cullMode'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::CullMode>
    #      QSSGPipelineStateOverrideCommand::m_cullMode
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand10m_cullMode',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QRhiGraphicsPipeline.CullMode(found)

  @m_polygonMode.GET
  def _getM_polygonMode(self) -> Optional[QRhiGraphicsPipeline.PolygonMode]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::PolygonMode>
    QSSGPipelineStateOverrideCommand::m_polygonMode'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::PolygonMode>
    #      QSSGPipelineStateOverrideCommand::m_polygonMode
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand13m_polygonMode',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QRhiGraphicsPipeline.PolygonMode(found)

  @m_stencilOpFrontState.GET
  def _getM_stencilOpFrontState(
      self,
  ) -> Optional[QRhiGraphicsPipeline.StencilOpState]:
    """
    Reads Qt's data member
    'std::optional<QRhiGraphicsPipeline::StencilOpState>
    QSSGPipelineStateOverrideCommand::m_stencilOpFrontState'.
    """
    #  reads the data member
    #      std::optional<QRhiGraphicsPipeline::StencilOpState>
    #      QSSGPipelineStateOverrideCommand::m_stencilOpFrontState
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand21m_stencilOpFrontSta'
        'te',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.StencilOpState._cuteOwning(address)

  @m_stencilWriteMask.GET
  def _getM_stencilWriteMask(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<quint32>
    QSSGPipelineStateOverrideCommand::m_stencilWriteMask'.
    """
    #  reads the data member std::optional<quint32>
    #      QSSGPipelineStateOverrideCommand::m_stencilWriteMask
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand18m_stencilWriteMask',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @m_stencilReference.GET
  def _getM_stencilReference(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<quint32>
    QSSGPipelineStateOverrideCommand::m_stencilReference'.
    """
    #  reads the data member std::optional<quint32>
    #      QSSGPipelineStateOverrideCommand::m_stencilReference
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand18m_stencilReference',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @m_viewport.GET
  def _getM_viewport(self) -> Optional[QRhiViewport]:
    """
    Reads Qt's data member 'std::optional<QRhiViewport>
    QSSGPipelineStateOverrideCommand::m_viewport'.
    """
    #  reads the data member std::optional<QRhiViewport>
    #      QSSGPipelineStateOverrideCommand::m_viewport
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand10m_viewport',
    )
    if address is None:
      return None
    from ..QtGui import QRhiViewport
    return QRhiViewport._cuteOwning(address)

  @m_scissor.GET
  def _getM_scissor(self) -> Optional[QRhiScissor]:
    """
    Reads Qt's data member 'std::optional<QRhiScissor>
    QSSGPipelineStateOverrideCommand::m_scissor'.
    """
    #  reads the data member std::optional<QRhiScissor>
    #      QSSGPipelineStateOverrideCommand::m_scissor
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand9m_scissor',
    )
    if address is None:
      return None
    from ..QtGui import QRhiScissor
    return QRhiScissor._cuteOwning(address)

  @m_targetBlend0.GET
  def _getM_targetBlend0(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend0'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend0
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend0',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend1.GET
  def _getM_targetBlend1(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend1'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend1
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend1',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend2.GET
  def _getM_targetBlend2(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend2'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend2
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend2',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend3.GET
  def _getM_targetBlend3(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend3'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend3
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend3',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend4.GET
  def _getM_targetBlend4(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend4'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend4
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend4',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend5.GET
  def _getM_targetBlend5(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend5'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend5
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend5',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend6.GET
  def _getM_targetBlend6(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend6'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend6
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend6',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  @m_targetBlend7.GET
  def _getM_targetBlend7(self) -> Optional[QRhiGraphicsPipeline.TargetBlend]:
    """
    Reads Qt's data member 'std::optional<QRhiGraphicsPipeline::TargetBlend>
    QSSGPipelineStateOverrideCommand::m_targetBlend7'.
    """
    #  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
    #      QSSGPipelineStateOverrideCommand::m_targetBlend7
    address = self.uglySide.call(
        'ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend7',
    )
    if address is None:
      return None
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGPipelineStateOverrideCommand:
    """
    Gives a new QSSGPipelineStateOverrideCommand made by Qt's copy
    constructor: a C++ QSSGPipelineStateOverrideCommand of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGPipelineStateOverrideCommand(self)

  def __deepcopy__(self, memo: dict) -> QSSGPipelineStateOverrideCommand:
    """As '__copy__': C++ copies a QSSGPipelineStateOverrideCommand whole."""
    return QSSGPipelineStateOverrideCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html
    """
    #  QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand()
    self._noteCreation(
        QSSGPipelineStateOverrideCommand, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN32QSSGPipelineStateOverrideCommandC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGPipelineStateOverrideCommand) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand(const
    QSSGPipelineStateOverrideCommand &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html

    Parameters
    ----------

    other : QSSGPipelineStateOverrideCommand
      Passed on as a value: Qt reads the C++
      QSSGPipelineStateOverrideCommand, which stays Python's own.
    """
    #  QSSGPipelineStateOverrideCommand::
    #      QSSGPipelineStateOverrideCommand(const
    #      QSSGPipelineStateOverrideCommand &other)
    self._noteCreation(
        QSSGPipelineStateOverrideCommand, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN32QSSGPipelineStateOverrideCommandC1ERKS_',
            self._valueOf(other),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGPipelineStateOverrideCommand::addDebug(QDebug
    &stream) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGPipelineStateOverrideCommand::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK32QSSGPipelineStateOverrideCommand8addDebugER6QDebug',
        self._addressOf(stream),
    )
