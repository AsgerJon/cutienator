"""
ScreenMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScreenMapPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScreenMapPass(QSSGRenderPass):
  """
  The cute side of Qt's ScreenMapPass: a plain Python object standing in
  front of one C++ ScreenMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's ScreenMapPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a ScreenMapPass around as a copy, so every C++ ScreenMapPass
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScreenMapPass that has a ritual and that Python can
  call so far, 2 names in all: 'passType', 'resetForFrame'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's ScreenMapPass that Python can read are
  attributes, 6 in all: 'rhiScreenTexture', 'shaderFeatures',
  'sortedOpaqueObjects', 'ps', 'clearColor', 'wantsMips'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScreenMapPass::~ScreenMapPass()': the destructor: Python removes
    its C++ ScreenMapPass by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 3 leans on 'vtable for SkyboxPass', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken; 1 Qt's library has no name for it, and its code in Qt's
  source does not compile apart from its file.

  What to expect
  --------------

  - The C++ ScreenMapPass is created at the first use, not by
    'ScreenMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScreenMapPass back gives a copy the ritual made for
    Python, in a new cute ScreenMapPass.
  - Each name of Qt's ScreenMapPass that has no cute function yet,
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
  __qt_class__ = 'ScreenMapPass'

  #  Qt's '~ScreenMapPass()'. Naming it makes this a value class: Python owns
  #  every C++ ScreenMapPass behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13ScreenMapPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScreenMapPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rhiScreenTexture = Field()
  shaderFeatures = Field()
  sortedOpaqueObjects = Field()
  ps = Field()
  clearColor = Field()
  wantsMips = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiScreenTexture.GET
  def _getRhiScreenTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    ScreenMapPass::rhiScreenTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      ScreenMapPass::rhiScreenTexture
    address = self.uglySide.call(
        'ritual_get_13ScreenMapPass16rhiScreenTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @shaderFeatures.GET
  def _getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures ScreenMapPass::shaderFeatures'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ScreenMapPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGShaderFeatures ScreenMapPass::shaderFeatures
    address = self.uglySide.call(
        'ritual_get_13ScreenMapPass14shaderFeatures',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  @sortedOpaqueObjects.GET
  def _getSortedOpaqueObjects(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    ScreenMapPass::sortedOpaqueObjects' in place: what it gives stands for
    the member itself, and a change made through it changes this
    ScreenMapPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      ScreenMapPass::sortedOpaqueObjects
    address = self.uglySide.call(
        'ritual_get_13ScreenMapPass19sortedOpaqueObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState ScreenMapPass::ps'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ScreenMapPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState ScreenMapPass::ps
    address = self.uglySide.call('ritual_get_13ScreenMapPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @clearColor.GET
  def _getClearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor ScreenMapPass::clearColor' in place: what
    it gives stands for the member itself, and a change made through it
    changes this ScreenMapPass. It keeps this object alive while it is held.
    """
    #  reads the data member QColor ScreenMapPass::clearColor
    address = self.uglySide.call('ritual_get_13ScreenMapPass10clearColor')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @wantsMips.GET
  def _getWantsMips(self) -> bool:
    """
    Reads Qt's data member 'bool ScreenMapPass::wantsMips'.
    """
    #  reads the data member bool ScreenMapPass::wantsMips
    return self.uglySide.call('ritual_get_13ScreenMapPass9wantsMips')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type ScreenMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/screenmappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type ScreenMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK13ScreenMapPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiScreenTexture.SET
  def _setRhiScreenTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    ScreenMapPass::rhiScreenTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiScreenTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      ScreenMapPass::rhiScreenTexture
    self.uglySide.call(
        'ritual_set_13ScreenMapPass16rhiScreenTexture',
        self._addressOf(value),
    )

  @shaderFeatures.SET
  def _setShaderFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    ScreenMapPass::shaderFeatures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('shaderFeatures', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      ScreenMapPass::shaderFeatures
    self.uglySide.call(
        'ritual_set_13ScreenMapPass14shaderFeatures', self._valueOf(value),
    )

  @sortedOpaqueObjects.SET
  def _setSortedOpaqueObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    ScreenMapPass::sortedOpaqueObjects'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedOpaqueObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      ScreenMapPass::sortedOpaqueObjects
    self.uglySide.call(
        'ritual_set_13ScreenMapPass19sortedOpaqueObjects',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState ScreenMapPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState ScreenMapPass::ps
    self.uglySide.call('ritual_set_13ScreenMapPass2ps', self._valueOf(value))

  @clearColor.SET
  def _setClearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor ScreenMapPass::clearColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('clearColor', value, QColor)
    #  writes the data member QColor ScreenMapPass::clearColor
    self.uglySide.call(
        'ritual_set_13ScreenMapPass10clearColor', self._valueOf(value),
    )

  @wantsMips.SET
  def _setWantsMips(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ScreenMapPass::wantsMips'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wantsMips', value, bool)
    #  writes the data member bool ScreenMapPass::wantsMips
    self.uglySide.call('ritual_set_13ScreenMapPass9wantsMips', value)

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
    - Qt's 'ScreenMapPass::ScreenMapPass()': leans on 'vtable for
      SkyboxPass', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    - Qt's 'ScreenMapPass::ScreenMapPass(const ScreenMapPass &other)': leans
      on 'vtable for SkyboxPass', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ScreenMapPass.__init__' has no cute function yet. Qt's "
        "'ScreenMapPass::ScreenMapPass()': leans on 'vtable for "
        "SkyboxPass', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken. Qt's "
        "'ScreenMapPass::ScreenMapPass(const ScreenMapPass &other)': leans "
        "on 'vtable for SkyboxPass', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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
    Calls Qt's 'void ScreenMapPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/screenmappass.html#resetForFrame
    """
    #  void ScreenMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN13ScreenMapPass13resetForFrameEv')
