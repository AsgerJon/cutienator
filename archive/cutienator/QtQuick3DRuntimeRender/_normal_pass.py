"""
NormalPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means NormalPass to be private: it declares the class in a header it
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


class NormalPass(QSSGRenderPass):
  """
  The cute side of Qt's NormalPass: a plain Python object standing in front
  of one C++ NormalPass.

  It is built on the cute 'QSSGRenderPass', as Qt's NormalPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a NormalPass around as a copy, so every C++ NormalPass behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's NormalPass that has a ritual and that Python can
  call so far, 4 names in all: 'renderPrep', 'renderPass', 'passType',
  'resetForFrame'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's NormalPass that Python can read are attributes, 4 in
  all: 'sortedOpaqueObjects', 'ps', 'normalTexture', 'depthBuffer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'NormalPass::~NormalPass()': the destructor: Python removes its C++
    NormalPass by it, and has no other use for it.

  What to expect
  --------------

  - The C++ NormalPass is created at the first use, not by 'NormalPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a NormalPass back gives a copy the ritual made for
    Python, in a new cute NormalPass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'NormalPass'

  #  Qt's '~NormalPass()'. Naming it makes this a value class: Python owns
  #  every C++ NormalPass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10NormalPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's NormalPass, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sortedOpaqueObjects = Field()
  ps = Field()
  normalTexture = Field()
  depthBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedOpaqueObjects.GET
  def _getSortedOpaqueObjects(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    NormalPass::sortedOpaqueObjects' in place: what it gives stands for the
    member itself, and a change made through it changes this NormalPass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      NormalPass::sortedOpaqueObjects
    address = self.uglySide.call(
        'ritual_get_10NormalPass19sortedOpaqueObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState NormalPass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this NormalPass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState NormalPass::ps
    address = self.uglySide.call('ritual_get_10NormalPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @normalTexture.GET
  def _getNormalTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    NormalPass::normalTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      NormalPass::normalTexture
    address = self.uglySide.call('ritual_get_10NormalPass13normalTexture')
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @depthBuffer.GET
  def _getDepthBuffer(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    NormalPass::depthBuffer'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      NormalPass::depthBuffer
    address = self.uglySide.call('ritual_get_10NormalPass11depthBuffer')
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type NormalPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type NormalPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK10NormalPass8passTypeEv',
    ))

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
    NormalPass::sortedOpaqueObjects'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedOpaqueObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      NormalPass::sortedOpaqueObjects
    self.uglySide.call(
        'ritual_set_10NormalPass19sortedOpaqueObjects', self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState NormalPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState NormalPass::ps
    self.uglySide.call('ritual_set_10NormalPass2ps', self._valueOf(value))

  @normalTexture.SET
  def _setNormalTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    NormalPass::normalTexture'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'normalTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      NormalPass::normalTexture
    self.uglySide.call(
        'ritual_set_10NormalPass13normalTexture', self._addressOf(value),
    )

  @depthBuffer.SET
  def _setDepthBuffer(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    NormalPass::depthBuffer'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'depthBuffer', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      NormalPass::depthBuffer
    self.uglySide.call(
        'ritual_set_10NormalPass11depthBuffer', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> NormalPass:
    """
    Gives a new NormalPass made by Qt's copy constructor: a C++ NormalPass of
    its own, which Python owns, holding what this one holds.
    """
    return NormalPass(self)

  def __deepcopy__(self, memo: dict) -> NormalPass:
    """As '__copy__': C++ copies a NormalPass whole."""
    return NormalPass(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'NormalPass::NormalPass()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#NormalPass
    """
    #  NormalPass::NormalPass()
    self._noteCreation(NormalPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN10NormalPassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NormalPass) -> None:
    """
    Notes what was given, for Qt's 'NormalPass::NormalPass(const NormalPass
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#NormalPass

    Parameters
    ----------

    other : NormalPass
      Passed on as a value: Qt reads the C++ NormalPass, which stays Python's
      own.
    """
    #  NormalPass::NormalPass(const NormalPass &other)
    self._noteCreation(NormalPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN10NormalPassC1ERKS_',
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
    Calls Qt's 'void NormalPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void NormalPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN10NormalPass10renderPrepER12QSSGRendererR19QSSGLayerRende'
        'rData',
        self._addressOf(renderer), self._addressOf(data),
    )

  @overload(QSSGRenderer)
  def renderPass(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void NormalPass::renderPass(QSSGRenderer &renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#renderPass

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void NormalPass::renderPass(QSSGRenderer &renderer)
    self.uglySide.call(
        'ritual_ZN10NormalPass10renderPassER12QSSGRenderer',
        self._addressOf(renderer),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void NormalPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/normalpass.html#resetForFrame
    """
    #  void NormalPass::resetForFrame()
    self.uglySide.call('ritual_ZN10NormalPass13resetForFrameEv')
