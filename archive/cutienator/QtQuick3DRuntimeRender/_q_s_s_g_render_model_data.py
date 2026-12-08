"""
QSSGRenderModelData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderModelData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGRenderGraphObject, QSSGRenderMesh, QSSGRenderModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderModel = WAIT['QSSGRenderModel']


class QSSGRenderModelData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderModelData: a plain Python object standing
  in front of one C++ QSSGRenderModelData.

  What exists
  -----------

  Every function of Qt's QSSGRenderModelData that has a ritual and that
  Python can call so far, 3 names in all: 'getMesh', 'getMaterials',
  'getThreadPoolThreshold'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QSSGRenderModelData that Python can read are attributes, 3 in all: 'm_gnd',
  'm_version', 'm_threadPoolThreshold'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderModelData::QSSGRenderModelData(const
    QSSGGlobalRenderNodeDataPtr &globalNodeData)': names
    'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.
  - Qt's 'ModelViewProjections
    QSSGRenderModelData::getModelViewProjection(QSSGRenderNodeHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'ModelViewProjections
    QSSGRenderModelData::getModelViewProjection(const QSSGRenderModel &model)
    const': gives a type Python has no way to take yet.
  - Qt's 'QMatrix3x3
    QSSGRenderModelData::getNormalMatrix(QSSGRenderNodeHandle h, QMatrix3x3
    defaultValue) const': takes a type Python has no way to hand over yet.
  - Qt's 'QMatrix3x3 QSSGRenderModelData::getNormalMatrix(const
    QSSGRenderModel &model) const': gives a type Python has no way to take
    yet.
  - Qt's 'const QSSGGlobalRenderNodeDataPtr
    &QSSGRenderModelData::globalNodeData() const': gives
    'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute class yet.
  - Qt's 'void QSSGRenderModelData::updateModelData(QSSGModelsView &models,
    QSSGRenderer *renderer, const QSSGRenderCameraDataList
    &renderCameraData)': names 'QSSGModelsView', which has no cute class yet.
  - Qt's 'void QSSGRenderModelData::prepareMeshData(const QSSGModelsView
    &models, QSSGRenderer *renderer)': names 'QSSGModelsView', which has no
    cute class yet.
  - Qt's 'void QSSGRenderModelData::prepareMaterials(const QSSGModelsView
    &models)': names 'QSSGModelsView', which has no cute class yet.
  - Qt's 'writes the data member QSSGGlobalRenderNodeDataPtr
    QSSGRenderModelData::m_gnd': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderModelData is created at the first use, not by
    'QSSGRenderModelData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderModelData.
  - Each name of Qt's QSSGRenderModelData that has no cute function yet,
    '__init__', 'getModelViewProjection', 'getNormalMatrix',
    'globalNodeData', 'prepareMaterials', 'prepareMeshData',
    'updateModelData', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getThreadPoolThreshold() -> int:
    """
    Calls Qt's 'quint32 QSSGRenderModelData::getThreadPoolThreshold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermodeldata.html#getThreadPoolThreshold
    """
    #  quint32 QSSGRenderModelData::getThreadPoolThreshold()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRenderModelData22getThreadPoolThresholdEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderModelData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderModelData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_gnd = Field()
  m_version = Field()
  m_threadPoolThreshold = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_gnd.GET
  def _getM_gnd(self) -> Optional[QSSGGlobalRenderNodeData]:
    """
    Reads Qt's data member 'QSSGGlobalRenderNodeDataPtr
    QSSGRenderModelData::m_gnd'.
    """
    #  reads the data member QSSGGlobalRenderNodeDataPtr
    #      QSSGRenderModelData::m_gnd
    address = self.uglySide.call('ritual_get_19QSSGRenderModelData5m_gnd')
    from . import QSSGGlobalRenderNodeData
    return QSSGGlobalRenderNodeData._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderModelData__ssp_QSSGGlobalRenderNodeData')

  @m_version.GET
  def _getM_version(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderModelData::m_version'.
    """
    #  reads the data member quint32 QSSGRenderModelData::m_version
    return self.uglySide.call('ritual_get_19QSSGRenderModelData9m_version')

  @m_threadPoolThreshold.GET
  def _getM_threadPoolThreshold(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRenderModelData::m_threadPoolThreshold'.
    """
    #  reads the data member const quint32
    #      QSSGRenderModelData::m_threadPoolThreshold
    return self.uglySide.call(
        'ritual_get_19QSSGRenderModelData21m_threadPoolThreshold',
    )

  @overload(QSSGRenderModel)
  def getMesh(self, model: QSSGRenderModel) -> Optional[QSSGRenderMesh]:
    """
    Calls Qt's 'QSSGRenderMesh *QSSGRenderModelData::getMesh(const
    QSSGRenderModel &model) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendermodeldata.html#getMesh

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRenderMesh]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderMesh *QSSGRenderModelData::getMesh(const QSSGRenderModel
    #      &model) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGRenderModelData7getMeshERK15QSSGRenderModel',
        self._addressOf(model),
    )
    from . import QSSGRenderMesh
    return QSSGRenderMesh._cuteAt(address)

  @overload(QSSGRenderModel)
  def getMaterials(
      self,
      model: QSSGRenderModel,
  ) -> QList[QSSGRenderGraphObject]:
    """
    Calls Qt's 'MaterialList QSSGRenderModelData::getMaterials(const
    QSSGRenderModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermodeldata.html#getMaterials

    Parameters
    ----------

    model : QSSGRenderModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QList[QSSGRenderGraphObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  MaterialList QSSGRenderModelData::getMaterials(const QSSGRenderModel
    #      &model) const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGRenderModelData12getMaterialsERK15QSSGRenderModel',
        self._addressOf(model),
    )
    from . import QSSGRenderGraphObject
    return QList[QSSGRenderGraphObject]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_version.SET
  def _setM_version(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderModelData::m_version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_version', value, int)
    #  writes the data member quint32 QSSGRenderModelData::m_version
    self.uglySide.call('ritual_set_19QSSGRenderModelData9m_version', value)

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
    Qt's 'QSSGRenderModelData::QSSGRenderModelData(const
    QSSGGlobalRenderNodeDataPtr &globalNodeData)': names
    'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.__init__' has no cute function yet. Qt's "
        "'QSSGRenderModelData::QSSGRenderModelData(const "
        "QSSGGlobalRenderNodeDataPtr &globalNodeData)': names "
        "'QSSGGlobalRenderNodeDataPtr', which has no cute class yet.")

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
  def getModelViewProjection(*__, **_) -> Never:
    """
    - Qt's 'ModelViewProjections
      QSSGRenderModelData::getModelViewProjection(QSSGRenderNodeHandle h)
      const': takes a type Python has no way to hand over yet.
    - Qt's 'ModelViewProjections
      QSSGRenderModelData::getModelViewProjection(const QSSGRenderModel
      &model) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.getModelViewProjection' has no cute function "
        "yet. Qt's 'ModelViewProjections "
        "QSSGRenderModelData::getModelViewProjection(QSSGRenderNodeHandle "
        "h) const': takes a type Python has no way to hand over yet. Qt's "
        "'ModelViewProjections "
        "QSSGRenderModelData::getModelViewProjection(const QSSGRenderModel "
        "&model) const': gives a type Python has no way to take yet.")

  @staticmethod
  def getNormalMatrix(*__, **_) -> Never:
    """
    - Qt's 'QMatrix3x3
      QSSGRenderModelData::getNormalMatrix(QSSGRenderNodeHandle h, QMatrix3x3
      defaultValue) const': takes a type Python has no way to hand over yet.
    - Qt's 'QMatrix3x3 QSSGRenderModelData::getNormalMatrix(const
      QSSGRenderModel &model) const': gives a type Python has no way to take
      yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.getNormalMatrix' has no cute function yet. "
        "Qt's 'QMatrix3x3 "
        "QSSGRenderModelData::getNormalMatrix(QSSGRenderNodeHandle h, "
        "QMatrix3x3 defaultValue) const': takes a type Python has no way to "
        "hand over yet. Qt's 'QMatrix3x3 "
        "QSSGRenderModelData::getNormalMatrix(const QSSGRenderModel &model) "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def globalNodeData(*__, **_) -> Never:
    """
    Qt's 'const QSSGGlobalRenderNodeDataPtr
    &QSSGRenderModelData::globalNodeData() const': gives
    'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.globalNodeData' has no cute function yet. "
        "Qt's 'const QSSGGlobalRenderNodeDataPtr "
        "&QSSGRenderModelData::globalNodeData() const': gives "
        "'std::shared_ptr<QSSGGlobalRenderNodeData>', which has no cute "
        "class yet.")

  @staticmethod
  def prepareMaterials(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderModelData::prepareMaterials(const QSSGModelsView
    &models)': names 'QSSGModelsView', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.prepareMaterials' has no cute function yet. "
        "Qt's 'void QSSGRenderModelData::prepareMaterials(const "
        "QSSGModelsView &models)': names 'QSSGModelsView', which has no "
        "cute class yet.")

  @staticmethod
  def prepareMeshData(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderModelData::prepareMeshData(const QSSGModelsView
    &models, QSSGRenderer *renderer)': names 'QSSGModelsView', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.prepareMeshData' has no cute function yet. "
        "Qt's 'void QSSGRenderModelData::prepareMeshData(const "
        "QSSGModelsView &models, QSSGRenderer *renderer)': names "
        "'QSSGModelsView', which has no cute class yet.")

  @staticmethod
  def updateModelData(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderModelData::updateModelData(QSSGModelsView &models,
    QSSGRenderer *renderer, const QSSGRenderCameraDataList
    &renderCameraData)': names 'QSSGModelsView', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRenderModelData.updateModelData' has no cute function yet. "
        "Qt's 'void QSSGRenderModelData::updateModelData(QSSGModelsView "
        "&models, QSSGRenderer *renderer, const QSSGRenderCameraDataList "
        "&renderCameraData)': names 'QSSGModelsView', which has no cute "
        "class yet.")
