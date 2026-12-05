"""
DepthMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means DepthMapPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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


class DepthMapPass(QSSGRenderPass):
  """
  The cute side of Qt's DepthMapPass: a plain Python object standing in front
  of one C++ DepthMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's DepthMapPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a DepthMapPass around as a copy, so every C++ DepthMapPass behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's DepthMapPass that has a ritual and that Python can
  call so far, 6 names in all: 'renderPrep', 'renderPass', 'passType',
  'resetForFrame', 'setMultisamplingEnabled', 'isMultisamplingEnabled'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's DepthMapPass that Python can read are attributes, 5 in all:
  'sortedOpaqueObjects', 'sortedTransparentObjects', 'ps', 'rhiDepthTexture',
  'm_multisampling'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DepthMapPass::~DepthMapPass()': the destructor: Python removes its
    C++ DepthMapPass by it, and has no other use for it.

  What to expect
  --------------

  - The C++ DepthMapPass is created at the first use, not by
    'DepthMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DepthMapPass back gives a copy the ritual made for
    Python, in a new cute DepthMapPass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DepthMapPass'

  #  Qt's '~DepthMapPass()'. Naming it makes this a value class: Python owns
  #  every C++ DepthMapPass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12DepthMapPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DepthMapPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sortedOpaqueObjects = Field()
  sortedTransparentObjects = Field()
  ps = Field()
  rhiDepthTexture = Field()
  m_multisampling = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedOpaqueObjects.GET
  def _getSortedOpaqueObjects(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    DepthMapPass::sortedOpaqueObjects' in place: what it gives stands for the
    member itself, and a change made through it changes this DepthMapPass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      DepthMapPass::sortedOpaqueObjects
    address = self.uglySide.call(
        'ritual_get_12DepthMapPass19sortedOpaqueObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @sortedTransparentObjects.GET
  def _getSortedTransparentObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    DepthMapPass::sortedTransparentObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    DepthMapPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      DepthMapPass::sortedTransparentObjects
    address = self.uglySide.call(
        'ritual_get_12DepthMapPass24sortedTransparentObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState DepthMapPass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DepthMapPass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState DepthMapPass::ps
    address = self.uglySide.call('ritual_get_12DepthMapPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @rhiDepthTexture.GET
  def _getRhiDepthTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    DepthMapPass::rhiDepthTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      DepthMapPass::rhiDepthTexture
    address = self.uglySide.call(
        'ritual_get_12DepthMapPass15rhiDepthTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @m_multisampling.GET
  def _getM_multisampling(self) -> bool:
    """
    Reads Qt's data member 'bool DepthMapPass::m_multisampling'.
    """
    #  reads the data member bool DepthMapPass::m_multisampling
    return self.uglySide.call('ritual_get_12DepthMapPass15m_multisampling')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type DepthMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type DepthMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK12DepthMapPass8passTypeEv',
    ))

  def isMultisamplingEnabled(self) -> bool:
    """
    Calls Qt's 'bool DepthMapPass::isMultisamplingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/depthmappass.html#isMultisamplingEnabled
    """
    #  bool DepthMapPass::isMultisamplingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK12DepthMapPass22isMultisamplingEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedOpaqueObjects.SET
  def _setSortedOpaqueObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    DepthMapPass::sortedOpaqueObjects'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedOpaqueObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      DepthMapPass::sortedOpaqueObjects
    self.uglySide.call(
        'ritual_set_12DepthMapPass19sortedOpaqueObjects',
        self._valueOf(value),
    )

  @sortedTransparentObjects.SET
  def _setSortedTransparentObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    DepthMapPass::sortedTransparentObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedTransparentObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      DepthMapPass::sortedTransparentObjects
    self.uglySide.call(
        'ritual_set_12DepthMapPass24sortedTransparentObjects',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState DepthMapPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState DepthMapPass::ps
    self.uglySide.call('ritual_set_12DepthMapPass2ps', self._valueOf(value))

  @rhiDepthTexture.SET
  def _setRhiDepthTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    DepthMapPass::rhiDepthTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiDepthTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      DepthMapPass::rhiDepthTexture
    self.uglySide.call(
        'ritual_set_12DepthMapPass15rhiDepthTexture', self._addressOf(value),
    )

  @m_multisampling.SET
  def _setM_multisampling(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DepthMapPass::m_multisampling'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_multisampling', value, bool)
    #  writes the data member bool DepthMapPass::m_multisampling
    self.uglySide.call('ritual_set_12DepthMapPass15m_multisampling', value)

  @overload(bool)
  def setMultisamplingEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void DepthMapPass::setMultisamplingEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/depthmappass.html#setMultisamplingEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void DepthMapPass::setMultisamplingEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN12DepthMapPass23setMultisamplingEnabledEb', enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DepthMapPass:
    """
    Gives a new DepthMapPass made by Qt's copy constructor: a C++
    DepthMapPass of its own, which Python owns, holding what this one holds.
    """
    return DepthMapPass(self)

  def __deepcopy__(self, memo: dict) -> DepthMapPass:
    """As '__copy__': C++ copies a DepthMapPass whole."""
    return DepthMapPass(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DepthMapPass::DepthMapPass()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#DepthMapPass
    """
    #  DepthMapPass::DepthMapPass()
    self._noteCreation(DepthMapPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN12DepthMapPassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DepthMapPass) -> None:
    """
    Notes what was given, for Qt's 'DepthMapPass::DepthMapPass(const
    DepthMapPass &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#DepthMapPass

    Parameters
    ----------

    other : DepthMapPass
      Passed on as a value: Qt reads the C++ DepthMapPass, which stays
      Python's own.
    """
    #  DepthMapPass::DepthMapPass(const DepthMapPass &other)
    self._noteCreation(DepthMapPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN12DepthMapPassC1ERKS_',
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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void DepthMapPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DepthMapPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN12DepthMapPass10renderPrepER12QSSGRendererR19QSSGLayerRen'
        'derData',
        self._addressOf(renderer), self._addressOf(data),
    )

  @overload(QSSGRenderer)
  def renderPass(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void DepthMapPass::renderPass(QSSGRenderer &renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#renderPass

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DepthMapPass::renderPass(QSSGRenderer &renderer)
    self.uglySide.call(
        'ritual_ZN12DepthMapPass10renderPassER12QSSGRenderer',
        self._addressOf(renderer),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void DepthMapPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/depthmappass.html#resetForFrame
    """
    #  void DepthMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN12DepthMapPass13resetForFrameEv')
