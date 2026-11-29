"""
SkyboxPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SkyboxPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class SkyboxPass(QSSGRenderPass):
  """
  The cute side of Qt's SkyboxPass: a plain Python object standing in front
  of one C++ SkyboxPass.

  It is built on the cute 'QSSGRenderPass', as Qt's SkyboxPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a SkyboxPass around as a copy, so every C++ SkyboxPass behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SkyboxPass that has a ritual and that Python can
  call so far, 3 names in all: 'renderPrep', 'passType', 'resetForFrame'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's SkyboxPass that Python can
  read are attributes, 5 in all: 'layer', 'rpDesc', 'ps', 'skipTonemapping',
  'skipPrep'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SkyboxPass::~SkyboxPass()': the destructor: Python removes its C++
    SkyboxPass by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'SkyboxPass; 1 Qt's library
  has no name for it, and its code in Qt's source does not compile apart from
  its file.

  What to expect
  --------------

  - The C++ SkyboxPass is created at the first use, not by 'SkyboxPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SkyboxPass back gives a copy the ritual made for
    Python, in a new cute SkyboxPass.
  - Each name of Qt's SkyboxPass that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SkyboxPass'

  #  Qt's '~SkyboxPass()'. Naming it makes this a value class: Python owns
  #  every C++ SkyboxPass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10SkyboxPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SkyboxPass, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  layer = Field()
  rpDesc = Field()
  ps = Field()
  skipTonemapping = Field()
  skipPrep = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layer.GET
  def _getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer * SkyboxPass::layer'.
    """
    #  reads the data member QSSGRenderLayer * SkyboxPass::layer
    address = self.uglySide.call('ritual_get_10SkyboxPass5layer')
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  @rpDesc.GET
  def _getRpDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor * SkyboxPass::rpDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor * SkyboxPass::rpDesc
    address = self.uglySide.call('ritual_get_10SkyboxPass6rpDesc')
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState SkyboxPass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SkyboxPass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState SkyboxPass::ps
    address = self.uglySide.call('ritual_get_10SkyboxPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @skipTonemapping.GET
  def _getSkipTonemapping(self) -> bool:
    """
    Reads Qt's data member 'bool SkyboxPass::skipTonemapping'.
    """
    #  reads the data member bool SkyboxPass::skipTonemapping
    return self.uglySide.call('ritual_get_10SkyboxPass15skipTonemapping')

  @skipPrep.GET
  def _getSkipPrep(self) -> bool:
    """
    Reads Qt's data member 'bool SkyboxPass::skipPrep'.
    """
    #  reads the data member bool SkyboxPass::skipPrep
    return self.uglySide.call('ritual_get_10SkyboxPass8skipPrep')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type SkyboxPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/skyboxpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type SkyboxPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK10SkyboxPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layer.SET
  def _setLayer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer * SkyboxPass::layer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('layer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer * SkyboxPass::layer
    self.uglySide.call(
        'ritual_set_10SkyboxPass5layer', self._addressOf(value),
    )

  @rpDesc.SET
  def _setRpDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor * SkyboxPass::rpDesc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'rpDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor * SkyboxPass::rpDesc
    self.uglySide.call(
        'ritual_set_10SkyboxPass6rpDesc', self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState SkyboxPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState SkyboxPass::ps
    self.uglySide.call('ritual_set_10SkyboxPass2ps', self._valueOf(value))

  @skipTonemapping.SET
  def _setSkipTonemapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SkyboxPass::skipTonemapping'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipTonemapping', value, bool)
    #  writes the data member bool SkyboxPass::skipTonemapping
    self.uglySide.call('ritual_set_10SkyboxPass15skipTonemapping', value)

  @skipPrep.SET
  def _setSkipPrep(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SkyboxPass::skipPrep'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipPrep', value, bool)
    #  writes the data member bool SkyboxPass::skipPrep
    self.uglySide.call('ritual_set_10SkyboxPass8skipPrep', value)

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
    - Qt's 'SkyboxPass::SkyboxPass()': leans on
      'SkyboxPass::renderPass(QSSGRenderer&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'SkyboxPass::SkyboxPass(const SkyboxPass &other)': leans on
      'SkyboxPass::renderPass(QSSGRenderer&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SkyboxPass.__init__' has no cute function yet. Qt's "
        "'SkyboxPass::SkyboxPass()': leans on "
        "'SkyboxPass::renderPass(QSSGRenderer&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'SkyboxPass::SkyboxPass(const SkyboxPass &other)': "
        "leans on 'SkyboxPass::renderPass(QSSGRenderer&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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
    Calls Qt's 'void SkyboxPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/skyboxpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void SkyboxPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN10SkyboxPass10renderPrepER12QSSGRendererR19QSSGLayerRende'
        'rData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void SkyboxPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/skyboxpass.html#resetForFrame
    """
    #  void SkyboxPass::resetForFrame()
    self.uglySide.call('ritual_ZN10SkyboxPass13resetForFrameEv')
