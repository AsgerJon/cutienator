"""
TransparentPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means TransparentPass to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QRhiRenderPassDescriptor
  from . import QSSGLayerRenderData, QSSGRenderContextInterface
  from . import QSSGRenderableObjectHandle, QSSGRenderer
  from . import QSSGRhiGraphicsPipelineState, QSSGShaderFeatures
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderableObjectHandle = WAIT['QSSGRenderableObjectHandle']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TransparentPass(QSSGRenderPass):
  """
  The cute side of Qt's TransparentPass: a plain Python object standing in
  front of one C++ TransparentPass.

  It is built on the cute 'QSSGRenderPass', as Qt's TransparentPass is built
  on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a TransparentPass around as a copy, so every C++ TransparentPass
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's TransparentPass that has a ritual and that Python
  can call so far, 5 names in all: 'prep', 'render', 'renderPrep',
  'passType', 'resetForFrame'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  TransparentPass that Python can read are attributes, 3 in all:
  'sortedTransparentObjects', 'ps', 'shaderFeatures'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'TransparentPass::~TransparentPass()': the destructor: Python
    removes its C++ TransparentPass by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 2 leans on 'TransparentPass; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ TransparentPass is created at the first use, not by
    'TransparentPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a TransparentPass back gives a copy the ritual made for
    Python, in a new cute TransparentPass.
  - Each name of Qt's TransparentPass that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QSSGRenderContextInterface, QSSGLayerRenderData, object,
      QSSGRhiGraphicsPipelineState, QSSGShaderFeatures,
      QRhiRenderPassDescriptor, QList[QSSGRenderableObjectHandle],
  )
  @overload(
      QSSGRenderContextInterface, QSSGLayerRenderData, object,
      QSSGRhiGraphicsPipelineState, QSSGShaderFeatures, NoneType,
      QList[QSSGRenderableObjectHandle],
  )
  @overload(
      QSSGRenderContextInterface, QSSGLayerRenderData, object,
      QSSGRhiGraphicsPipelineState, QSSGShaderFeatures,
      QRhiRenderPassDescriptor, QList[QSSGRenderableObjectHandle], bool,
  )
  @overload(
      QSSGRenderContextInterface, QSSGLayerRenderData, object,
      QSSGRhiGraphicsPipelineState, QSSGShaderFeatures, NoneType,
      QList[QSSGRenderableObjectHandle], bool,
  )
  def prep(
      ctx: QSSGRenderContextInterface,
      data: QSSGLayerRenderData,
      passKey: object,
      ps: QSSGRhiGraphicsPipelineState,
      shaderFeatures: QSSGShaderFeatures,
      rpDesc: Optional[QRhiRenderPassDescriptor],
      sortedTransparentObjects: QList[QSSGRenderableObjectHandle],
      oit: bool = False,
  ) -> None:
    """
    Calls Qt's 'void TransparentPass::prep(const QSSGRenderContextInterface
    &ctx, QSSGLayerRenderData &data, QSSGPassKey passKey,
    QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures shaderFeatures,
    QRhiRenderPassDescriptor *rpDesc, const QSSGRenderableObjectList
    &sortedTransparentObjects, bool oit)'.

    Qt's own words: https://doc.qt.io/qt-6/transparentpass.html#prep

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    passKey : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    ps : QSSGRhiGraphicsPipelineState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderFeatures : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sortedTransparentObjects : QList[QSSGRenderableObjectHandle]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    oit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void TransparentPass::prep(const QSSGRenderContextInterface &ctx,
    #      QSSGLayerRenderData &data, QSSGPassKey passKey,
    #      QSSGRhiGraphicsPipelineState &ps, QSSGShaderFeatures
    #      shaderFeatures, QRhiRenderPassDescriptor *rpDesc, const
    #      QSSGRenderableObjectList &sortedTransparentObjects, bool oit)
    passKey = CuteMixin._memoryOf(passKey, None, True)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15TransparentPass4prepERK26QSSGRenderContextInterfaceR19Q'
        'SSGLayerRenderDataPvR28QSSGRhiGraphicsPipelineState18QSSGShaderFea'
        'turesP24QRhiRenderPassDescriptorRK5QListI26QSSGRenderableObjectHan'
        'dleEb',
        CuteMixin._addressOf(ctx), CuteMixin._addressOf(data), passKey[0],
        CuteMixin._addressOf(ps), CuteMixin._valueOf(shaderFeatures),
        CuteMixin._addressOf(rpDesc),
        CuteMixin._valueOf(sortedTransparentObjects), oit,
    )

  @staticmethod
  @overload(
      QSSGRenderContextInterface, QSSGRhiGraphicsPipelineState,
      QList[QSSGRenderableObjectHandle],
  )
  def render(
      ctx: QSSGRenderContextInterface,
      ps: QSSGRhiGraphicsPipelineState,
      sortedTransparentObjects: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Calls Qt's 'void TransparentPass::render(const QSSGRenderContextInterface
    &ctx, const QSSGRhiGraphicsPipelineState &ps, const
    QSSGRenderableObjectList &sortedTransparentObjects)'.

    Qt's own words: https://doc.qt.io/qt-6/transparentpass.html#render

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ps : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    sortedTransparentObjects : QList[QSSGRenderableObjectHandle]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void TransparentPass::render(const QSSGRenderContextInterface &ctx,
    #      const QSSGRhiGraphicsPipelineState &ps, const
    #      QSSGRenderableObjectList &sortedTransparentObjects)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN15TransparentPass6renderERK26QSSGRenderContextInterfaceRK'
        '28QSSGRhiGraphicsPipelineStateRK5QListI26QSSGRenderableObjectHandl'
        'eE',
        CuteMixin._addressOf(ctx), CuteMixin._valueOf(ps),
        CuteMixin._valueOf(sortedTransparentObjects),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TransparentPass'

  #  Qt's '~TransparentPass()'. Naming it makes this a value class: Python
  #  owns every C++ TransparentPass behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15TransparentPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's TransparentPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sortedTransparentObjects = Field()
  ps = Field()
  shaderFeatures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedTransparentObjects.GET
  def _getSortedTransparentObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    TransparentPass::sortedTransparentObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    TransparentPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      TransparentPass::sortedTransparentObjects
    address = self.uglySide.call(
        'ritual_get_15TransparentPass24sortedTransparentObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState TransparentPass::ps'
    in place: what it gives stands for the member itself, and a change made
    through it changes this TransparentPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState TransparentPass::ps
    address = self.uglySide.call('ritual_get_15TransparentPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @shaderFeatures.GET
  def _getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures
    TransparentPass::shaderFeatures' in place: what it gives stands for the
    member itself, and a change made through it changes this TransparentPass.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderFeatures
    #      TransparentPass::shaderFeatures
    address = self.uglySide.call(
        'ritual_get_15TransparentPass14shaderFeatures',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type TransparentPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/transparentpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type TransparentPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK15TransparentPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedTransparentObjects.SET
  def _setSortedTransparentObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    TransparentPass::sortedTransparentObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedTransparentObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      TransparentPass::sortedTransparentObjects
    self.uglySide.call(
        'ritual_set_15TransparentPass24sortedTransparentObjects',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    TransparentPass::ps'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      TransparentPass::ps
    self.uglySide.call(
        'ritual_set_15TransparentPass2ps', self._valueOf(value),
    )

  @shaderFeatures.SET
  def _setShaderFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    TransparentPass::shaderFeatures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('shaderFeatures', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      TransparentPass::shaderFeatures
    self.uglySide.call(
        'ritual_set_15TransparentPass14shaderFeatures', self._valueOf(value),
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
    - Qt's 'TransparentPass::TransparentPass()': leans on
      'TransparentPass::renderPass(QSSGRenderer&)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'TransparentPass::TransparentPass(const TransparentPass &other)':
      leans on 'TransparentPass::renderPass(QSSGRenderer&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'TransparentPass.__init__' has no cute function yet. Qt's "
        "'TransparentPass::TransparentPass()': leans on "
        "'TransparentPass::renderPass(QSSGRenderer&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'TransparentPass::TransparentPass(const "
        "TransparentPass &other)': leans on "
        "'TransparentPass::renderPass(QSSGRenderer&)', which Qt's source "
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
    Calls Qt's 'void TransparentPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/transparentpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void TransparentPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN15TransparentPass10renderPrepER12QSSGRendererR19QSSGLayer'
        'RenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void TransparentPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/transparentpass.html#resetForFrame
    """
    #  void TransparentPass::resetForFrame()
    self.uglySide.call('ritual_ZN15TransparentPass13resetForFrameEv')
