"""
QSSGRenderNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendernode_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderNode to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QMatrix4x4, QQuaternion, QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
  from . import QSSGBufferManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQuaternion = WAIT['QQuaternion']
  QSSGBufferManager = WAIT['QSSGBufferManager']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderNode(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderNode: a plain Python object standing in
  front of one C++ QSSGRenderNode.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's QSSGRenderNode is
  built on Qt's QSSGRenderGraphObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderNode that has a ritual and that Python can
  call so far, 17 names in all: 'markDirty', 'clearDirty', 'isDirty',
  'setState', 'getLocalState', 'getGlobalState', 'addChild', 'removeChild',
  'removeFromGraph', 'calculateTransformMatrix', 'getBounds',
  'getChildBounds', 'getGlobalPos', 'getDirection',
  'getScalingCorrectDirection', 'calculateMVP', 'signedSquared'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderNode that Python can read are attributes, 12 in all: 'pivot',
  'staticFlags', 'localOpacity', 'flags', 'localTransform', 'rootNodeRef',
  'parent', 'nextSibling', 'previousSibling', 'instanceRoot', 'tag',
  'debugObjectName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderNode::~QSSGRenderNode()': the destructor: Python never
    removes a C++ QSSGRenderNode.
  - Qt's 'void QSSGRenderNode::calculateNormalMatrix(const QMatrix4x4
    &globalTransform, QMatrix3x3 &outNormalMatrix)': names 'QMatrix3x3',
    which has no cute class yet.
  - Qt's 'void QSSGRenderNode::calculateMVPAndNormalMatrix(const QMatrix4x4
    &globalTransfor, const QMatrix4x4 &inViewProjection, QMatrix4x4 &outMVP,
    QMatrix3x3 &outNormalMatrix)': names 'QMatrix3x3', which has no cute
    class yet.
  - Qt's 'writes the data member QSSGRenderRoot **
    QSSGRenderNode::rootNodeRef': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QSSGRenderNode is created at the first use, not by
    'QSSGRenderNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderNode.
  - Each name of Qt's QSSGRenderNode that has no cute function yet,
    'calculateMVPAndNormalMatrix', 'calculateNormalMatrix', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGRenderNode, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderNode::DirtyFlag' of Qt, with the 11 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    TransformDirty = Kee[int](64)
    OpacityDirty = Kee[int](128)
    ActiveDirty = Kee[int](256)
    PickableDirty = Kee[int](512)
    TagDirty = Kee[int](1024)
    ImportDirty = Kee[int](2048)
    SubNodeDirty = Kee[int](4096)
    StickyDirty = Kee[int](8192)
    GlobalValuesDirty = Kee[int](3008)
    SubtreeUpdateMask = Kee[int](11200)
    DirtyMask = Kee[int](7104)

  class GlobalState(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderNode::GlobalState' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Active = Kee[int](8)
    Pickable = Kee[int](16)
    Imported = Kee[int](32)

  class LocalState(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderNode::LocalState' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Active = Kee[int](1)
    Pickable = Kee[int](2)
    Imported = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVector3D, QVector3D, QVector3D, QQuaternion)
  def calculateTransformMatrix(
      position: QVector3D,
      scale: QVector3D,
      pivot: QVector3D,
      rotation: QQuaternion,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGRenderNode::calculateTransformMatrix(QVector3D
    position, QVector3D scale, QVector3D pivot, QQuaternion rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendernode.html#calculateTransformMatrix

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    pivot : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGRenderNode::calculateTransformMatrix(QVector3D
    #      position, QVector3D scale, QVector3D pivot, QQuaternion rotation)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode24calculateTransformMatrixE9QVector3DS0_S'
        '0_11QQuaternion',
        CuteMixin._valueOf(position), CuteMixin._valueOf(scale),
        CuteMixin._valueOf(pivot), CuteMixin._valueOf(rotation),
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @staticmethod
  @overload(QMatrix4x4)
  def getGlobalPos(globalTransform: QMatrix4x4) -> QVector3D:
    """
    Calls Qt's 'QVector3D QSSGRenderNode::getGlobalPos(const QMatrix4x4
    &globalTransform)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getGlobalPos

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QSSGRenderNode::getGlobalPos(const QMatrix4x4
    #      &globalTransform)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode12getGlobalPosERK10QMatrix4x4',
        CuteMixin._valueOf(globalTransform),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @staticmethod
  @overload(QMatrix4x4)
  def getDirection(globalTransform: QMatrix4x4) -> QVector3D:
    """
    Calls Qt's 'QVector3D QSSGRenderNode::getDirection(const QMatrix4x4
    &globalTransform)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getDirection

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QSSGRenderNode::getDirection(const QMatrix4x4
    #      &globalTransform)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode12getDirectionERK10QMatrix4x4',
        CuteMixin._valueOf(globalTransform),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @staticmethod
  @overload(QMatrix4x4)
  def getScalingCorrectDirection(globalTransform: QMatrix4x4) -> QVector3D:
    """
    Calls Qt's 'QVector3D QSSGRenderNode::getScalingCorrectDirection(const
    QMatrix4x4 &globalTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendernode.html#getScalingCorrectDirection

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QSSGRenderNode::getScalingCorrectDirection(const QMatrix4x4
    #      &globalTransform)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode26getScalingCorrectDirectionERK10QMatrix4'
        'x4',
        CuteMixin._valueOf(globalTransform),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @staticmethod
  @overload(QMatrix4x4, QMatrix4x4, QMatrix4x4)
  def calculateMVP(
      globalTransform: QMatrix4x4,
      inViewProjection: QMatrix4x4,
      outMVP: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::calculateMVP(const QMatrix4x4
    &globalTransform, const QMatrix4x4 &inViewProjection, QMatrix4x4
    &outMVP)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#calculateMVP

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    inViewProjection : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    outMVP : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderNode::calculateMVP(const QMatrix4x4 &globalTransform,
    #      const QMatrix4x4 &inViewProjection, QMatrix4x4 &outMVP)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode12calculateMVPERK10QMatrix4x4S2_RS0_',
        CuteMixin._valueOf(globalTransform),
        CuteMixin._valueOf(inViewProjection), CuteMixin._addressOf(outMVP),
    )

  @staticmethod
  @overload(float)
  def signedSquared(val: float) -> float:
    """
    Calls Qt's 'float QSSGRenderNode::signedSquared(float val)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#signedSquared

    Parameters
    ----------

    val : float
      Passed on as it is.
    """
    #  float QSSGRenderNode::signedSquared(float val)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNode13signedSquaredEf',
        val,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderNode'

  #  What C++ makes a QSSGRenderNode of, unasked, where a QSSGRenderNode is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSSGRenderNode is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderGraphObject.Type',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pivot = Field()
  staticFlags = Field()
  localOpacity = Field()
  flags = Field()
  localTransform = Field()
  rootNodeRef = Field()
  parent = Field()
  nextSibling = Field()
  previousSibling = Field()
  instanceRoot = Field()
  tag = Field()
  debugObjectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pivot.GET
  def _getPivot(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderNode::pivot' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGRenderNode. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D QSSGRenderNode::pivot
    address = self.uglySide.call('ritual_get_14QSSGRenderNode5pivot')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @staticFlags.GET
  def _getStaticFlags(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderNode::staticFlags'.
    """
    #  reads the data member int QSSGRenderNode::staticFlags
    return self.uglySide.call('ritual_get_14QSSGRenderNode11staticFlags')

  @localOpacity.GET
  def _getLocalOpacity(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderNode::localOpacity'.
    """
    #  reads the data member float QSSGRenderNode::localOpacity
    return self.uglySide.call('ritual_get_14QSSGRenderNode12localOpacity')

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderNode::FlagT QSSGRenderNode::flags'.
    """
    #  reads the data member FlagT QSSGRenderNode::flags
    return self.uglySide.call('ritual_get_14QSSGRenderNode5flags')

  @localTransform.GET
  def _getLocalTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderNode::localTransform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderNode. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMatrix4x4 QSSGRenderNode::localTransform
    address = self.uglySide.call(
        'ritual_get_14QSSGRenderNode14localTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @rootNodeRef.GET
  def _getRootNodeRef(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSSGRenderRoot ** QSSGRenderNode::rootNodeRef'.
    """
    #  reads the data member QSSGRenderRoot ** QSSGRenderNode::rootNodeRef
    return self.uglySide.call('ritual_get_14QSSGRenderNode11rootNodeRef')

  @parent.GET
  def _getParent(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode * QSSGRenderNode::parent'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderNode::parent
    address = self.uglySide.call('ritual_get_14QSSGRenderNode6parent')
    return QSSGRenderNode._cuteAt(address)

  @nextSibling.GET
  def _getNextSibling(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode * QSSGRenderNode::nextSibling'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderNode::nextSibling
    address = self.uglySide.call('ritual_get_14QSSGRenderNode11nextSibling')
    return QSSGRenderNode._cuteAt(address)

  @previousSibling.GET
  def _getPreviousSibling(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode *
    QSSGRenderNode::previousSibling'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderNode::previousSibling
    address = self.uglySide.call(
        'ritual_get_14QSSGRenderNode15previousSibling',
    )
    return QSSGRenderNode._cuteAt(address)

  @instanceRoot.GET
  def _getInstanceRoot(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode * QSSGRenderNode::instanceRoot'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderNode::instanceRoot
    address = self.uglySide.call('ritual_get_14QSSGRenderNode12instanceRoot')
    return QSSGRenderNode._cuteAt(address)

  @tag.GET
  def _getTag(self) -> QSSGRenderFlag:
    """
    Reads Qt's data member 'QSSGRenderNodeTag QSSGRenderNode::tag' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderNode. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderNodeTag QSSGRenderNode::tag
    address = self.uglySide.call('ritual_get_14QSSGRenderNode3tag')
    from ..QtQuick3DUtils import QSSGRenderFlag
    return QSSGRenderFlag._cuteInside(address, self)

  @debugObjectName.GET
  def _getDebugObjectName(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRenderNode::debugObjectName'.
    """
    #  reads the data member QString QSSGRenderNode::debugObjectName
    return self.uglySide.call('ritual_get_14QSSGRenderNode15debugObjectName')

  @overload()
  @overload(DirtyFlag)
  def isDirty(self, dirtyFlag: DirtyFlag = DirtyFlag.DirtyMask) -> bool:
    """
    Calls Qt's 'bool QSSGRenderNode::isDirty(DirtyFlag dirtyFlag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#isDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number. May be left out, as in Qt: it is then
      DirtyFlag.DirtyMask.
    """
    #  bool QSSGRenderNode::isDirty(DirtyFlag dirtyFlag) const
    return self.uglySide.call(
        'ritual_ZNK14QSSGRenderNode7isDirtyENS_9DirtyFlagE', dirtyFlag.value,
    )

  @overload(LocalState)
  def getLocalState(self, stateFlag: LocalState) -> bool:
    """
    Calls Qt's 'bool QSSGRenderNode::getLocalState(LocalState stateFlag)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getLocalState

    Parameters
    ----------

    stateFlag : LocalState
      Passed on as its number.
    """
    #  bool QSSGRenderNode::getLocalState(LocalState stateFlag) const
    return self.uglySide.call(
        'ritual_ZNK14QSSGRenderNode13getLocalStateENS_10LocalStateE',
        stateFlag.value,
    )

  @overload(GlobalState)
  def getGlobalState(self, stateFlag: GlobalState) -> bool:
    """
    Calls Qt's 'bool QSSGRenderNode::getGlobalState(GlobalState stateFlag)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getGlobalState

    Parameters
    ----------

    stateFlag : GlobalState
      Passed on as its number.
    """
    #  bool QSSGRenderNode::getGlobalState(GlobalState stateFlag) const
    return self.uglySide.call(
        'ritual_ZNK14QSSGRenderNode14getGlobalStateENS_11GlobalStateE',
        stateFlag.value,
    )

  @overload(QSSGBufferManager)
  @overload(QSSGBufferManager, bool)
  def getBounds(
      self,
      inManager: QSSGBufferManager,
      inIncludeChildren: bool = True,
  ) -> QSSGBounds3:
    """
    Calls Qt's 'QSSGBounds3 QSSGRenderNode::getBounds(QSSGBufferManager
    &inManager, bool inIncludeChildren) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getBounds

    Parameters
    ----------

    inManager : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inIncludeChildren : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QSSGBounds3
      A new cute QSSGBounds3 around the copy Qt gave back. Python owns it.
    """
    #  QSSGBounds3 QSSGRenderNode::getBounds(QSSGBufferManager &inManager,
    #      bool inIncludeChildren) const
    address = self.uglySide.call(
        'ritual_ZNK14QSSGRenderNode9getBoundsER17QSSGBufferManagerb',
        self._addressOf(inManager), inIncludeChildren,
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  @overload(QSSGBufferManager)
  def getChildBounds(self, inManager: QSSGBufferManager) -> QSSGBounds3:
    """
    Calls Qt's 'QSSGBounds3 QSSGRenderNode::getChildBounds(QSSGBufferManager
    &inManager) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#getChildBounds

    Parameters
    ----------

    inManager : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGBounds3
      A new cute QSSGBounds3 around the copy Qt gave back. Python owns it.
    """
    #  QSSGBounds3 QSSGRenderNode::getChildBounds(QSSGBufferManager
    #      &inManager) const
    address = self.uglySide.call(
        'ritual_ZNK14QSSGRenderNode14getChildBoundsER17QSSGBufferManager',
        self._addressOf(inManager),
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pivot.SET
  def _setPivot(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderNode::pivot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('pivot', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderNode::pivot
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode5pivot', self._valueOf(value),
    )

  @staticFlags.SET
  def _setStaticFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderNode::staticFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('staticFlags', value, int)
    #  writes the data member int QSSGRenderNode::staticFlags
    self.uglySide.call('ritual_set_14QSSGRenderNode11staticFlags', value)

  @localOpacity.SET
  def _setLocalOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderNode::localOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('localOpacity', value, int, float)
    #  writes the data member float QSSGRenderNode::localOpacity
    self.uglySide.call('ritual_set_14QSSGRenderNode12localOpacity', value)

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode::FlagT QSSGRenderNode::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member FlagT QSSGRenderNode::flags
    self.uglySide.call('ritual_set_14QSSGRenderNode5flags', value)

  @localTransform.SET
  def _setLocalTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSSGRenderNode::localTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('localTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGRenderNode::localTransform
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode14localTransform', self._valueOf(value),
    )

  @parent.SET
  def _setParent(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode * QSSGRenderNode::parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('parent', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode * QSSGRenderNode::parent
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode6parent', self._addressOf(value),
    )

  @nextSibling.SET
  def _setNextSibling(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode * QSSGRenderNode::nextSibling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('nextSibling', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode * QSSGRenderNode::nextSibling
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode11nextSibling', self._addressOf(value),
    )

  @previousSibling.SET
  def _setPreviousSibling(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode *
    QSSGRenderNode::previousSibling'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('previousSibling', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode *
    #      QSSGRenderNode::previousSibling
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode15previousSibling',
        self._addressOf(value),
    )

  @instanceRoot.SET
  def _setInstanceRoot(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode * QSSGRenderNode::instanceRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('instanceRoot', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode * QSSGRenderNode::instanceRoot
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode12instanceRoot', self._addressOf(value),
    )

  @tag.SET
  def _setTag(self, value: QSSGRenderFlag) -> None:
    """
    Writes Qt's data member 'QSSGRenderNodeTag QSSGRenderNode::tag'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderFlag
    if not isinstance(value, QSSGRenderFlag):
      raise TypeException('tag', value, QSSGRenderFlag)
    #  writes the data member QSSGRenderNodeTag QSSGRenderNode::tag
    self.uglySide.call(
        'ritual_set_14QSSGRenderNode3tag', self._valueOf(value),
    )

  @debugObjectName.SET
  def _setDebugObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRenderNode::debugObjectName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('debugObjectName', value, str)
    #  writes the data member QString QSSGRenderNode::debugObjectName
    self.uglySide.call('ritual_set_14QSSGRenderNode15debugObjectName', value)

  @overload(LocalState)
  @overload(LocalState, bool)
  def setState(self, state: LocalState, on: bool = True) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::setState(LocalState state, bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#setState

    Parameters
    ----------

    state : LocalState
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSSGRenderNode::setState(LocalState state, bool on)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderNode8setStateENS_10LocalStateEb',
        state.value, on,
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
    Notes what was given, for Qt's 'QSSGRenderNode::QSSGRenderNode()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#QSSGRenderNode
    """
    #  QSSGRenderNode::QSSGRenderNode()
    self._noteCreation(QSSGRenderNode, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRenderNodeC1Ev',
    ))

  @overload(QSSGRenderGraphObject.Type)
  @overload(QSSGRenderGraphObject.Type, int)
  def __init__(
      self,
      type: QSSGRenderGraphObject.Type,
      flags: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderNode::QSSGRenderNode(Type type,
    FlagT flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#QSSGRenderNode

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QSSGRenderNode::QSSGRenderNode(Type type, FlagT flags)
    self._noteCreation(QSSGRenderNode, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderNodeC1EN21QSSGRenderGraphObject4TypeEj',
        type.value, flags,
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
  def markDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::markDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#markDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderNode::markDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderNode9markDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::clearDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#clearDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderNode::clearDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderNode10clearDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(THIS)
  def addChild(self, inChild: QSSGRenderNode) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::addChild(QSSGRenderNode &inChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#addChild

    Parameters
    ----------

    inChild : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderNode::addChild(QSSGRenderNode &inChild)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderNode8addChildERS_', self._addressOf(inChild),
    )

  @overload(THIS)
  def removeChild(self, inChild: QSSGRenderNode) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::removeChild(QSSGRenderNode &inChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendernode.html#removeChild

    Parameters
    ----------

    inChild : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderNode::removeChild(QSSGRenderNode &inChild)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderNode11removeChildERS_',
        self._addressOf(inChild),
    )

  def removeFromGraph(self) -> None:
    """
    Calls Qt's 'void QSSGRenderNode::removeFromGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendernode.html#removeFromGraph
    """
    #  void QSSGRenderNode::removeFromGraph()
    self.uglySide.call('ritual_ZN14QSSGRenderNode15removeFromGraphEv')

  @staticmethod
  def calculateMVPAndNormalMatrix(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderNode::calculateMVPAndNormalMatrix(const QMatrix4x4
    &globalTransfor, const QMatrix4x4 &inViewProjection, QMatrix4x4 &outMVP,
    QMatrix3x3 &outNormalMatrix)': names 'QMatrix3x3', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderNode.calculateMVPAndNormalMatrix' has no cute function "
        "yet. Qt's 'void QSSGRenderNode::calculateMVPAndNormalMatrix(const "
        "QMatrix4x4 &globalTransfor, const QMatrix4x4 &inViewProjection, "
        "QMatrix4x4 &outMVP, QMatrix3x3 &outNormalMatrix)': names "
        "'QMatrix3x3', which has no cute class yet.")

  @staticmethod
  def calculateNormalMatrix(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderNode::calculateNormalMatrix(const QMatrix4x4
    &globalTransform, QMatrix3x3 &outNormalMatrix)': names 'QMatrix3x3',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderNode.calculateNormalMatrix' has no cute function yet. "
        "Qt's 'void QSSGRenderNode::calculateNormalMatrix(const QMatrix4x4 "
        "&globalTransform, QMatrix3x3 &outNormalMatrix)': names "
        "'QMatrix3x3', which has no cute class yet.")
