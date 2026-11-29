"""
OpaquePass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means OpaquePass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class OpaquePass(QSSGRenderPass):
  """
  The cute side of Qt's OpaquePass: a plain Python object standing in front
  of one C++ OpaquePass.

  It is built on the cute 'QSSGRenderPass', as Qt's OpaquePass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a OpaquePass around as a copy, so every C++ OpaquePass behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's OpaquePass that has a ritual and that Python can
  call so far, 2 names in all: 'passType', 'resetForFrame'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's OpaquePass that Python can read are
  attributes, 3 in all: 'sortedOpaqueObjects', 'ps', 'shaderFeatures'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void OpaquePass::prep(const QSSGRenderContextInterface &ctx,
    QSSGLayerRenderData &data, QSSGPassKey passKey,
    QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures shaderFeatures,
    QRhiRenderPassDescriptor *rpDesc, const QSSGRenderableObjectList
    &sortedOpaqueObjects)': names 'void', which has no cute class yet.
  - Qt's 'OpaquePass::~OpaquePass()': the destructor: Python removes its C++
    OpaquePass by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 9 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'vtable for OpaquePass', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ OpaquePass is created at the first use, not by 'OpaquePass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a OpaquePass back gives a copy the ritual made for
    Python, in a new cute OpaquePass.
  - Each name of Qt's OpaquePass that has no cute function yet, '__init__',
    'prep', 'render', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'OpaquePass'

  #  Qt's '~OpaquePass()'. Naming it makes this a value class: Python owns
  #  every C++ OpaquePass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10OpaquePassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's OpaquePass, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  sortedOpaqueObjects = Field()
  ps = Field()
  shaderFeatures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedOpaqueObjects.GET
  def _getSortedOpaqueObjects(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    OpaquePass::sortedOpaqueObjects' in place: what it gives stands for the
    member itself, and a change made through it changes this OpaquePass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      OpaquePass::sortedOpaqueObjects
    address = self.uglySide.call(
        'ritual_get_10OpaquePass19sortedOpaqueObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState OpaquePass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this OpaquePass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState OpaquePass::ps
    address = self.uglySide.call('ritual_get_10OpaquePass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @shaderFeatures.GET
  def _getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures OpaquePass::shaderFeatures' in
    place: what it gives stands for the member itself, and a change made
    through it changes this OpaquePass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGShaderFeatures OpaquePass::shaderFeatures
    address = self.uglySide.call('ritual_get_10OpaquePass14shaderFeatures')
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type OpaquePass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/opaquepass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type OpaquePass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK10OpaquePass8passTypeEv',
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
    OpaquePass::sortedOpaqueObjects'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedOpaqueObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      OpaquePass::sortedOpaqueObjects
    self.uglySide.call(
        'ritual_set_10OpaquePass19sortedOpaqueObjects', self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState OpaquePass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState OpaquePass::ps
    self.uglySide.call('ritual_set_10OpaquePass2ps', self._valueOf(value))

  @shaderFeatures.SET
  def _setShaderFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures OpaquePass::shaderFeatures'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('shaderFeatures', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures OpaquePass::shaderFeatures
    self.uglySide.call(
        'ritual_set_10OpaquePass14shaderFeatures', self._valueOf(value),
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
    - Qt's 'OpaquePass::OpaquePass()': leans on 'vtable for OpaquePass',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'OpaquePass::OpaquePass(const OpaquePass &other)': leans on
      'vtable for OpaquePass', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'OpaquePass.__init__' has no cute function yet. Qt's "
        "'OpaquePass::OpaquePass()': leans on 'vtable for OpaquePass', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's 'OpaquePass::OpaquePass(const "
        "OpaquePass &other)': leans on 'vtable for OpaquePass', which Qt's "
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

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void OpaquePass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/opaquepass.html#resetForFrame
    """
    #  void OpaquePass::resetForFrame()
    self.uglySide.call('ritual_ZN10OpaquePass13resetForFrameEv')

  @staticmethod
  def prep(*__, **_) -> Never:
    """
    Qt's 'void OpaquePass::prep(const QSSGRenderContextInterface &ctx,
    QSSGLayerRenderData &data, QSSGPassKey passKey,
    QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures shaderFeatures,
    QRhiRenderPassDescriptor *rpDesc, const QSSGRenderableObjectList
    &sortedOpaqueObjects)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'OpaquePass.prep' has no cute function yet. Qt's 'void "
        "OpaquePass::prep(const QSSGRenderContextInterface &ctx, "
        "QSSGLayerRenderData &data, QSSGPassKey passKey, "
        "QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures "
        "shaderFeatures, QRhiRenderPassDescriptor *rpDesc, const "
        "QSSGRenderableObjectList &sortedOpaqueObjects)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def render(*__, **_) -> Never:
    """
    Qt's 'void OpaquePass::render(const QSSGRenderContextInterface &ctx,
    const QSSGRhiGraphicsPipelineState &ps, const QSSGRenderableObjectList
    &sortedOpaqueObjects)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: member access into
    incomplete type 'const QSSGRenderContextInterface'.
    """
    raise NotImplementedError(
        "'OpaquePass.render' has no cute function yet. Qt's 'void "
        "OpaquePass::render(const QSSGRenderContextInterface &ctx, const "
        "QSSGRhiGraphicsPipelineState &ps, const QSSGRenderableObjectList "
        "&sortedOpaqueObjects)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'const QSSGRenderContextInterface'.")
