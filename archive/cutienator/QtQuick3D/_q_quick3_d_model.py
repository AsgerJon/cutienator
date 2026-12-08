"""
QQuick3DModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DModel to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject, QObject
from . import QQuick3DNode, QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from ..QtGui import QMatrix4x4, QVector3D
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from . import QQuick3DBakedLightmap, QQuick3DBounds3, QQuick3DGeometry
  from . import QQuick3DInstancing, QQuick3DMaterial, QQuick3DMorphTarget
  from . import QQuick3DSceneManager, QQuick3DSkeleton, QQuick3DSkin
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQuick3DBakedLightmap = WAIT['QQuick3DBakedLightmap']
  QQuick3DGeometry = WAIT['QQuick3DGeometry']
  QQuick3DInstancing = WAIT['QQuick3DInstancing']
  QQuick3DMaterial = WAIT['QQuick3DMaterial']
  QQuick3DMorphTarget = WAIT['QQuick3DMorphTarget']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QQuick3DSkeleton = WAIT['QQuick3DSkeleton']
  QQuick3DSkin = WAIT['QQuick3DSkin']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QUrl = WAIT['QUrl']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DModel(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DModel: a plain Python object standing in
  front of one C++ QQuick3DModel.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DModel is built on
  Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DModel that has a ritual and that Python can
  call so far, 91 names in all: 'metaObject', 'tr', 'source', 'castsShadows',
  'receivesShadows', 'pickable', 'geometry', 'skeleton', 'inverseBindPoses',
  'bounds', 'depthBias', 'instancing', 'instanceRoot', 'receivesReflections',
  'castsReflections', 'skin', 'translateMeshSource', 'isUsedInBakedLighting',
  'lightmapBaseResolution', 'bakedLightmap', 'instancingLodMin',
  'instancingLodMax', 'levelOfDetailBias', 'instancingLodFactor',
  'texelsPerUnit', 'setTexelsPerUnit', 'motionVectorEnabled',
  'motionVectorScale', 'setSource', 'setCastsShadows', 'setReceivesShadows',
  'setPickable', 'setGeometry', 'setSkeleton', 'setInverseBindPoses',
  'setBounds', 'setInstancing', 'setInstanceRoot', 'setDepthBias',
  'setReceivesReflections', 'setCastsReflections', 'setSkin',
  'setUsedInBakedLighting', 'setLightmapBaseResolution', 'setBakedLightmap',
  'setInstancingLodMin', 'setInstancingLodMax', 'setLevelOfDetailBias',
  'setInstancingLodFactor', 'setMotionVectorScale', 'setMotionVectorEnabled',
  'sourceChanged', 'castsShadowsChanged', 'receivesShadowsChanged',
  'pickableChanged', 'geometryChanged', 'skeletonChanged',
  'inverseBindPosesChanged', 'boundsChanged', 'instancingChanged',
  'instanceRootChanged', 'morphTargetsChanged', 'depthBiasChanged',
  'receivesReflectionsChanged', 'castsReflectionsChanged', 'skinChanged',
  'usedInBakedLightingChanged', 'lightmapBaseResolutionChanged',
  'bakedLightmapChanged', 'instancingLodMinChanged',
  'instancingLodMaxChanged', 'instancingLodFactorChanged',
  'levelOfDetailBiasChanged', 'texelsPerUnitChanged',
  'motionVectorEnabledChanged', 'motionVectorScaleChanged',
  'updateSpatialNode', 'markAllDirty', 'itemChange', 'onMaterialDestroyed',
  'onMorphTargetDestroyed', 'markDirty', 'updateSceneManager',
  'qmlAppendMaterial', 'qmlMaterialAt', 'qmlMaterialsCount',
  'qmlClearMaterials', 'qmlAppendMorphTarget', 'qmlMorphTargetAt',
  'qmlMorphTargetsCount', 'qmlClearMorphTargets'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuick3DModel that
  Python can read are attributes, 30 in all: 'm_source', 'm_dirtyAttributes',
  'm_materials', 'm_morphTargets', 'm_geometry', 'm_bounds', 'm_skeleton',
  'm_inverseBindPoses', 'm_instancing', 'm_instanceRoot',
  'm_geometryConnection', 'm_instancingConnection', 'm_depthBias',
  'm_castsShadows', 'm_receivesShadows', 'm_pickable',
  'm_receivesReflections', 'm_castsReflections', 'm_usedInBakedLighting',
  'm_lightmapBaseResolution', 'm_bakedLightmap',
  'm_bakedLightmapSignalConnection', 'm_skin', 'm_instancingLodMin',
  'm_instancingLodMax', 'm_instancingLodFactor', 'm_levelOfDetailBias',
  'm_texelsPerUnit', 'm_motionVectorEnabled', 'm_motionVectorScale'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DModel::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuick3DModel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DModel::~QQuick3DModel()': the destructor: Python never
    removes a C++ QQuick3DModel.
  - Qt's 'QQmlListProperty<QQuick3DMaterial> QQuick3DModel::materials()':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuick3DMorphTarget>
    QQuick3DModel::morphTargets()': gives a type Python has no way to take
    yet.

  What has no ritual
  ------------------

  2 of the 99 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DModel is created at the first use, not by
    'QQuick3DModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DModel.
  - Qt tells when it has removed the C++ QQuick3DModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DModel that has no cute function yet,
    'materials', 'morphTargets', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DModel, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QSSGModelDirtyType(CuteNum):
    """
    The enum 'QQuick3DModel::QSSGModelDirtyType' of Qt, with the 14 names Qt
    gives in it.
    """

    SourceDirty = Kee[int](1)
    MaterialsDirty = Kee[int](2)
    ShadowsDirty = Kee[int](4)
    PickingDirty = Kee[int](8)
    GeometryDirty = Kee[int](16)
    SkeletonDirty = Kee[int](32)
    PoseDirty = Kee[int](64)
    InstancesDirty = Kee[int](128)
    MorphTargetsDirty = Kee[int](256)
    PropertyDirty = Kee[int](512)
    ReflectionDirty = Kee[int](1024)
    SkinDirty = Kee[int](2048)
    LodDirty = Kee[int](4096)
    InstanceRootDirty = Kee[int](8192)

  #  The classes Qt writes inside QQuick3DModel, each a class in here as in
  #  C++.

  class Material(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DModel::Material: a plain Python object
    standing in front of one C++ QQuick3DModel::Material.

    C++ hands a QQuick3DModel::Material around as a copy, so every C++
    QQuick3DModel::Material behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DModel::Material yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DModel::Material that Python can read are attributes, 2 in all:
    'material', 'refed'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DModel::Material::~Material()': the destructor: Python
      removes its C++ QQuick3DModel::Material by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DModel::Material is created at the first use, not by
      'QQuick3DModel::Material(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DModel::Material back gives a copy the
      ritual made for Python, in a new cute QQuick3DModel::Material.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DModel::Material'

    #  Qt's '~QQuick3DModel::Material()'. Naming it makes this a value class:
    #  Python owns every C++ QQuick3DModel::Material behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQuick3DModel8MaterialD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DModel::Material, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    material = Field()
    refed = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @material.GET
    def _getMaterial(self) -> Optional[QQuick3DMaterial]:
      """
      Reads Qt's data member 'QQuick3DMaterial *
      QQuick3DModel::Material::material'.
      """
      #  reads the data member QQuick3DMaterial *
      #      QQuick3DModel::Material::material
      address = self.uglySide.call(
          'ritual_get_13QQuick3DModel8Material8material',
      )
      from . import QQuick3DMaterial
      return QQuick3DMaterial._cuteAt(address)

    @refed.GET
    def _getRefed(self) -> bool:
      """
      Reads Qt's data member 'bool QQuick3DModel::Material::refed'.
      """
      #  reads the data member bool QQuick3DModel::Material::refed
      return self.uglySide.call('ritual_get_13QQuick3DModel8Material5refed')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @material.SET
    def _setMaterial(self, value: QQuick3DMaterial) -> None:
      """
      Writes Qt's data member 'QQuick3DMaterial *
      QQuick3DModel::Material::material'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QQuick3DMaterial
      if not isinstance(value, (QQuick3DMaterial, NoneType)):
        raise TypeException('material', value, QQuick3DMaterial, NoneType)
      #  writes the data member QQuick3DMaterial *
      #      QQuick3DModel::Material::material
      self.uglySide.call(
          'ritual_set_13QQuick3DModel8Material8material',
          self._addressOf(value),
      )

    @refed.SET
    def _setRefed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQuick3DModel::Material::refed'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('refed', value, bool)
      #  writes the data member bool QQuick3DModel::Material::refed
      self.uglySide.call('ritual_set_13QQuick3DModel8Material5refed', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Material:
      """
      Gives a new QQuick3DModel::Material made by Qt's copy constructor: a
      C++ QQuick3DModel::Material of its own, which Python owns, holding what
      this one holds.
      """
      return QQuick3DModel.Material(self)

    def __deepcopy__(self, memo: dict) -> Material:
      """As '__copy__': C++ copies a QQuick3DModel::Material whole."""
      return QQuick3DModel.Material(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQuick3DModel::Material::Material()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dmodel-material.html#Material
      """
      #  QQuick3DModel::Material::Material()
      self._noteCreation(QQuick3DModel.Material, lambda: Rituals.callFrom(
          'QtQuick3D', 'ritual_ZN13QQuick3DModel8MaterialC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuick3DModel.Material) -> None:
      """
      Notes what was given, for Qt's 'QQuick3DModel::Material::Material(const
      QQuick3DModel::Material &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dmodel-material.html#Material

      Parameters
      ----------

      other : QQuick3DModel.Material
        Passed on as a value: Qt reads the C++ QQuick3DModel::Material, which
        stays Python's own.
      """
      #  QQuick3DModel::Material::Material(const QQuick3DModel::Material
      #      &other)
      self._noteCreation(QQuick3DModel.Material, lambda: Rituals.callFrom(
          'QtQuick3D', 'ritual_ZN13QQuick3DModel8MaterialC1ERKS0_',
          self._valueOf(other),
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

  #  Qt's 'QList<QQuick3DModel::Material>': the list of
  #  QQuick3DModel::Material, which 'QList[Material]' gives. It is made here,
  #  so that there is one as soon as there can be a QQuick3DModel::Material.
  QList.createSpecialization(
      Material, 'value',
      make='ritual_list_make_QQuick3DModel__Material',
      add='ritual_list_add_QQuick3DModel__Material',
      size='ritual_list_size_QQuick3DModel__Material',
      at='ritual_list_at_QQuick3DModel__Material',
      drop='ritual_list_drop_QQuick3DModel__Material',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DModel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN13QQuick3DModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QUrl, QObject)
  @overload(QUrl, NoneType)
  def translateMeshSource(
      source: QUrl,
      contextObject: Optional[QObject],
  ) -> str:
    """
    Calls Qt's 'QString QQuick3DModel::translateMeshSource(const QUrl
    &source, QObject *contextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#translateMeshSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    contextObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DModel::translateMeshSource(const QUrl &source, QObject
    #      *contextObject)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel19translateMeshSourceERK4QUrlP7QObject',
        CuteMixin._valueOf(source), CuteMixin._addressOf(contextObject,
        'QObject'),
    )

  @staticmethod
  @overload(int, QQuick3DMaterial)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DMaterial)
  @overload(NoneType, NoneType)
  def qmlAppendMaterial(
      list: Optional[int],
      material: Optional[QQuick3DMaterial],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DModel::qmlAppendMaterial(QQmlListProperty<QQuick3DMaterial>
    *list, QQuick3DMaterial *material)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlAppendMaterial

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMaterial>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    material : Optional[QQuick3DMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::qmlAppendMaterial(
    #      QQmlListProperty<QQuick3DMaterial> *list, QQuick3DMaterial
    #      *material)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel17qmlAppendMaterialEP16QQmlListPropertyI16'
        'QQuick3DMaterialEPS1_',
        list, CuteMixin._addressOf(material),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlMaterialAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DMaterial]:
    """
    Calls Qt's 'QQuick3DMaterial
    *QQuick3DModel::qmlMaterialAt(QQmlListProperty<QQuick3DMaterial> *list,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#qmlMaterialAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMaterial>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DMaterial
    #      *QQuick3DModel::qmlMaterialAt(QQmlListProperty<QQuick3DMaterial>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel13qmlMaterialAtEP16QQmlListPropertyI16QQui'
        'ck3DMaterialEx',
        list, index,
    )
    from . import QQuick3DMaterial
    return QQuick3DMaterial._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlMaterialsCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DModel::qmlMaterialsCount(QQmlListProperty<QQuick3DMaterial>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlMaterialsCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMaterial>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DModel::qmlMaterialsCount(
    #      QQmlListProperty<QQuick3DMaterial> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel17qmlMaterialsCountEP16QQmlListPropertyI16'
        'QQuick3DMaterialE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearMaterials(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DModel::qmlClearMaterials(QQmlListProperty<QQuick3DMaterial>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlClearMaterials

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMaterial>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DModel::qmlClearMaterials(
    #      QQmlListProperty<QQuick3DMaterial> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel17qmlClearMaterialsEP16QQmlListPropertyI16'
        'QQuick3DMaterialE',
        list,
    )

  @staticmethod
  @overload(int, QQuick3DMorphTarget)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DMorphTarget)
  @overload(NoneType, NoneType)
  def qmlAppendMorphTarget(
      list: Optional[int],
      morphTarget: Optional[QQuick3DMorphTarget],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DModel::qmlAppendMorphTarget(QQmlListProperty<QQuick3DMorphTarget>
    *list, QQuick3DMorphTarget *morphTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlAppendMorphTarget

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMorphTarget>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    morphTarget : Optional[QQuick3DMorphTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::qmlAppendMorphTarget(
    #      QQmlListProperty<QQuick3DMorphTarget> *list, QQuick3DMorphTarget
    #      *morphTarget)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel20qmlAppendMorphTargetEP16QQmlListProperty'
        'I19QQuick3DMorphTargetEPS1_',
        list, CuteMixin._addressOf(morphTarget),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlMorphTargetAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DMorphTarget]:
    """
    Calls Qt's 'QQuick3DMorphTarget
    *QQuick3DModel::qmlMorphTargetAt(QQmlListProperty<QQuick3DMorphTarget>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlMorphTargetAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMorphTarget>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DMorphTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DMorphTarget *QQuick3DModel::qmlMorphTargetAt(
    #      QQmlListProperty<QQuick3DMorphTarget> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel16qmlMorphTargetAtEP16QQmlListPropertyI19Q'
        'Quick3DMorphTargetEx',
        list, index,
    )
    from . import QQuick3DMorphTarget
    return QQuick3DMorphTarget._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlMorphTargetsCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DModel::qmlMorphTargetsCount(QQmlListProperty<QQuick3DMorphTarget>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlMorphTargetsCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMorphTarget>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DModel::qmlMorphTargetsCount(
    #      QQmlListProperty<QQuick3DMorphTarget> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel20qmlMorphTargetsCountEP16QQmlListProperty'
        'I19QQuick3DMorphTargetE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearMorphTargets(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DModel::qmlClearMorphTargets(QQmlListProperty<QQuick3DMorphTarget>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#qmlClearMorphTargets

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DMorphTarget>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DModel::qmlClearMorphTargets(
    #      QQmlListProperty<QQuick3DMorphTarget> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN13QQuick3DModel20qmlClearMorphTargetsEP16QQmlListProperty'
        'I19QQuick3DMorphTargetE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DModel'
  #  The signals Qt declares in QQuick3DModel, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'sourceChanged', 'castsShadowsChanged', 'receivesShadowsChanged',
      'pickableChanged', 'geometryChanged', 'skeletonChanged',
      'inverseBindPosesChanged', 'boundsChanged', 'instancingChanged',
      'instanceRootChanged', 'morphTargetsChanged', 'depthBiasChanged',
      'receivesReflectionsChanged', 'castsReflectionsChanged', 'skinChanged',
      'usedInBakedLightingChanged', 'lightmapBaseResolutionChanged',
      'bakedLightmapChanged', 'instancingLodMinChanged',
      'instancingLodMaxChanged', 'instancingLodFactorChanged',
      'levelOfDetailBiasChanged', 'texelsPerUnitChanged',
      'motionVectorEnabledChanged', 'motionVectorScaleChanged',
  )

  #  A C++ QQuick3DModel Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DModel, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_source = Field()
  m_dirtyAttributes = Field()
  m_materials = Field()
  m_morphTargets = Field()
  m_geometry = Field()
  m_bounds = Field()
  m_skeleton = Field()
  m_inverseBindPoses = Field()
  m_instancing = Field()
  m_instanceRoot = Field()
  m_geometryConnection = Field()
  m_instancingConnection = Field()
  m_depthBias = Field()
  m_castsShadows = Field()
  m_receivesShadows = Field()
  m_pickable = Field()
  m_receivesReflections = Field()
  m_castsReflections = Field()
  m_usedInBakedLighting = Field()
  m_lightmapBaseResolution = Field()
  m_bakedLightmap = Field()
  m_bakedLightmapSignalConnection = Field()
  m_skin = Field()
  m_instancingLodMin = Field()
  m_instancingLodMax = Field()
  m_instancingLodFactor = Field()
  m_levelOfDetailBias = Field()
  m_texelsPerUnit = Field()
  m_motionVectorEnabled = Field()
  m_motionVectorScale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuick3DModel::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DModel. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQuick3DModel::m_source
    address = self.uglySide.call('ritual_get_13QQuick3DModel8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_dirtyAttributes.GET
  def _getM_dirtyAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuick3DModel::m_dirtyAttributes'.
    """
    #  reads the data member quint32 QQuick3DModel::m_dirtyAttributes
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel17m_dirtyAttributes',
    )

  @m_materials.GET
  def _getM_materials(self) -> QList[Material]:
    """
    Reads Qt's data member 'QVector<QQuick3DModel::Material>
    QQuick3DModel::m_materials' in place: what it gives stands for the member
    itself, and a change made through it changes this QQuick3DModel. It keeps
    this object alive while it is held.
    """
    #  reads the data member QVector<Material> QQuick3DModel::m_materials
    address = self.uglySide.call('ritual_get_13QQuick3DModel11m_materials')
    return QList[QQuick3DModel.Material]._cuteInside(address, self)

  @m_morphTargets.GET
  def _getM_morphTargets(self) -> QList[QQuick3DMorphTarget]:
    """
    Reads Qt's data member 'QVector<QQuick3DMorphTarget *>
    QQuick3DModel::m_morphTargets' in place: what it gives stands for the
    member itself, and a change made through it changes this QQuick3DModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QQuick3DMorphTarget *>
    #      QQuick3DModel::m_morphTargets
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel14m_morphTargets',
    )
    from . import QQuick3DMorphTarget
    return QList[QQuick3DMorphTarget]._cuteInside(address, self)

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[QQuick3DGeometry]:
    """
    Reads Qt's data member 'QQuick3DGeometry * QQuick3DModel::m_geometry'.
    """
    #  reads the data member QQuick3DGeometry * QQuick3DModel::m_geometry
    address = self.uglySide.call('ritual_get_13QQuick3DModel10m_geometry')
    from . import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  @m_bounds.GET
  def _getM_bounds(self) -> QQuick3DBounds3:
    """
    Reads Qt's data member 'QQuick3DBounds3 QQuick3DModel::m_bounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DModel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QQuick3DBounds3 QQuick3DModel::m_bounds
    address = self.uglySide.call('ritual_get_13QQuick3DModel8m_bounds')
    from . import QQuick3DBounds3
    return QQuick3DBounds3._cuteInside(address, self)

  @m_skeleton.GET
  def _getM_skeleton(self) -> Optional[QQuick3DSkeleton]:
    """
    Reads Qt's data member 'QQuick3DSkeleton * QQuick3DModel::m_skeleton'.
    """
    #  reads the data member QQuick3DSkeleton * QQuick3DModel::m_skeleton
    address = self.uglySide.call('ritual_get_13QQuick3DModel10m_skeleton')
    from . import QQuick3DSkeleton
    return QQuick3DSkeleton._cuteAt(address)

  @m_inverseBindPoses.GET
  def _getM_inverseBindPoses(self) -> QList[QMatrix4x4]:
    """
    Reads Qt's data member 'QList<QMatrix4x4>
    QQuick3DModel::m_inverseBindPoses' in place: what it gives stands for the
    member itself, and a change made through it changes this QQuick3DModel.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMatrix4x4>
    #      QQuick3DModel::m_inverseBindPoses
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel18m_inverseBindPoses',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteInside(address, self)

  @m_instancing.GET
  def _getM_instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Reads Qt's data member 'QQuick3DInstancing *
    QQuick3DModel::m_instancing'.
    """
    #  reads the data member QQuick3DInstancing * QQuick3DModel::m_instancing
    address = self.uglySide.call('ritual_get_13QQuick3DModel12m_instancing')
    from . import QQuick3DInstancing
    return QQuick3DInstancing._cuteAt(address)

  @m_instanceRoot.GET
  def _getM_instanceRoot(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuick3DModel::m_instanceRoot'.
    """
    #  reads the data member QQuick3DNode * QQuick3DModel::m_instanceRoot
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel14m_instanceRoot',
    )
    return QQuick3DNode._cuteAt(address)

  @m_geometryConnection.GET
  def _getM_geometryConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_geometryConnection' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DModel. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DModel::m_geometryConnection
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel20m_geometryConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_instancingConnection.GET
  def _getM_instancingConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_instancingConnection' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DModel. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DModel::m_instancingConnection
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel22m_instancingConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_depthBias.GET
  def _getM_depthBias(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_depthBias'.
    """
    #  reads the data member float QQuick3DModel::m_depthBias
    return self.uglySide.call('ritual_get_13QQuick3DModel11m_depthBias')

  @m_castsShadows.GET
  def _getM_castsShadows(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_castsShadows'.
    """
    #  reads the data member bool QQuick3DModel::m_castsShadows
    return self.uglySide.call('ritual_get_13QQuick3DModel14m_castsShadows')

  @m_receivesShadows.GET
  def _getM_receivesShadows(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_receivesShadows'.
    """
    #  reads the data member bool QQuick3DModel::m_receivesShadows
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel17m_receivesShadows',
    )

  @m_pickable.GET
  def _getM_pickable(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_pickable'.
    """
    #  reads the data member bool QQuick3DModel::m_pickable
    return self.uglySide.call('ritual_get_13QQuick3DModel10m_pickable')

  @m_receivesReflections.GET
  def _getM_receivesReflections(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_receivesReflections'.
    """
    #  reads the data member bool QQuick3DModel::m_receivesReflections
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel21m_receivesReflections',
    )

  @m_castsReflections.GET
  def _getM_castsReflections(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_castsReflections'.
    """
    #  reads the data member bool QQuick3DModel::m_castsReflections
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel18m_castsReflections',
    )

  @m_usedInBakedLighting.GET
  def _getM_usedInBakedLighting(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_usedInBakedLighting'.
    """
    #  reads the data member bool QQuick3DModel::m_usedInBakedLighting
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel21m_usedInBakedLighting',
    )

  @m_lightmapBaseResolution.GET
  def _getM_lightmapBaseResolution(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DModel::m_lightmapBaseResolution'.
    """
    #  reads the data member int QQuick3DModel::m_lightmapBaseResolution
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel24m_lightmapBaseResolution',
    )

  @m_bakedLightmap.GET
  def _getM_bakedLightmap(self) -> Optional[QQuick3DBakedLightmap]:
    """
    Reads Qt's data member 'QQuick3DBakedLightmap *
    QQuick3DModel::m_bakedLightmap'.
    """
    #  reads the data member QQuick3DBakedLightmap *
    #      QQuick3DModel::m_bakedLightmap
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel15m_bakedLightmap',
    )
    from . import QQuick3DBakedLightmap
    return QQuick3DBakedLightmap._cuteAt(address)

  @m_bakedLightmapSignalConnection.GET
  def _getM_bakedLightmapSignalConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_bakedLightmapSignalConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DModel. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DModel::m_bakedLightmapSignalConnection
    address = self.uglySide.call(
        'ritual_get_13QQuick3DModel31m_bakedLightmapSignalConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_skin.GET
  def _getM_skin(self) -> Optional[QQuick3DSkin]:
    """
    Reads Qt's data member 'QQuick3DSkin * QQuick3DModel::m_skin'.
    """
    #  reads the data member QQuick3DSkin * QQuick3DModel::m_skin
    address = self.uglySide.call('ritual_get_13QQuick3DModel6m_skin')
    from . import QQuick3DSkin
    return QQuick3DSkin._cuteAt(address)

  @m_instancingLodMin.GET
  def _getM_instancingLodMin(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_instancingLodMin'.
    """
    #  reads the data member float QQuick3DModel::m_instancingLodMin
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel18m_instancingLodMin',
    )

  @m_instancingLodMax.GET
  def _getM_instancingLodMax(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_instancingLodMax'.
    """
    #  reads the data member float QQuick3DModel::m_instancingLodMax
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel18m_instancingLodMax',
    )

  @m_instancingLodFactor.GET
  def _getM_instancingLodFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_instancingLodFactor'.
    """
    #  reads the data member float QQuick3DModel::m_instancingLodFactor
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel21m_instancingLodFactor',
    )

  @m_levelOfDetailBias.GET
  def _getM_levelOfDetailBias(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_levelOfDetailBias'.
    """
    #  reads the data member float QQuick3DModel::m_levelOfDetailBias
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel19m_levelOfDetailBias',
    )

  @m_texelsPerUnit.GET
  def _getM_texelsPerUnit(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_texelsPerUnit'.
    """
    #  reads the data member float QQuick3DModel::m_texelsPerUnit
    return self.uglySide.call('ritual_get_13QQuick3DModel15m_texelsPerUnit')

  @m_motionVectorEnabled.GET
  def _getM_motionVectorEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DModel::m_motionVectorEnabled'.
    """
    #  reads the data member bool QQuick3DModel::m_motionVectorEnabled
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel21m_motionVectorEnabled',
    )

  @m_motionVectorScale.GET
  def _getM_motionVectorScale(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DModel::m_motionVectorScale'.
    """
    #  reads the data member float QQuick3DModel::m_motionVectorScale
    return self.uglySide.call(
        'ritual_get_13QQuick3DModel19m_motionVectorScale',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DModel::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel10metaObjectEv')
    return QMetaObject._cuteAt(address)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuick3DModel::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuick3DModel::source() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def castsShadows(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::castsShadows() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#castsShadows
    """
    #  bool QQuick3DModel::castsShadows() const
    return self.uglySide.call('ritual_ZNK13QQuick3DModel12castsShadowsEv')

  def receivesShadows(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::receivesShadows() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#receivesShadows
    """
    #  bool QQuick3DModel::receivesShadows() const
    return self.uglySide.call('ritual_ZNK13QQuick3DModel15receivesShadowsEv')

  def pickable(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::pickable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#pickable
    """
    #  bool QQuick3DModel::pickable() const
    return self.uglySide.call('ritual_ZNK13QQuick3DModel8pickableEv')

  def geometry(self) -> Optional[QQuick3DGeometry]:
    """
    Calls Qt's 'QQuick3DGeometry *QQuick3DModel::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#geometry

    Returns
    -------

    Optional[QQuick3DGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DGeometry *QQuick3DModel::geometry() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel8geometryEv')
    from . import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  def skeleton(self) -> Optional[QQuick3DSkeleton]:
    """
    Calls Qt's 'QQuick3DSkeleton *QQuick3DModel::skeleton() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#skeleton

    Returns
    -------

    Optional[QQuick3DSkeleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSkeleton *QQuick3DModel::skeleton() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel8skeletonEv')
    from . import QQuick3DSkeleton
    return QQuick3DSkeleton._cuteAt(address)

  def inverseBindPoses(self) -> QList[QMatrix4x4]:
    """
    Calls Qt's 'QList<QMatrix4x4> QQuick3DModel::inverseBindPoses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#inverseBindPoses

    Returns
    -------

    QList[QMatrix4x4]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMatrix4x4> QQuick3DModel::inverseBindPoses() const
    address = self.uglySide.call(
        'ritual_ZNK13QQuick3DModel16inverseBindPosesEv',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteOwning(address)

  def bounds(self) -> QQuick3DBounds3:
    """
    Calls Qt's 'QQuick3DBounds3 QQuick3DModel::bounds() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#bounds

    Returns
    -------

    QQuick3DBounds3
      A new cute QQuick3DBounds3 around the copy Qt gave back. Python owns
      it.
    """
    #  QQuick3DBounds3 QQuick3DModel::bounds() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel6boundsEv')
    from . import QQuick3DBounds3
    return QQuick3DBounds3._cuteOwning(address)

  def depthBias(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::depthBias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#depthBias
    """
    #  float QQuick3DModel::depthBias() const
    return self.uglySide.call('ritual_ZNK13QQuick3DModel9depthBiasEv')

  def instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Calls Qt's 'QQuick3DInstancing *QQuick3DModel::instancing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#instancing

    Returns
    -------

    Optional[QQuick3DInstancing]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstancing *QQuick3DModel::instancing() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel10instancingEv')
    from . import QQuick3DInstancing
    return QQuick3DInstancing._cuteAt(address)

  def instanceRoot(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DModel::instanceRoot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#instanceRoot

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DModel::instanceRoot() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel12instanceRootEv')
    return QQuick3DNode._cuteAt(address)

  def receivesReflections(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::receivesReflections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#receivesReflections
    """
    #  bool QQuick3DModel::receivesReflections() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel19receivesReflectionsEv',
    )

  def castsReflections(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::castsReflections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#castsReflections
    """
    #  bool QQuick3DModel::castsReflections() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel16castsReflectionsEv',
    )

  def skin(self) -> Optional[QQuick3DSkin]:
    """
    Calls Qt's 'QQuick3DSkin *QQuick3DModel::skin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#skin

    Returns
    -------

    Optional[QQuick3DSkin]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSkin *QQuick3DModel::skin() const
    address = self.uglySide.call('ritual_ZNK13QQuick3DModel4skinEv')
    from . import QQuick3DSkin
    return QQuick3DSkin._cuteAt(address)

  def isUsedInBakedLighting(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::isUsedInBakedLighting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#isUsedInBakedLighting
    """
    #  bool QQuick3DModel::isUsedInBakedLighting() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel21isUsedInBakedLightingEv',
    )

  def lightmapBaseResolution(self) -> int:
    """
    Calls Qt's 'int QQuick3DModel::lightmapBaseResolution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#lightmapBaseResolution
    """
    #  int QQuick3DModel::lightmapBaseResolution() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel22lightmapBaseResolutionEv',
    )

  def bakedLightmap(self) -> Optional[QQuick3DBakedLightmap]:
    """
    Calls Qt's 'QQuick3DBakedLightmap *QQuick3DModel::bakedLightmap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#bakedLightmap

    Returns
    -------

    Optional[QQuick3DBakedLightmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DBakedLightmap *QQuick3DModel::bakedLightmap() const
    address = self.uglySide.call(
        'ritual_ZNK13QQuick3DModel13bakedLightmapEv',
    )
    from . import QQuick3DBakedLightmap
    return QQuick3DBakedLightmap._cuteAt(address)

  def instancingLodMin(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::instancingLodMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodMin
    """
    #  float QQuick3DModel::instancingLodMin() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel16instancingLodMinEv',
    )

  def instancingLodMax(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::instancingLodMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodMax
    """
    #  float QQuick3DModel::instancingLodMax() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel16instancingLodMaxEv',
    )

  def levelOfDetailBias(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::levelOfDetailBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#levelOfDetailBias
    """
    #  float QQuick3DModel::levelOfDetailBias() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel17levelOfDetailBiasEv',
    )

  def instancingLodFactor(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::instancingLodFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodFactor
    """
    #  float QQuick3DModel::instancingLodFactor() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel19instancingLodFactorEv',
    )

  def texelsPerUnit(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::texelsPerUnit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#texelsPerUnit
    """
    #  float QQuick3DModel::texelsPerUnit() const
    return self.uglySide.call('ritual_ZNK13QQuick3DModel13texelsPerUnitEv')

  def motionVectorEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DModel::motionVectorEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#motionVectorEnabled
    """
    #  bool QQuick3DModel::motionVectorEnabled() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel19motionVectorEnabledEv',
    )

  def motionVectorScale(self) -> float:
    """
    Calls Qt's 'float QQuick3DModel::motionVectorScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#motionVectorScale
    """
    #  float QQuick3DModel::motionVectorScale() const
    return self.uglySide.call(
        'ritual_ZNK13QQuick3DModel17motionVectorScaleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuick3DModel::m_source'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuick3DModel::m_source
    self.uglySide.call(
        'ritual_set_13QQuick3DModel8m_source', self._valueOf(value),
    )

  @m_dirtyAttributes.SET
  def _setM_dirtyAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuick3DModel::m_dirtyAttributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyAttributes', value, int)
    #  writes the data member quint32 QQuick3DModel::m_dirtyAttributes
    self.uglySide.call(
        'ritual_set_13QQuick3DModel17m_dirtyAttributes', value,
    )

  @m_materials.SET
  def _setM_materials(self, value: QList[Material]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DModel::Material>
    QQuick3DModel::m_materials'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DModel.Material](value)
    if not isinstance(value, QList[QQuick3DModel.Material]):
      raise TypeException(
          'm_materials', value, QList[QQuick3DModel.Material])
    #  writes the data member QVector<Material> QQuick3DModel::m_materials
    self.uglySide.call(
        'ritual_set_13QQuick3DModel11m_materials', self._valueOf(value),
    )

  @m_morphTargets.SET
  def _setM_morphTargets(self, value: QList[QQuick3DMorphTarget]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DMorphTarget *>
    QQuick3DModel::m_morphTargets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DMorphTarget
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DMorphTarget](value)
    if not isinstance(value, QList[QQuick3DMorphTarget]):
      raise TypeException(
          'm_morphTargets', value, QList[QQuick3DMorphTarget])
    #  writes the data member QVector<QQuick3DMorphTarget *>
    #      QQuick3DModel::m_morphTargets
    self.uglySide.call(
        'ritual_set_13QQuick3DModel14m_morphTargets', self._valueOf(value),
    )

  @m_geometry.SET
  def _setM_geometry(self, value: QQuick3DGeometry) -> None:
    """
    Writes Qt's data member 'QQuick3DGeometry * QQuick3DModel::m_geometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DGeometry
    if not isinstance(value, (QQuick3DGeometry, NoneType)):
      raise TypeException('m_geometry', value, QQuick3DGeometry, NoneType)
    #  writes the data member QQuick3DGeometry * QQuick3DModel::m_geometry
    self.uglySide.call(
        'ritual_set_13QQuick3DModel10m_geometry', self._addressOf(value),
    )

  @m_bounds.SET
  def _setM_bounds(self, value: QQuick3DBounds3) -> None:
    """
    Writes Qt's data member 'QQuick3DBounds3 QQuick3DModel::m_bounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DBounds3
    if not isinstance(value, QQuick3DBounds3):
      raise TypeException('m_bounds', value, QQuick3DBounds3)
    #  writes the data member QQuick3DBounds3 QQuick3DModel::m_bounds
    self.uglySide.call(
        'ritual_set_13QQuick3DModel8m_bounds', self._valueOf(value),
    )

  @m_skeleton.SET
  def _setM_skeleton(self, value: QQuick3DSkeleton) -> None:
    """
    Writes Qt's data member 'QQuick3DSkeleton * QQuick3DModel::m_skeleton'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DSkeleton
    if not isinstance(value, (QQuick3DSkeleton, NoneType)):
      raise TypeException('m_skeleton', value, QQuick3DSkeleton, NoneType)
    #  writes the data member QQuick3DSkeleton * QQuick3DModel::m_skeleton
    self.uglySide.call(
        'ritual_set_13QQuick3DModel10m_skeleton', self._addressOf(value),
    )

  @m_inverseBindPoses.SET
  def _setM_inverseBindPoses(self, value: QList[QMatrix4x4]) -> None:
    """
    Writes Qt's data member 'QList<QMatrix4x4>
    QQuick3DModel::m_inverseBindPoses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if isinstance(value, (list, tuple)):
      value = QList[QMatrix4x4](value)
    if not isinstance(value, QList[QMatrix4x4]):
      raise TypeException('m_inverseBindPoses', value, QList[QMatrix4x4])
    #  writes the data member QList<QMatrix4x4>
    #      QQuick3DModel::m_inverseBindPoses
    self.uglySide.call(
        'ritual_set_13QQuick3DModel18m_inverseBindPoses',
        self._valueOf(value),
    )

  @m_instancing.SET
  def _setM_instancing(self, value: QQuick3DInstancing) -> None:
    """
    Writes Qt's data member 'QQuick3DInstancing *
    QQuick3DModel::m_instancing'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DInstancing
    if not isinstance(value, (QQuick3DInstancing, NoneType)):
      raise TypeException(
          'm_instancing', value, QQuick3DInstancing, NoneType)
    #  writes the data member QQuick3DInstancing *
    #      QQuick3DModel::m_instancing
    self.uglySide.call(
        'ritual_set_13QQuick3DModel12m_instancing', self._addressOf(value),
    )

  @m_instanceRoot.SET
  def _setM_instanceRoot(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuick3DModel::m_instanceRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_instanceRoot', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuick3DModel::m_instanceRoot
    self.uglySide.call(
        'ritual_set_13QQuick3DModel14m_instanceRoot', self._addressOf(value),
    )

  @m_geometryConnection.SET
  def _setM_geometryConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_geometryConnection'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_geometryConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DModel::m_geometryConnection
    self.uglySide.call(
        'ritual_set_13QQuick3DModel20m_geometryConnection',
        self._valueOf(value),
    )

  @m_instancingConnection.SET
  def _setM_instancingConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_instancingConnection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_instancingConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DModel::m_instancingConnection
    self.uglySide.call(
        'ritual_set_13QQuick3DModel22m_instancingConnection',
        self._valueOf(value),
    )

  @m_depthBias.SET
  def _setM_depthBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_depthBias'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depthBias', value, int, float)
    #  writes the data member float QQuick3DModel::m_depthBias
    self.uglySide.call('ritual_set_13QQuick3DModel11m_depthBias', value)

  @m_castsShadows.SET
  def _setM_castsShadows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_castsShadows'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castsShadows', value, bool)
    #  writes the data member bool QQuick3DModel::m_castsShadows
    self.uglySide.call('ritual_set_13QQuick3DModel14m_castsShadows', value)

  @m_receivesShadows.SET
  def _setM_receivesShadows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_receivesShadows'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_receivesShadows', value, bool)
    #  writes the data member bool QQuick3DModel::m_receivesShadows
    self.uglySide.call(
        'ritual_set_13QQuick3DModel17m_receivesShadows', value,
    )

  @m_pickable.SET
  def _setM_pickable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_pickable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pickable', value, bool)
    #  writes the data member bool QQuick3DModel::m_pickable
    self.uglySide.call('ritual_set_13QQuick3DModel10m_pickable', value)

  @m_receivesReflections.SET
  def _setM_receivesReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_receivesReflections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_receivesReflections', value, bool)
    #  writes the data member bool QQuick3DModel::m_receivesReflections
    self.uglySide.call(
        'ritual_set_13QQuick3DModel21m_receivesReflections', value,
    )

  @m_castsReflections.SET
  def _setM_castsReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_castsReflections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castsReflections', value, bool)
    #  writes the data member bool QQuick3DModel::m_castsReflections
    self.uglySide.call(
        'ritual_set_13QQuick3DModel18m_castsReflections', value,
    )

  @m_usedInBakedLighting.SET
  def _setM_usedInBakedLighting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_usedInBakedLighting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_usedInBakedLighting', value, bool)
    #  writes the data member bool QQuick3DModel::m_usedInBakedLighting
    self.uglySide.call(
        'ritual_set_13QQuick3DModel21m_usedInBakedLighting', value,
    )

  @m_lightmapBaseResolution.SET
  def _setM_lightmapBaseResolution(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DModel::m_lightmapBaseResolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightmapBaseResolution', value, int)
    #  writes the data member int QQuick3DModel::m_lightmapBaseResolution
    self.uglySide.call(
        'ritual_set_13QQuick3DModel24m_lightmapBaseResolution', value,
    )

  @m_bakedLightmap.SET
  def _setM_bakedLightmap(self, value: QQuick3DBakedLightmap) -> None:
    """
    Writes Qt's data member 'QQuick3DBakedLightmap *
    QQuick3DModel::m_bakedLightmap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DBakedLightmap
    if not isinstance(value, (QQuick3DBakedLightmap, NoneType)):
      raise TypeException(
          'm_bakedLightmap', value, QQuick3DBakedLightmap, NoneType)
    #  writes the data member QQuick3DBakedLightmap *
    #      QQuick3DModel::m_bakedLightmap
    self.uglySide.call(
        'ritual_set_13QQuick3DModel15m_bakedLightmap',
        self._addressOf(value),
    )

  @m_bakedLightmapSignalConnection.SET
  def _setM_bakedLightmapSignalConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DModel::m_bakedLightmapSignalConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_bakedLightmapSignalConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DModel::m_bakedLightmapSignalConnection
    self.uglySide.call(
        'ritual_set_13QQuick3DModel31m_bakedLightmapSignalConnection',
        self._valueOf(value),
    )

  @m_skin.SET
  def _setM_skin(self, value: QQuick3DSkin) -> None:
    """
    Writes Qt's data member 'QQuick3DSkin * QQuick3DModel::m_skin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DSkin
    if not isinstance(value, (QQuick3DSkin, NoneType)):
      raise TypeException('m_skin', value, QQuick3DSkin, NoneType)
    #  writes the data member QQuick3DSkin * QQuick3DModel::m_skin
    self.uglySide.call(
        'ritual_set_13QQuick3DModel6m_skin', self._addressOf(value),
    )

  @m_instancingLodMin.SET
  def _setM_instancingLodMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_instancingLodMin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_instancingLodMin', value, int, float)
    #  writes the data member float QQuick3DModel::m_instancingLodMin
    self.uglySide.call(
        'ritual_set_13QQuick3DModel18m_instancingLodMin', value,
    )

  @m_instancingLodMax.SET
  def _setM_instancingLodMax(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_instancingLodMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_instancingLodMax', value, int, float)
    #  writes the data member float QQuick3DModel::m_instancingLodMax
    self.uglySide.call(
        'ritual_set_13QQuick3DModel18m_instancingLodMax', value,
    )

  @m_instancingLodFactor.SET
  def _setM_instancingLodFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_instancingLodFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_instancingLodFactor', value, int, float)
    #  writes the data member float QQuick3DModel::m_instancingLodFactor
    self.uglySide.call(
        'ritual_set_13QQuick3DModel21m_instancingLodFactor', value,
    )

  @m_levelOfDetailBias.SET
  def _setM_levelOfDetailBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_levelOfDetailBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_levelOfDetailBias', value, int, float)
    #  writes the data member float QQuick3DModel::m_levelOfDetailBias
    self.uglySide.call(
        'ritual_set_13QQuick3DModel19m_levelOfDetailBias', value,
    )

  @m_texelsPerUnit.SET
  def _setM_texelsPerUnit(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_texelsPerUnit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_texelsPerUnit', value, int, float)
    #  writes the data member float QQuick3DModel::m_texelsPerUnit
    self.uglySide.call('ritual_set_13QQuick3DModel15m_texelsPerUnit', value)

  @m_motionVectorEnabled.SET
  def _setM_motionVectorEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DModel::m_motionVectorEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_motionVectorEnabled', value, bool)
    #  writes the data member bool QQuick3DModel::m_motionVectorEnabled
    self.uglySide.call(
        'ritual_set_13QQuick3DModel21m_motionVectorEnabled', value,
    )

  @m_motionVectorScale.SET
  def _setM_motionVectorScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DModel::m_motionVectorScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_motionVectorScale', value, int, float)
    #  writes the data member float QQuick3DModel::m_motionVectorScale
    self.uglySide.call(
        'ritual_set_13QQuick3DModel19m_motionVectorScale', value,
    )

  @overload(float)
  def setTexelsPerUnit(self, newTexelsPerUnit: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setTexelsPerUnit(float
    newTexelsPerUnit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setTexelsPerUnit

    Parameters
    ----------

    newTexelsPerUnit : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setTexelsPerUnit(float newTexelsPerUnit)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel16setTexelsPerUnitEf', newTexelsPerUnit,
    )

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setSource(const QUrl &source)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuick3DModel::setSource(const QUrl &source)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel9setSourceERK4QUrl', self._valueOf(source),
    )

  @overload(bool)
  def setCastsShadows(self, castsShadows: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setCastsShadows(bool castsShadows)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setCastsShadows

    Parameters
    ----------

    castsShadows : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setCastsShadows(bool castsShadows)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel15setCastsShadowsEb', castsShadows,
    )

  @overload(bool)
  def setReceivesShadows(self, receivesShadows: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setReceivesShadows(bool
    receivesShadows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setReceivesShadows

    Parameters
    ----------

    receivesShadows : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setReceivesShadows(bool receivesShadows)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel18setReceivesShadowsEb', receivesShadows,
    )

  @overload(bool)
  def setPickable(self, pickable: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setPickable(bool pickable)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setPickable

    Parameters
    ----------

    pickable : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setPickable(bool pickable)
    self.uglySide.call('ritual_ZN13QQuick3DModel11setPickableEb', pickable)

  @overload(QQuick3DGeometry)
  @overload(NoneType)
  def setGeometry(self, geometry: Optional[QQuick3DGeometry]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setGeometry(QQuick3DGeometry *geometry)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setGeometry

    Parameters
    ----------

    geometry : Optional[QQuick3DGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setGeometry(QQuick3DGeometry *geometry)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel11setGeometryEP16QQuick3DGeometry',
        self._addressOf(geometry),
    )

  @overload(QQuick3DSkeleton)
  @overload(NoneType)
  def setSkeleton(self, skeleton: Optional[QQuick3DSkeleton]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setSkeleton(QQuick3DSkeleton *skeleton)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setSkeleton

    Parameters
    ----------

    skeleton : Optional[QQuick3DSkeleton]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setSkeleton(QQuick3DSkeleton *skeleton)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel11setSkeletonEP16QQuick3DSkeleton',
        self._addressOf(skeleton),
    )

  @overload(QList[QMatrix4x4])
  def setInverseBindPoses(self, poses: QList[QMatrix4x4]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInverseBindPoses(const
    QList<QMatrix4x4> &poses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setInverseBindPoses

    Parameters
    ----------

    poses : QList[QMatrix4x4]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuick3DModel::setInverseBindPoses(const QList<QMatrix4x4>
    #      &poses)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel19setInverseBindPosesERK5QListI10QMatrix4x'
        '4E',
        self._valueOf(poses),
    )

  @overload(QVector3D, QVector3D)
  def setBounds(self, min: QVector3D, max: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setBounds(const QVector3D &min, const
    QVector3D &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setBounds

    Parameters
    ----------

    min : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    max : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DModel::setBounds(const QVector3D &min, const QVector3D
    #      &max)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel9setBoundsERK9QVector3DS2_',
        self._valueOf(min), self._valueOf(max),
    )

  @overload(QQuick3DInstancing)
  @overload(NoneType)
  def setInstancing(self, instancing: Optional[QQuick3DInstancing]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInstancing(QQuick3DInstancing
    *instancing)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setInstancing

    Parameters
    ----------

    instancing : Optional[QQuick3DInstancing]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setInstancing(QQuick3DInstancing *instancing)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel13setInstancingEP18QQuick3DInstancing',
        self._addressOf(instancing),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setInstanceRoot(self, instanceRoot: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInstanceRoot(QQuick3DNode
    *instanceRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setInstanceRoot

    Parameters
    ----------

    instanceRoot : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setInstanceRoot(QQuick3DNode *instanceRoot)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel15setInstanceRootEP12QQuick3DNode',
        self._addressOf(instanceRoot),
    )

  @overload(float)
  def setDepthBias(self, bias: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setDepthBias(float bias)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setDepthBias

    Parameters
    ----------

    bias : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setDepthBias(float bias)
    self.uglySide.call('ritual_ZN13QQuick3DModel12setDepthBiasEf', bias)

  @overload(bool)
  def setReceivesReflections(self, receivesReflections: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setReceivesReflections(bool
    receivesReflections)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setReceivesReflections

    Parameters
    ----------

    receivesReflections : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setReceivesReflections(bool receivesReflections)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel22setReceivesReflectionsEb',
        receivesReflections,
    )

  @overload(bool)
  def setCastsReflections(self, castsReflections: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setCastsReflections(bool
    castsReflections)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setCastsReflections

    Parameters
    ----------

    castsReflections : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setCastsReflections(bool castsReflections)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel19setCastsReflectionsEb', castsReflections,
    )

  @overload(QQuick3DSkin)
  @overload(NoneType)
  def setSkin(self, skin: Optional[QQuick3DSkin]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setSkin(QQuick3DSkin *skin)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#setSkin

    Parameters
    ----------

    skin : Optional[QQuick3DSkin]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setSkin(QQuick3DSkin *skin)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel7setSkinEP12QQuick3DSkin',
        self._addressOf(skin),
    )

  @overload(bool)
  def setUsedInBakedLighting(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setUsedInBakedLighting(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setUsedInBakedLighting

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setUsedInBakedLighting(bool enable)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel22setUsedInBakedLightingEb', enable,
    )

  @overload(int)
  def setLightmapBaseResolution(self, resolution: int) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setLightmapBaseResolution(int
    resolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setLightmapBaseResolution

    Parameters
    ----------

    resolution : int
      Passed on as it is.
    """
    #  void QQuick3DModel::setLightmapBaseResolution(int resolution)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel25setLightmapBaseResolutionEi', resolution,
    )

  @overload(QQuick3DBakedLightmap)
  @overload(NoneType)
  def setBakedLightmap(
      self,
      bakedLightmap: Optional[QQuick3DBakedLightmap],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setBakedLightmap(QQuick3DBakedLightmap
    *bakedLightmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setBakedLightmap

    Parameters
    ----------

    bakedLightmap : Optional[QQuick3DBakedLightmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::setBakedLightmap(QQuick3DBakedLightmap
    #      *bakedLightmap)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel16setBakedLightmapEP21QQuick3DBakedLightma'
        'p',
        self._addressOf(bakedLightmap),
    )

  @overload(float)
  def setInstancingLodMin(self, minDistance: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInstancingLodMin(float minDistance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setInstancingLodMin

    Parameters
    ----------

    minDistance : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setInstancingLodMin(float minDistance)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel19setInstancingLodMinEf', minDistance,
    )

  @overload(float)
  def setInstancingLodMax(self, maxDistance: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInstancingLodMax(float maxDistance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setInstancingLodMax

    Parameters
    ----------

    maxDistance : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setInstancingLodMax(float maxDistance)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel19setInstancingLodMaxEf', maxDistance,
    )

  @overload(float)
  def setLevelOfDetailBias(self, newLevelOfDetailBias: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setLevelOfDetailBias(float
    newLevelOfDetailBias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setLevelOfDetailBias

    Parameters
    ----------

    newLevelOfDetailBias : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setLevelOfDetailBias(float newLevelOfDetailBias)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel20setLevelOfDetailBiasEf',
        newLevelOfDetailBias,
    )

  @overload(float)
  def setInstancingLodFactor(self, newInstancingLodFactor: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setInstancingLodFactor(float
    newInstancingLodFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setInstancingLodFactor

    Parameters
    ----------

    newInstancingLodFactor : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setInstancingLodFactor(float
    #      newInstancingLodFactor)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel22setInstancingLodFactorEf',
        newInstancingLodFactor,
    )

  @overload(float)
  def setMotionVectorScale(self, newMotionVectorScale: float) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setMotionVectorScale(float
    newMotionVectorScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setMotionVectorScale

    Parameters
    ----------

    newMotionVectorScale : float
      Passed on as it is.
    """
    #  void QQuick3DModel::setMotionVectorScale(float newMotionVectorScale)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel20setMotionVectorScaleEf',
        newMotionVectorScale,
    )

  @overload(bool)
  def setMotionVectorEnabled(self, newMotionVectorEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DModel::setMotionVectorEnabled(bool
    newMotionVectorEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#setMotionVectorEnabled

    Parameters
    ----------

    newMotionVectorEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DModel::setMotionVectorEnabled(bool
    #      newMotionVectorEnabled)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel22setMotionVectorEnabledEb',
        newMotionVectorEnabled,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's 'QQuick3DModel::QQuick3DModel(QQuick3DNode
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#QQuick3DModel

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DModel::QQuick3DModel(QQuick3DNode *parent)
    self._noteCreation(QQuick3DModel, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN13QQuick3DModelC1EP12QQuick3DNode',
        self._addressOf(parent),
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

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::sourceChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#sourceChanged
    """
    #  void QQuick3DModel::sourceChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel13sourceChangedEv')

  def castsShadowsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::castsShadowsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#castsShadowsChanged
    """
    #  void QQuick3DModel::castsShadowsChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel19castsShadowsChangedEv')

  def receivesShadowsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::receivesShadowsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#receivesShadowsChanged
    """
    #  void QQuick3DModel::receivesShadowsChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel22receivesShadowsChangedEv')

  def pickableChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::pickableChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#pickableChanged
    """
    #  void QQuick3DModel::pickableChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel15pickableChangedEv')

  def geometryChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::geometryChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#geometryChanged
    """
    #  void QQuick3DModel::geometryChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel15geometryChangedEv')

  def skeletonChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::skeletonChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#skeletonChanged
    """
    #  void QQuick3DModel::skeletonChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel15skeletonChangedEv')

  def inverseBindPosesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::inverseBindPosesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#inverseBindPosesChanged
    """
    #  void QQuick3DModel::inverseBindPosesChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel23inverseBindPosesChangedEv')

  def boundsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::boundsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#boundsChanged
    """
    #  void QQuick3DModel::boundsChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel13boundsChangedEv')

  def instancingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::instancingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingChanged
    """
    #  void QQuick3DModel::instancingChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel17instancingChangedEv')

  def instanceRootChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::instanceRootChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instanceRootChanged
    """
    #  void QQuick3DModel::instanceRootChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel19instanceRootChangedEv')

  def morphTargetsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::morphTargetsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#morphTargetsChanged
    """
    #  void QQuick3DModel::morphTargetsChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel19morphTargetsChangedEv')

  def depthBiasChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::depthBiasChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#depthBiasChanged
    """
    #  void QQuick3DModel::depthBiasChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel16depthBiasChangedEv')

  def receivesReflectionsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::receivesReflectionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#receivesReflectionsChanged
    """
    #  void QQuick3DModel::receivesReflectionsChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel26receivesReflectionsChangedEv',
    )

  def castsReflectionsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::castsReflectionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#castsReflectionsChanged
    """
    #  void QQuick3DModel::castsReflectionsChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel23castsReflectionsChangedEv')

  def skinChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::skinChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#skinChanged
    """
    #  void QQuick3DModel::skinChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel11skinChangedEv')

  def usedInBakedLightingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::usedInBakedLightingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#usedInBakedLightingChanged
    """
    #  void QQuick3DModel::usedInBakedLightingChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel26usedInBakedLightingChangedEv',
    )

  def lightmapBaseResolutionChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::lightmapBaseResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#lightmapBaseResolutionChanged
    """
    #  void QQuick3DModel::lightmapBaseResolutionChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel29lightmapBaseResolutionChangedEv',
    )

  def bakedLightmapChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::bakedLightmapChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#bakedLightmapChanged
    """
    #  void QQuick3DModel::bakedLightmapChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel20bakedLightmapChangedEv')

  def instancingLodMinChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::instancingLodMinChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodMinChanged
    """
    #  void QQuick3DModel::instancingLodMinChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel23instancingLodMinChangedEv')

  def instancingLodMaxChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::instancingLodMaxChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodMaxChanged
    """
    #  void QQuick3DModel::instancingLodMaxChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel23instancingLodMaxChangedEv')

  def instancingLodFactorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::instancingLodFactorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#instancingLodFactorChanged
    """
    #  void QQuick3DModel::instancingLodFactorChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel26instancingLodFactorChangedEv',
    )

  def levelOfDetailBiasChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::levelOfDetailBiasChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#levelOfDetailBiasChanged
    """
    #  void QQuick3DModel::levelOfDetailBiasChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel24levelOfDetailBiasChangedEv',
    )

  def texelsPerUnitChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::texelsPerUnitChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#texelsPerUnitChanged
    """
    #  void QQuick3DModel::texelsPerUnitChanged()
    self.uglySide.call('ritual_ZN13QQuick3DModel20texelsPerUnitChangedEv')

  def motionVectorEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::motionVectorEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#motionVectorEnabledChanged
    """
    #  void QQuick3DModel::motionVectorEnabledChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel26motionVectorEnabledChangedEv',
    )

  def motionVectorScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::motionVectorScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#motionVectorScaleChanged
    """
    #  void QQuick3DModel::motionVectorScaleChanged()
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel24motionVectorScaleChangedEv',
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DModel::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DModel::updateSpatialNode(QSSGRenderGraphObject *node)
    ritual = (
        'ritual_ZN13QQuick3DModel17updateSpatialNodeEP21QSSGRenderGraphObje'
        'ct')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QQuick3DModel17updateSpatialNodeEP21QSSGRenderGra'
          'phObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DModel::markAllDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#markAllDirty
    """
    #  void QQuick3DModel::markAllDirty()
    ritual = 'ritual_ZN13QQuick3DModel12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQuick3DModel12markAllDirtyEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DModel::itemChange(ItemChange a0, const
    ItemChangeData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DModel::itemChange(ItemChange a0, const ItemChangeData
    #      &a1)
    ritual = (
        'ritual_ZN13QQuick3DModel10itemChangeEN14QQuick3DObject10ItemChange'
        'ERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QQuick3DModel10itemChangeEN14QQuick3DObject10Item'
          'ChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  @overload(QObject)
  @overload(NoneType)
  def onMaterialDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::onMaterialDestroyed(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#onMaterialDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::onMaterialDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel19onMaterialDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def onMorphTargetDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DModel::onMorphTargetDestroyed(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#onMorphTargetDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::onMorphTargetDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel22onMorphTargetDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QSSGModelDirtyType)
  def markDirty(self, type: QSSGModelDirtyType) -> None:
    """
    Calls Qt's 'void QQuick3DModel::markDirty(QSSGModelDirtyType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dmodel.html#markDirty

    Parameters
    ----------

    type : QSSGModelDirtyType
      Passed on as its number.
    """
    #  void QQuick3DModel::markDirty(QSSGModelDirtyType type)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel9markDirtyENS_18QSSGModelDirtyTypeE',
        type.value,
    )

  @overload(QQuick3DSceneManager)
  @overload(NoneType)
  def updateSceneManager(
      self,
      sceneManager: Optional[QQuick3DSceneManager],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DModel::updateSceneManager(QQuick3DSceneManager
    *sceneManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dmodel.html#updateSceneManager

    Parameters
    ----------

    sceneManager : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DModel::updateSceneManager(QQuick3DSceneManager
    #      *sceneManager)
    self.uglySide.call(
        'ritual_ZN13QQuick3DModel18updateSceneManagerEP20QQuick3DSceneManag'
        'er',
        self._addressOf(sceneManager),
    )

  @staticmethod
  def materials(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DMaterial> QQuick3DModel::materials()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DModel.materials' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DMaterial> QQuick3DModel::materials()': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def morphTargets(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DMorphTarget>
    QQuick3DModel::morphTargets()': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQuick3DModel.morphTargets' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DMorphTarget> "
        "QQuick3DModel::morphTargets()': gives a type Python has no way to "
        "take yet.")


#  Qt's 'QList<QQuick3DModel *>': the list of QQuick3DModel, which
#  'QList[QQuick3DModel]' gives. It is made here, so that there is one as
#  soon as there can be a QQuick3DModel.
QList.createSpecialization(
    QQuick3DModel, 'address',
    make='ritual_list_make_QQuick3DModel_ptr',
    add='ritual_list_add_QQuick3DModel_ptr',
    size='ritual_list_size_QQuick3DModel_ptr',
    at='ritual_list_at_QQuick3DModel_ptr',
    drop='ritual_list_drop_QQuick3DModel_ptr',
)
