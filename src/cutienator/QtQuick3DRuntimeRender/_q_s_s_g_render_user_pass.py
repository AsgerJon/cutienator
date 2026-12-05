"""
QSSGRenderUserPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderUserPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QRhiTextureRenderTarget
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGRenderContextInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderUserPass(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderUserPass: a plain Python object standing in
  front of one C++ QSSGRenderUserPass.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's QSSGRenderUserPass
  is built on Qt's QSSGRenderGraphObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderUserPass that has a ritual and that Python
  can call so far, 7 names in all: 'isDirty', 'markDirty', 'clearDirty',
  'isReady', 'finalizeShaders', 'setDependencyIndex', 'resetCommands'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderUserPass that Python can read are attributes, 13 in all:
  'commands', 'key', 'clearColor', 'renderTargetFlags', 'materialMode',
  'overrideMaterial', 'shaderAugmentation', 'depthStencilClearValue',
  'passMode', 'role', 'm_dirtyFlags', 'm_state', 'm_dependencyIndex'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderUserPass::~QSSGRenderUserPass()': the destructor: Python
    never removes a C++ QSSGRenderUserPass.

  What to expect
  --------------

  - The C++ QSSGRenderUserPass is created at the first use, not by
    'QSSGRenderUserPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderUserPass.
  """

  #  The enums Qt writes inside QSSGRenderUserPass, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderUserPass::DirtyFlag' of Qt, with the 1 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    ShaderDirty = Kee[int](1)

  class MaterialModes(CuteNum):
    """
    The enum 'QSSGRenderUserPass::MaterialModes' of Qt, with the 3 names Qt
    gives in it.
    """

    OriginalMaterial = Kee[int](0)
    AugmentMaterial = Kee[int](1)
    OverrideMaterial = Kee[int](2)

  class PassModes(CuteNum):
    """
    The enum 'QSSGRenderUserPass::PassModes' of Qt, with the 4 names Qt gives
    in it.
    """

    UserPass = Kee[int](0)
    SkyboxPass = Kee[int](1)
    Item2DPass = Kee[int](2)
    InfiniteGridPass = Kee[int](3)

  class Role(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderUserPass::Role' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    TopLevel = Kee[int](0)
    SubPass = Kee[int](1)

  class State(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderUserPass::State' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    Ready = Kee[int](1)
    Error = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderUserPass'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderUserPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  commands = Field()
  key = Field()
  clearColor = Field()
  renderTargetFlags = Field()
  materialMode = Field()
  overrideMaterial = Field()
  shaderAugmentation = Field()
  depthStencilClearValue = Field()
  passMode = Field()
  role = Field()
  m_dirtyFlags = Field()
  m_state = Field()
  m_dependencyIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commands.GET
  def _getCommands(self) -> QList[QSSGCommand]:
    """
    Reads Qt's data member 'QVector<QSSGCommand *>
    QSSGRenderUserPass::commands' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderUserPass. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGCommand *>
    #      QSSGRenderUserPass::commands
    address = self.uglySide.call('ritual_get_18QSSGRenderUserPass8commands')
    from . import QSSGCommand
    return QList[QSSGCommand]._cuteInside(address, self)

  @key.GET
  def _getKey(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRenderUserPass::key'.
    """
    #  reads the data member QString QSSGRenderUserPass::key
    return self.uglySide.call('ritual_get_18QSSGRenderUserPass3key')

  @clearColor.GET
  def _getClearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSSGRenderUserPass::clearColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderUserPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QSSGRenderUserPass::clearColor
    address = self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass10clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @renderTargetFlags.GET
  def _getRenderTargetFlags(self) -> QRhiTextureRenderTarget.Flags:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget::Flags
    QSSGRenderUserPass::renderTargetFlags'.
    """
    #  reads the data member QRhiTextureRenderTarget::Flags
    #      QSSGRenderUserPass::renderTargetFlags
    return QRhiTextureRenderTarget.Flags(self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass17renderTargetFlags',
    ))

  @materialMode.GET
  def _getMaterialMode(self) -> MaterialModes:
    """
    Reads Qt's data member 'QSSGRenderUserPass::MaterialModes
    QSSGRenderUserPass::materialMode'.
    """
    #  reads the data member MaterialModes QSSGRenderUserPass::materialMode
    return QSSGRenderUserPass.MaterialModes(self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass12materialMode',
    ))

  @overrideMaterial.GET
  def _getOverrideMaterial(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderUserPass::overrideMaterial'.
    """
    #  reads the data member QSSGRenderGraphObject *
    #      QSSGRenderUserPass::overrideMaterial
    address = self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass16overrideMaterial',
    )
    return QSSGRenderGraphObject._cuteAt(address)

  @shaderAugmentation.GET
  def _getShaderAugmentation(self) -> QSSGUserShaderAugmentation:
    """
    Reads Qt's data member 'QSSGUserShaderAugmentation
    QSSGRenderUserPass::shaderAugmentation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderUserPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGUserShaderAugmentation
    #      QSSGRenderUserPass::shaderAugmentation
    address = self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass18shaderAugmentation',
    )
    from . import QSSGUserShaderAugmentation
    return QSSGUserShaderAugmentation._cuteInside(address, self)

  @depthStencilClearValue.GET
  def _getDepthStencilClearValue(self) -> QRhiDepthStencilClearValue:
    """
    Reads Qt's data member 'QRhiDepthStencilClearValue
    QSSGRenderUserPass::depthStencilClearValue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderUserPass. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiDepthStencilClearValue
    #      QSSGRenderUserPass::depthStencilClearValue
    address = self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass22depthStencilClearValue',
    )
    from ..QtGui import QRhiDepthStencilClearValue
    return QRhiDepthStencilClearValue._cuteInside(address, self)

  @passMode.GET
  def _getPassMode(self) -> PassModes:
    """
    Reads Qt's data member 'QSSGRenderUserPass::PassModes
    QSSGRenderUserPass::passMode'.
    """
    #  reads the data member PassModes QSSGRenderUserPass::passMode
    return QSSGRenderUserPass.PassModes(self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass8passMode',
    ))

  @role.GET
  def _getRole(self) -> Role:
    """
    Reads Qt's data member 'QSSGRenderUserPass::Role
    QSSGRenderUserPass::role'.
    """
    #  reads the data member Role QSSGRenderUserPass::role
    return QSSGRenderUserPass.Role(self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass4role',
    ))

  @m_dirtyFlags.GET
  def _getM_dirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderUserPass::FlagT
    QSSGRenderUserPass::m_dirtyFlags'.
    """
    #  reads the data member FlagT QSSGRenderUserPass::m_dirtyFlags
    return self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass12m_dirtyFlags',
    )

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'QSSGRenderUserPass::State
    QSSGRenderUserPass::m_state'.
    """
    #  reads the data member State QSSGRenderUserPass::m_state
    return QSSGRenderUserPass.State(self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass7m_state',
    ))

  @m_dependencyIndex.GET
  def _getM_dependencyIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderUserPass::m_dependencyIndex'.
    """
    #  reads the data member quint32 QSSGRenderUserPass::m_dependencyIndex
    return self.uglySide.call(
        'ritual_get_18QSSGRenderUserPass17m_dependencyIndex',
    )

  @overload(DirtyFlag)
  def isDirty(self, flag: DirtyFlag) -> bool:
    """
    Calls Qt's 'bool QSSGRenderUserPass::isDirty(DirtyFlag flag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderuserpass.html#isDirty

    Parameters
    ----------

    flag : DirtyFlag
      Passed on as its number.
    """
    #  bool QSSGRenderUserPass::isDirty(DirtyFlag flag) const
    return self.uglySide.call(
        'ritual_ZNK18QSSGRenderUserPass7isDirtyENS_9DirtyFlagE', flag.value,
    )

  def isReady(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderUserPass::isReady() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderuserpass.html#isReady
    """
    #  bool QSSGRenderUserPass::isReady() const
    return self.uglySide.call('ritual_ZNK18QSSGRenderUserPass7isReadyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commands.SET
  def _setCommands(self, value: QList[QSSGCommand]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGCommand *>
    QSSGRenderUserPass::commands'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGCommand
    if isinstance(value, (list, tuple)):
      value = QList[QSSGCommand](value)
    if not isinstance(value, QList[QSSGCommand]):
      raise TypeException('commands', value, QList[QSSGCommand])
    #  writes the data member QVector<QSSGCommand *>
    #      QSSGRenderUserPass::commands
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass8commands', self._valueOf(value),
    )

  @key.SET
  def _setKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRenderUserPass::key'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('key', value, str)
    #  writes the data member QString QSSGRenderUserPass::key
    self.uglySide.call('ritual_set_18QSSGRenderUserPass3key', value)

  @clearColor.SET
  def _setClearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSSGRenderUserPass::clearColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('clearColor', value, QColor)
    #  writes the data member QColor QSSGRenderUserPass::clearColor
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass10clearColor', self._valueOf(value),
    )

  @renderTargetFlags.SET
  def _setRenderTargetFlags(
      self,
      value: QRhiTextureRenderTarget.Flags,
  ) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget::Flags
    QSSGRenderUserPass::renderTargetFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTextureRenderTarget.Flags):
      raise TypeException(
          'renderTargetFlags', value, QRhiTextureRenderTarget.Flags)
    #  writes the data member QRhiTextureRenderTarget::Flags
    #      QSSGRenderUserPass::renderTargetFlags
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass17renderTargetFlags', value.value,
    )

  @materialMode.SET
  def _setMaterialMode(self, value: MaterialModes) -> None:
    """
    Writes Qt's data member 'QSSGRenderUserPass::MaterialModes
    QSSGRenderUserPass::materialMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderUserPass.MaterialModes):
      raise TypeException(
          'materialMode', value, QSSGRenderUserPass.MaterialModes)
    #  writes the data member MaterialModes QSSGRenderUserPass::materialMode
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass12materialMode', value.value,
    )

  @overrideMaterial.SET
  def _setOverrideMaterial(self, value: QSSGRenderGraphObject) -> None:
    """
    Writes Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderUserPass::overrideMaterial'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderGraphObject, NoneType)):
      raise TypeException(
          'overrideMaterial', value, QSSGRenderGraphObject, NoneType)
    #  writes the data member QSSGRenderGraphObject *
    #      QSSGRenderUserPass::overrideMaterial
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass16overrideMaterial',
        self._addressOf(value),
    )

  @shaderAugmentation.SET
  def _setShaderAugmentation(
      self,
      value: QSSGUserShaderAugmentation,
  ) -> None:
    """
    Writes Qt's data member 'QSSGUserShaderAugmentation
    QSSGRenderUserPass::shaderAugmentation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGUserShaderAugmentation
    if not isinstance(value, QSSGUserShaderAugmentation):
      raise TypeException(
          'shaderAugmentation', value, QSSGUserShaderAugmentation)
    #  writes the data member QSSGUserShaderAugmentation
    #      QSSGRenderUserPass::shaderAugmentation
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass18shaderAugmentation',
        self._valueOf(value),
    )

  @depthStencilClearValue.SET
  def _setDepthStencilClearValue(
      self,
      value: QRhiDepthStencilClearValue,
  ) -> None:
    """
    Writes Qt's data member 'QRhiDepthStencilClearValue
    QSSGRenderUserPass::depthStencilClearValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiDepthStencilClearValue
    if not isinstance(value, QRhiDepthStencilClearValue):
      raise TypeException(
          'depthStencilClearValue', value, QRhiDepthStencilClearValue)
    #  writes the data member QRhiDepthStencilClearValue
    #      QSSGRenderUserPass::depthStencilClearValue
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass22depthStencilClearValue',
        self._valueOf(value),
    )

  @passMode.SET
  def _setPassMode(self, value: PassModes) -> None:
    """
    Writes Qt's data member 'QSSGRenderUserPass::PassModes
    QSSGRenderUserPass::passMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderUserPass.PassModes):
      raise TypeException('passMode', value, QSSGRenderUserPass.PassModes)
    #  writes the data member PassModes QSSGRenderUserPass::passMode
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass8passMode', value.value,
    )

  @role.SET
  def _setRole(self, value: Role) -> None:
    """
    Writes Qt's data member 'QSSGRenderUserPass::Role
    QSSGRenderUserPass::role'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderUserPass.Role):
      raise TypeException('role', value, QSSGRenderUserPass.Role)
    #  writes the data member Role QSSGRenderUserPass::role
    self.uglySide.call('ritual_set_18QSSGRenderUserPass4role', value.value)

  @m_dirtyFlags.SET
  def _setM_dirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderUserPass::FlagT
    QSSGRenderUserPass::m_dirtyFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyFlags', value, int)
    #  writes the data member FlagT QSSGRenderUserPass::m_dirtyFlags
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass12m_dirtyFlags', value,
    )

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'QSSGRenderUserPass::State
    QSSGRenderUserPass::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderUserPass.State):
      raise TypeException('m_state', value, QSSGRenderUserPass.State)
    #  writes the data member State QSSGRenderUserPass::m_state
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass7m_state', value.value,
    )

  @m_dependencyIndex.SET
  def _setM_dependencyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderUserPass::m_dependencyIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dependencyIndex', value, int)
    #  writes the data member quint32 QSSGRenderUserPass::m_dependencyIndex
    self.uglySide.call(
        'ritual_set_18QSSGRenderUserPass17m_dependencyIndex', value,
    )

  @overload(int)
  def setDependencyIndex(self, index: int) -> None:
    """
    Calls Qt's 'void QSSGRenderUserPass::setDependencyIndex(quint32 index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderuserpass.html#setDependencyIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QSSGRenderUserPass::setDependencyIndex(quint32 index)
    self.uglySide.call(
        'ritual_ZN18QSSGRenderUserPass18setDependencyIndexEj', index,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderUserPass::QSSGRenderUserPass()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderuserpass.html#QSSGRenderUserPass
    """
    #  QSSGRenderUserPass::QSSGRenderUserPass()
    self._noteCreation(QSSGRenderUserPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGRenderUserPassC1Ev',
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

  @overload(DirtyFlag)
  def markDirty(self, flag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderUserPass::markDirty(DirtyFlag flag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderuserpass.html#markDirty

    Parameters
    ----------

    flag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderUserPass::markDirty(DirtyFlag flag)
    self.uglySide.call(
        'ritual_ZN18QSSGRenderUserPass9markDirtyENS_9DirtyFlagE', flag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, flag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderUserPass::clearDirty(DirtyFlag flag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderuserpass.html#clearDirty

    Parameters
    ----------

    flag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderUserPass::clearDirty(DirtyFlag flag)
    self.uglySide.call(
        'ritual_ZN18QSSGRenderUserPass10clearDirtyENS_9DirtyFlagE',
        flag.value,
    )

  @overload(QSSGRenderContextInterface)
  def finalizeShaders(self, ctx: QSSGRenderContextInterface) -> None:
    """
    Calls Qt's 'void QSSGRenderUserPass::finalizeShaders(const
    QSSGRenderContextInterface &ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderuserpass.html#finalizeShaders

    Parameters
    ----------

    ctx : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderUserPass::finalizeShaders(const
    #      QSSGRenderContextInterface &ctx)
    self.uglySide.call(
        'ritual_ZN18QSSGRenderUserPass15finalizeShadersERK26QSSGRenderConte'
        'xtInterface',
        self._addressOf(ctx),
    )

  def resetCommands(self) -> None:
    """
    Calls Qt's 'void QSSGRenderUserPass::resetCommands()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderuserpass.html#resetCommands
    """
    #  void QSSGRenderUserPass::resetCommands()
    self.uglySide.call('ritual_ZN18QSSGRenderUserPass13resetCommandsEv')


#  Qt's 'QList<QSSGRenderUserPass *>': the list of QSSGRenderUserPass, which
#  'QList[QSSGRenderUserPass]' gives. It is made here, so that there is one
#  as soon as there can be a QSSGRenderUserPass.
QList.createSpecialization(
    QSSGRenderUserPass, 'address',
    make='ritual_list_make_QSSGRenderUserPass_ptr',
    add='ritual_list_add_QSSGRenderUserPass_ptr',
    size='ritual_list_size_QSSGRenderUserPass_ptr',
    at='ritual_list_at_QSSGRenderUserPass_ptr',
    drop='ritual_list_drop_QSSGRenderUserPass_ptr',
)
