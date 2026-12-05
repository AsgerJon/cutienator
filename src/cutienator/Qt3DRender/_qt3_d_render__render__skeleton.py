"""
Qt3DRender::Render::Skeleton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/skeleton_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::Skeleton to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from ..QtGui import QMatrix4x4

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Skeleton(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Skeleton: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Skeleton.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Skeleton is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Skeleton that has a ritual and
  that Python can call so far, 22 names in all: 'setSkeletonManager',
  'skeletonManager', 'setJointManager', 'jointManager', 'cleanup',
  'syncFromFrontEnd', 'setStatus', 'status', 'source', 'dataType',
  'createJoints', 'setName', 'name', 'jointCount', 'joints', 'jointNames',
  'localPoses', 'rootJointId', 'calculateSkinningMatrixPalette', 'clearData',
  'setSkeletonData', 'skeletonData'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's Qt3DRender::Render::Skeleton that
  Python can read are attributes, 10 in all: 'm_skinningPalette', 'm_source',
  'm_status', 'm_createJoints', 'm_rootJointId', 'm_dataType', 'm_name',
  'm_skeletonData', 'm_skeletonManager', 'm_jointManager'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Qt3DRender::Render::Skeleton::setLocalPose(HJoint jointHandle,
    const Qt3DCore::Sqt &localPose)': takes a type Python has no way to hand
    over yet.
  - Qt's 'SkeletonData Qt3DRender::Render::Skeleton::skeletonData()': takes
    in Python what 'const SkeletonData
    &Qt3DRender::Render::Skeleton::skeletonData() const' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Skeleton is created at the first use, not by
    'Qt3DRender::Render::Skeleton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Skeleton.
  - Each name of Qt's Qt3DRender::Render::Skeleton that has no cute function
    yet, 'setLocalPose', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside Qt3DRender::Render::Skeleton, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SkeletonDataType(CuteNum):
    """
    The enum 'Qt3DRender::Render::Skeleton::SkeletonDataType' of Qt, with the
    3 names Qt gives in it.
    """

    Unknown = Kee[int](0)
    File = Kee[int](1)
    Data = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Skeleton'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Skeleton, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_skinningPalette = Field()
  m_source = Field()
  m_status = Field()
  m_createJoints = Field()
  m_rootJointId = Field()
  m_dataType = Field()
  m_name = Field()
  m_skeletonData = Field()
  m_skeletonManager = Field()
  m_jointManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skinningPalette.GET
  def _getM_skinningPalette(self) -> QList[QMatrix4x4]:
    """
    Reads Qt's data member 'QVector<QMatrix4x4>
    Qt3DRender::Render::Skeleton::m_skinningPalette' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Skeleton. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<QMatrix4x4>
    #      Qt3DRender::Render::Skeleton::m_skinningPalette
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton17m_skinningPalette',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteInside(address, self)

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DRender::Render::Skeleton::m_source' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::Skeleton. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DRender::Render::Skeleton::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DCore.QSkeletonLoader.Status:
    """
    Reads Qt's data member 'Qt3DCore::QSkeletonLoader::Status
    Qt3DRender::Render::Skeleton::m_status'.
    """
    #  reads the data member Qt3DCore::QSkeletonLoader::Status
    #      Qt3DRender::Render::Skeleton::m_status
    return Qt3DCore.QSkeletonLoader.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton8m_status',
    ))

  @m_createJoints.GET
  def _getM_createJoints(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Skeleton::m_createJoints'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Skeleton::m_createJoints
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton14m_createJoints',
    )

  @m_rootJointId.GET
  def _getM_rootJointId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Skeleton::m_rootJointId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Skeleton. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Skeleton::m_rootJointId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton13m_rootJointId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_dataType.GET
  def _getM_dataType(self) -> SkeletonDataType:
    """
    Reads Qt's data member 'Qt3DRender::Render::Skeleton::SkeletonDataType
    Qt3DRender::Render::Skeleton::m_dataType'.
    """
    #  reads the data member SkeletonDataType
    #      Qt3DRender::Render::Skeleton::m_dataType
    return Skeleton.SkeletonDataType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton10m_dataType',
    ))

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::Render::Skeleton::m_name'.
    """
    #  reads the data member QString Qt3DRender::Render::Skeleton::m_name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton6m_name',
    )

  @m_skeletonData.GET
  def _getM_skeletonData(self) -> Qt3DRender.Render.SkeletonData:
    """
    Reads Qt's data member 'Qt3DRender::Render::SkeletonData
    Qt3DRender::Render::Skeleton::m_skeletonData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Skeleton. It keeps this object alive while it is
    held.
    """
    #  reads the data member SkeletonData
    #      Qt3DRender::Render::Skeleton::m_skeletonData
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton14m_skeletonData',
    )
    return Qt3DRender.Render.SkeletonData._cuteInside(address, self)

  @m_skeletonManager.GET
  def _getM_skeletonManager(
      self,
  ) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::Skeleton::m_skeletonManager'.
    """
    #  reads the data member SkeletonManager *
    #      Qt3DRender::Render::Skeleton::m_skeletonManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton17m_skeletonManager',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  @m_jointManager.GET
  def _getM_jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::Skeleton::m_jointManager'.
    """
    #  reads the data member JointManager *
    #      Qt3DRender::Render::Skeleton::m_jointManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render8Skeleton14m_jointManager',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  def skeletonManager(self) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Calls Qt's 'SkeletonManager
    *Qt3DRender::Render::Skeleton::skeletonManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#skeletonManager

    Returns
    -------

    Optional[Qt3DRender.Render.SkeletonManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  SkeletonManager *Qt3DRender::Render::Skeleton::skeletonManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton15skeletonManagerEv',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  def jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Calls Qt's 'JointManager *Qt3DRender::Render::Skeleton::jointManager()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#jointManager

    Returns
    -------

    Optional[Qt3DRender.Render.JointManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  JointManager *Qt3DRender::Render::Skeleton::jointManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton12jointManagerEv',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  def status(self) -> Qt3DCore.QSkeletonLoader.Status:
    """
    Calls Qt's 'Qt3DCore::QSkeletonLoader::Status
    Qt3DRender::Render::Skeleton::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#status

    Returns
    -------

    Qt3DCore.QSkeletonLoader.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.QSkeletonLoader.Status(number)' gives.
    """
    #  Qt3DCore::QSkeletonLoader::Status
    #      Qt3DRender::Render::Skeleton::status() const
    return Qt3DCore.QSkeletonLoader.Status(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton6statusEv',
    ))

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl Qt3DRender::Render::Skeleton::source() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl Qt3DRender::Render::Skeleton::source() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton6sourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def dataType(self) -> SkeletonDataType:
    """
    Calls Qt's 'SkeletonDataType Qt3DRender::Render::Skeleton::dataType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#dataType

    Returns
    -------

    SkeletonDataType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SkeletonDataType(number)'
      gives.
    """
    #  SkeletonDataType Qt3DRender::Render::Skeleton::dataType() const
    return Skeleton.SkeletonDataType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton8dataTypeEv',
    ))

  def createJoints(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Skeleton::createJoints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#createJoints
    """
    #  bool Qt3DRender::Render::Skeleton::createJoints() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton12createJointsEv',
    )

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::Render::Skeleton::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::Render::Skeleton::name() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton4nameEv',
    )

  def jointCount(self) -> int:
    """
    Calls Qt's 'qsizetype Qt3DRender::Render::Skeleton::jointCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#jointCount
    """
    #  qsizetype Qt3DRender::Render::Skeleton::jointCount() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton10jointCountEv',
    )

  def joints(self) -> QList[Qt3DRender.Render.JointInfo]:
    """
    Calls Qt's 'QVector<JointInfo> Qt3DRender::Render::Skeleton::joints()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#joints

    Returns
    -------

    QList[Qt3DRender.Render.JointInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<JointInfo> Qt3DRender::Render::Skeleton::joints() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton6jointsEv',
    )
    return QList[Qt3DRender.Render.JointInfo]._cuteOwning(address)

  def jointNames(self) -> QStringList:
    """
    Calls Qt's 'QVector<QString> Qt3DRender::Render::Skeleton::jointNames()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#jointNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<QString> Qt3DRender::Render::Skeleton::jointNames() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton10jointNamesEv',
    )
    return QStringList._cuteOwning(address)

  def localPoses(self) -> QList[Qt3DCore.Sqt]:
    """
    Calls Qt's 'QVector<Qt3DCore::Sqt>
    Qt3DRender::Render::Skeleton::localPoses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#localPoses

    Returns
    -------

    QList[Qt3DCore.Sqt]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<Qt3DCore::Sqt> Qt3DRender::Render::Skeleton::localPoses()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton10localPosesEv',
    )
    return QList[Qt3DCore.Sqt]._cuteOwning(address)

  def rootJointId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId Qt3DRender::Render::Skeleton::rootJointId()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#rootJointId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::Skeleton::rootJointId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton11rootJointIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def skeletonData(self) -> Qt3DRender.Render.SkeletonData:
    """
    Calls Qt's 'const SkeletonData
    &Qt3DRender::Render::Skeleton::skeletonData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#skeletonData

    Returns
    -------

    Qt3DRender.Render.SkeletonData
      A new cute Qt3DRender::Render::SkeletonData around the copy Qt gave
      back. Python owns it.
    """
    #  const SkeletonData &Qt3DRender::Render::Skeleton::skeletonData() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render8Skeleton12skeletonDataEv',
    )
    return Qt3DRender.Render.SkeletonData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skinningPalette.SET
  def _setM_skinningPalette(self, value: QList[QMatrix4x4]) -> None:
    """
    Writes Qt's data member 'QVector<QMatrix4x4>
    Qt3DRender::Render::Skeleton::m_skinningPalette'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if isinstance(value, (list, tuple)):
      value = QList[QMatrix4x4](value)
    if not isinstance(value, QList[QMatrix4x4]):
      raise TypeException('m_skinningPalette', value, QList[QMatrix4x4])
    #  writes the data member QVector<QMatrix4x4>
    #      Qt3DRender::Render::Skeleton::m_skinningPalette
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton17m_skinningPalette',
        self._valueOf(value),
    )

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl Qt3DRender::Render::Skeleton::m_source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl Qt3DRender::Render::Skeleton::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton8m_source',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DCore.QSkeletonLoader.Status) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QSkeletonLoader::Status
    Qt3DRender::Render::Skeleton::m_status'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QSkeletonLoader.Status):
      raise TypeException('m_status', value, Qt3DCore.QSkeletonLoader.Status)
    #  writes the data member Qt3DCore::QSkeletonLoader::Status
    #      Qt3DRender::Render::Skeleton::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton8m_status', value.value,
    )

  @m_createJoints.SET
  def _setM_createJoints(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Skeleton::m_createJoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_createJoints', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Skeleton::m_createJoints
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton14m_createJoints', value,
    )

  @m_rootJointId.SET
  def _setM_rootJointId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Skeleton::m_rootJointId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_rootJointId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Skeleton::m_rootJointId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton13m_rootJointId',
        self._valueOf(value),
    )

  @m_dataType.SET
  def _setM_dataType(self, value: SkeletonDataType) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::Skeleton::SkeletonDataType
    Qt3DRender::Render::Skeleton::m_dataType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Skeleton.SkeletonDataType):
      raise TypeException('m_dataType', value, Skeleton.SkeletonDataType)
    #  writes the data member SkeletonDataType
    #      Qt3DRender::Render::Skeleton::m_dataType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton10m_dataType', value.value,
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::Render::Skeleton::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DRender::Render::Skeleton::m_name
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton6m_name', value,
    )

  @m_skeletonData.SET
  def _setM_skeletonData(
      self,
      value: Qt3DRender.Render.SkeletonData,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SkeletonData
    Qt3DRender::Render::Skeleton::m_skeletonData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.SkeletonData):
      raise TypeException(
          'm_skeletonData', value, Qt3DRender.Render.SkeletonData)
    #  writes the data member SkeletonData
    #      Qt3DRender::Render::Skeleton::m_skeletonData
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton14m_skeletonData',
        self._valueOf(value),
    )

  @m_skeletonManager.SET
  def _setM_skeletonManager(
      self,
      value: Qt3DRender.Render.SkeletonManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::Skeleton::m_skeletonManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.SkeletonManager, NoneType)):
      raise TypeException(
          'm_skeletonManager', value, Qt3DRender.Render.SkeletonManager, NoneType)
    #  writes the data member SkeletonManager *
    #      Qt3DRender::Render::Skeleton::m_skeletonManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton17m_skeletonManager',
        self._addressOf(value),
    )

  @m_jointManager.SET
  def _setM_jointManager(
      self,
      value: Qt3DRender.Render.JointManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::Skeleton::m_jointManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.JointManager, NoneType)):
      raise TypeException(
          'm_jointManager', value, Qt3DRender.Render.JointManager, NoneType)
    #  writes the data member JointManager *
    #      Qt3DRender::Render::Skeleton::m_jointManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render8Skeleton14m_jointManager',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.SkeletonManager'])
  @overload(NoneType)
  def setSkeletonManager(
      self,
      skeletonManager: Optional[Qt3DRender.Render.SkeletonManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Skeleton::setSkeletonManager(SkeletonManager
    *skeletonManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#setSkeletonManager

    Parameters
    ----------

    skeletonManager : Optional[Qt3DRender.Render.SkeletonManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::Skeleton::setSkeletonManager(SkeletonManager
    #      *skeletonManager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton18setSkeletonManagerEPNS0_15S'
        'keletonManagerE',
        self._addressOf(skeletonManager),
    )

  @overload(WAIT['Qt3DRender.Render.JointManager'])
  @overload(NoneType)
  def setJointManager(
      self,
      jointManager: Optional[Qt3DRender.Render.JointManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Skeleton::setJointManager(JointManager
    *jointManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#setJointManager

    Parameters
    ----------

    jointManager : Optional[Qt3DRender.Render.JointManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::Skeleton::setJointManager(JointManager
    #      *jointManager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton15setJointManagerEPNS0_12Join'
        'tManagerE',
        self._addressOf(jointManager),
    )

  @overload(Qt3DCore.QSkeletonLoader.Status)
  def setStatus(self, status: Qt3DCore.QSkeletonLoader.Status) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Skeleton::setStatus(Qt3DCore::QSkeletonLoader::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#setStatus

    Parameters
    ----------

    status : Qt3DCore.QSkeletonLoader.Status
      Passed on as its number.
    """
    #  void Qt3DRender::Render::Skeleton::setStatus(Qt3DCore::
    #      QSkeletonLoader::Status status)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton9setStatusEN8Qt3DCore15QSkele'
        'tonLoader6StatusE',
        status.value,
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Skeleton::setName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::Render::Skeleton::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton7setNameERK7QString', name,
    )

  @overload(WAIT['Qt3DRender.Render.SkeletonData'])
  def setSkeletonData(self, data: Qt3DRender.Render.SkeletonData) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Skeleton::setSkeletonData(const
    SkeletonData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#setSkeletonData

    Parameters
    ----------

    data : Qt3DRender.Render.SkeletonData
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::SkeletonData, which stays Python's own.
    """
    #  void Qt3DRender::Render::Skeleton::setSkeletonData(const SkeletonData
    #      &data)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton15setSkeletonDataERKNS0_12Ske'
        'letonDataE',
        self._valueOf(data),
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
    'Qt3DRender::Render::Skeleton::Skeleton()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#Skeleton
    """
    #  Qt3DRender::Render::Skeleton::Skeleton()
    self._noteCreation(Skeleton, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render8SkeletonC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Skeleton::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#cleanup
    """
    #  void Qt3DRender::Render::Skeleton::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render8Skeleton7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Skeleton::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Skeleton::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render8Skeleton16syncFromFrontEndEPKN8Qt3DCo'
        're5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render8Skeleton16syncFromFrontEndEPKN8'
          'Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def calculateSkinningMatrixPalette(self) -> QList[QMatrix4x4]:
    """
    Calls Qt's 'QVector<QMatrix4x4>
    Qt3DRender::Render::Skeleton::calculateSkinningMatrixPalette()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html

    Returns
    -------

    QList[QMatrix4x4]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<QMatrix4x4>
    #      Qt3DRender::Render::Skeleton::calculateSkinningMatrixPalette()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render8Skeleton30calculateSkinningMatrixPale'
        'tteEv',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteOwning(address)

  def clearData(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Skeleton::clearData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeleton.html#clearData
    """
    #  void Qt3DRender::Render::Skeleton::clearData()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render8Skeleton9clearDataEv')

  @staticmethod
  def setLocalPose(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Render::Skeleton::setLocalPose(HJoint jointHandle,
    const Qt3DCore::Sqt &localPose)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.Skeleton.setLocalPose' has no cute function "
        "yet. Qt's 'void Qt3DRender::Render::Skeleton::setLocalPose(HJoint "
        "jointHandle, const Qt3DCore::Sqt &localPose)': takes a type Python "
        "has no way to hand over yet.")
