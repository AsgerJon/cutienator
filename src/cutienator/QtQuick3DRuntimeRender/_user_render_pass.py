"""
UserRenderPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means UserRenderPass to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class UserRenderPass(QSSGRenderPass):
  """
  The cute side of Qt's UserRenderPass: a plain Python object standing in
  front of one C++ UserRenderPass.

  It is built on the cute 'QSSGRenderPass', as Qt's UserRenderPass is built
  on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a UserRenderPass around as a copy, so every C++ UserRenderPass
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's UserRenderPass that has a ritual and that Python can
  call so far, 2 names in all: 'passType', 'hasData'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's UserRenderPass that Python can read are
  attributes, 1 in all: 'userPasses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'UserRenderPass::~UserRenderPass()': the destructor: Python removes
    its C++ UserRenderPass by it, and has no other use for it.

  What has no ritual
  ------------------

  8 of the 11 functions Qt declares: 3 leans on 'UserRenderPass; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 2 leans on 'vtable for Item2DPass', which Qt's source
  does not mark for use from outside Qt and has no code for that could be
  taken; 1 leans on 'Item2DPass.

  What to expect
  --------------

  - The C++ UserRenderPass is created at the first use, not by
    'UserRenderPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a UserRenderPass back gives a copy the ritual made for
    Python, in a new cute UserRenderPass.
  - Each name of Qt's UserRenderPass that has no cute function yet,
    '__init__', 'preparePassImpl', 'prepareSubPass', 'prepareTopLevelPass',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The classes Qt writes inside UserRenderPass, each a class in here as in
  #  C++.

  class UserPassData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's UserRenderPass::UserPassData: a plain Python object
    standing in front of one C++ UserRenderPass::UserPassData.

    What exists
    -----------

    No function of Qt's UserRenderPass::UserPassData yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    UserRenderPass::UserPassData that Python can read are attributes, 7 in
    all: 'ps', 'renderables', 'renderableTexture', 'shaderDefines',
    'clearColor', 'depthStencilClearValue', 'index'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'writes the data member QSSGRhiRenderableTextureV2Ptr
      UserRenderPass::UserPassData::renderableTexture': a data member of a
      type Python has no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 3 functions Qt declares: 2 leans on 'vtable for Item2DPass',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.

    What to expect
    --------------

    - The C++ UserRenderPass::UserPassData is created at the first use, not
      by 'UserRenderPass::UserPassData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ UserRenderPass::UserPassData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'UserRenderPass::UserPassData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's UserRenderPass::UserPassData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ps = Field()
    renderables = Field()
    renderableTexture = Field()
    shaderDefines = Field()
    clearColor = Field()
    depthStencilClearValue = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ps.GET
    def _getPs(self) -> QSSGRhiGraphicsPipelineState:
      """
      Reads Qt's data member 'QSSGRhiGraphicsPipelineState
      UserRenderPass::UserPassData::ps' in place: what it gives stands for
      the member itself, and a change made through it changes this
      UserRenderPass::UserPassData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSSGRhiGraphicsPipelineState
      #      UserRenderPass::UserPassData::ps
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData2ps',
      )
      from . import QSSGRhiGraphicsPipelineState
      return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

    @renderables.GET
    def _getRenderables(self) -> QList[QSSGRenderableObjectHandle]:
      """
      Reads Qt's data member 'QSSGRenderableObjectList
      UserRenderPass::UserPassData::renderables' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UserRenderPass::UserPassData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSSGRenderableObjectList
      #      UserRenderPass::UserPassData::renderables
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData11renderables',
      )
      from . import QSSGRenderableObjectHandle
      return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

    @renderableTexture.GET
    def _getRenderableTexture(self) -> Optional[QSSGRhiRenderableTextureV2]:
      """
      Reads Qt's data member 'QSSGRhiRenderableTextureV2Ptr
      UserRenderPass::UserPassData::renderableTexture'.
      """
      #  reads the data member QSSGRhiRenderableTextureV2Ptr
      #      UserRenderPass::UserPassData::renderableTexture
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData17renderableTexture',
      )
      from . import QSSGRhiRenderableTextureV2
      return QSSGRhiRenderableTextureV2._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          'UserRenderPass_UserPassData__ssp_QSSGRhiRenderableTextureV2')

    @shaderDefines.GET
    def _getShaderDefines(self) -> QList[QSSGShaderDefine]:
      """
      Reads Qt's data member 'QSSGShaderDefineList
      UserRenderPass::UserPassData::shaderDefines' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UserRenderPass::UserPassData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSSGShaderDefineList
      #      UserRenderPass::UserPassData::shaderDefines
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData13shaderDefines',
      )
      from . import QSSGShaderDefine
      return QList[QSSGShaderDefine]._cuteInside(address, self)

    @clearColor.GET
    def _getClearColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      UserRenderPass::UserPassData::clearColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UserRenderPass::UserPassData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QColor
      #      UserRenderPass::UserPassData::clearColor
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData10clearColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @depthStencilClearValue.GET
    def _getDepthStencilClearValue(self) -> QRhiDepthStencilClearValue:
      """
      Reads Qt's data member 'QRhiDepthStencilClearValue
      UserRenderPass::UserPassData::depthStencilClearValue' in place: what it
      gives stands for the member itself, and a change made through it
      changes this UserRenderPass::UserPassData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QRhiDepthStencilClearValue
      #      UserRenderPass::UserPassData::depthStencilClearValue
      address = self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData22depthStencilClearValu'
          'e',
      )
      from ..QtGui import QRhiDepthStencilClearValue
      return QRhiDepthStencilClearValue._cuteInside(address, self)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'qsizetype UserRenderPass::UserPassData::index'.
      """
      #  reads the data member qsizetype UserRenderPass::UserPassData::index
      return self.uglySide.call(
          'ritual_get_14UserRenderPass12UserPassData5index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ps.SET
    def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
      """
      Writes Qt's data member 'QSSGRhiGraphicsPipelineState
      UserRenderPass::UserPassData::ps'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QSSGRhiGraphicsPipelineState
      if not isinstance(value, QSSGRhiGraphicsPipelineState):
        raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
      #  writes the data member QSSGRhiGraphicsPipelineState
      #      UserRenderPass::UserPassData::ps
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData2ps',
          self._valueOf(value),
      )

    @renderables.SET
    def _setRenderables(
        self,
        value: QList[QSSGRenderableObjectHandle],
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderableObjectList
      UserRenderPass::UserPassData::renderables'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderableObjectHandle
      if isinstance(value, (list, tuple)):
        value = QList[QSSGRenderableObjectHandle](value)
      if not isinstance(value, QList[QSSGRenderableObjectHandle]):
        raise TypeException(
            'renderables', value, QList[QSSGRenderableObjectHandle])
      #  writes the data member QSSGRenderableObjectList
      #      UserRenderPass::UserPassData::renderables
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData11renderables',
          self._valueOf(value),
      )

    @shaderDefines.SET
    def _setShaderDefines(self, value: QList[QSSGShaderDefine]) -> None:
      """
      Writes Qt's data member 'QSSGShaderDefineList
      UserRenderPass::UserPassData::shaderDefines'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGShaderDefine
      if isinstance(value, (list, tuple)):
        value = QList[QSSGShaderDefine](value)
      if not isinstance(value, QList[QSSGShaderDefine]):
        raise TypeException('shaderDefines', value, QList[QSSGShaderDefine])
      #  writes the data member QSSGShaderDefineList
      #      UserRenderPass::UserPassData::shaderDefines
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData13shaderDefines',
          self._valueOf(value),
      )

    @clearColor.SET
    def _setClearColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      UserRenderPass::UserPassData::clearColor'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('clearColor', value, QColor)
      #  writes the data member QColor
      #      UserRenderPass::UserPassData::clearColor
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData10clearColor',
          self._valueOf(value),
      )

    @depthStencilClearValue.SET
    def _setDepthStencilClearValue(
        self,
        value: QRhiDepthStencilClearValue,
    ) -> None:
      """
      Writes Qt's data member 'QRhiDepthStencilClearValue
      UserRenderPass::UserPassData::depthStencilClearValue'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiDepthStencilClearValue
      if not isinstance(value, QRhiDepthStencilClearValue):
        raise TypeException(
            'depthStencilClearValue', value, QRhiDepthStencilClearValue)
      #  writes the data member QRhiDepthStencilClearValue
      #      UserRenderPass::UserPassData::depthStencilClearValue
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData22depthStencilClearValu'
          'e',
          self._valueOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      UserRenderPass::UserPassData::index'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member qsizetype UserRenderPass::UserPassData::index
      self.uglySide.call(
          'ritual_set_14UserRenderPass12UserPassData5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'UserRenderPass::UserPassData::UserPassData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/userrenderpass-userpassdata.html#UserPassData
      """
      #  UserRenderPass::UserPassData::UserPassData()
      self._noteCreation(
          UserRenderPass.UserPassData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN14UserRenderPass12UserPassDataC1Ev',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'UserRenderPass'

  #  Qt's '~UserRenderPass()'. Naming it makes this a value class: Python
  #  owns every C++ UserRenderPass behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14UserRenderPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's UserRenderPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  userPasses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userPasses.GET
  def _getUserPasses(self) -> QList[QSSGRenderUserPass]:
    """
    Reads Qt's data member 'QList<QSSGRenderUserPass *>
    UserRenderPass::userPasses' in place: what it gives stands for the member
    itself, and a change made through it changes this UserRenderPass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderUserPass *>
    #      UserRenderPass::userPasses
    address = self.uglySide.call('ritual_get_14UserRenderPass10userPasses')
    from . import QSSGRenderUserPass
    return QList[QSSGRenderUserPass]._cuteInside(address, self)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type UserRenderPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/userrenderpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type UserRenderPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK14UserRenderPass8passTypeEv',
    ))

  def hasData(self) -> bool:
    """
    Calls Qt's 'bool UserRenderPass::hasData() const'.

    Qt's own words: https://doc.qt.io/qt-6/userrenderpass.html#hasData
    """
    #  bool UserRenderPass::hasData() const
    return self.uglySide.call('ritual_ZNK14UserRenderPass7hasDataEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userPasses.SET
  def _setUserPasses(self, value: QList[QSSGRenderUserPass]) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderUserPass *>
    UserRenderPass::userPasses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderUserPass
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderUserPass](value)
    if not isinstance(value, QList[QSSGRenderUserPass]):
      raise TypeException('userPasses', value, QList[QSSGRenderUserPass])
    #  writes the data member QList<QSSGRenderUserPass *>
    #      UserRenderPass::userPasses
    self.uglySide.call(
        'ritual_set_14UserRenderPass10userPasses', self._valueOf(value),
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
    - Qt's 'UserRenderPass::UserRenderPass()': leans on 'vtable for
      Item2DPass', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    - Qt's 'UserRenderPass::UserRenderPass(const UserRenderPass &other)':
      leans on 'vtable for Item2DPass', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'UserRenderPass.__init__' has no cute function yet. Qt's "
        "'UserRenderPass::UserRenderPass()': leans on 'vtable for "
        "Item2DPass', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken. Qt's "
        "'UserRenderPass::UserRenderPass(const UserRenderPass &other)': "
        "leans on 'vtable for Item2DPass', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  @staticmethod
  def preparePassImpl(*__, **_) -> Never:
    """
    Qt's 'void UserRenderPass::preparePassImpl(QSSGRenderer &renderer,
    QSSGLayerRenderData &data, QSSGRenderUserPass *passNode,
    std::vector<UserPassData> &outData, QSSGRhiRenderableTextureV2Ptr
    renderableTexture)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: unknown type name
    'lcUserRenderPass'; did you mean 'UserRenderPass'?.
    """
    raise NotImplementedError(
        "'UserRenderPass.preparePassImpl' has no cute function yet. Qt's "
        "'void UserRenderPass::preparePassImpl(QSSGRenderer &renderer, "
        "QSSGLayerRenderData &data, QSSGRenderUserPass *passNode, "
        "std::vector<UserPassData> &outData, QSSGRhiRenderableTextureV2Ptr "
        "renderableTexture)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: unknown type "
        "name 'lcUserRenderPass'; did you mean 'UserRenderPass'?.")

  @staticmethod
  def prepareSubPass(*__, **_) -> Never:
    """
    Qt's 'void UserRenderPass::prepareSubPass(QSSGRenderer &renderer,
    QSSGLayerRenderData &data, QSSGRenderUserPass *subPassNode,
    std::vector<UserPassData> &subPassData, const
    QSSGRhiRenderableTextureV2Ptr &renderableTexture)': leans on
    'UserRenderPass::preparePassImpl(QSSGRenderer&, QSSGLayerRenderData&,
    QSSGRenderUserPass*, std::vector<UserRenderPass::UserPassData,
    std::allocator<UserRenderPass::UserPassData> >&,
    std::shared_ptr<QSSGRhiRenderableTextureV2>)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'UserRenderPass.prepareSubPass' has no cute function yet. Qt's "
        "'void UserRenderPass::prepareSubPass(QSSGRenderer &renderer, "
        "QSSGLayerRenderData &data, QSSGRenderUserPass *subPassNode, "
        "std::vector<UserPassData> &subPassData, const "
        "QSSGRhiRenderableTextureV2Ptr &renderableTexture)': leans on "
        "'UserRenderPass::preparePassImpl(QSSGRenderer&, "
        "QSSGLayerRenderData&, QSSGRenderUserPass*, "
        "std::vector<UserRenderPass::UserPassData, "
        "std::allocator<UserRenderPass::UserPassData> >&, "
        "std::shared_ptr<QSSGRhiRenderableTextureV2>)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def prepareTopLevelPass(*__, **_) -> Never:
    """
    Qt's 'void UserRenderPass::prepareTopLevelPass(QSSGRenderer &renderer,
    QSSGLayerRenderData &data, QSSGRenderUserPass *passNode)': leans on
    'UserRenderPass::preparePassImpl(QSSGRenderer&, QSSGLayerRenderData&,
    QSSGRenderUserPass*, std::vector<UserRenderPass::UserPassData,
    std::allocator<UserRenderPass::UserPassData> >&,
    std::shared_ptr<QSSGRhiRenderableTextureV2>)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'UserRenderPass.prepareTopLevelPass' has no cute function yet. "
        "Qt's 'void UserRenderPass::prepareTopLevelPass(QSSGRenderer "
        "&renderer, QSSGLayerRenderData &data, QSSGRenderUserPass "
        "*passNode)': leans on "
        "'UserRenderPass::preparePassImpl(QSSGRenderer&, "
        "QSSGLayerRenderData&, QSSGRenderUserPass*, "
        "std::vector<UserRenderPass::UserPassData, "
        "std::allocator<UserRenderPass::UserPassData> >&, "
        "std::shared_ptr<QSSGRhiRenderableTextureV2>)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
