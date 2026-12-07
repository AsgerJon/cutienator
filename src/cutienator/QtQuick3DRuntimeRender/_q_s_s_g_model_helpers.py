"""
QSSGModelHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost, save '_createResourceIdList',
#  '_cuteMaterialList', 'setModelMaterials', written by hand on 2026-12-07
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGNodeId
from . import QSSGPrepContextId, QSSGRenderablesId

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Union

  from ..QtGui import QMatrix4x4
  from . import QSSGFrameData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSSGFrameData = WAIT['QSSGFrameData']


class QSSGModelHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGModelHelpers: a plain Python object standing in
  front of one C++ QSSGModelHelpers.

  C++ hands a QSSGModelHelpers around as a copy, so every C++
  QSSGModelHelpers behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGModelHelpers that has a ritual and that Python
  can call so far, 7 names in all: 'setModelMaterials', 'getGlobalTransform',
  'getLocalTransform', 'getGlobalOpacity', 'getLocalOpacity',
  'setGlobalTransform', 'setGlobalOpacity'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGModelHelpers::~QSSGModelHelpers()': the destructor: Python
    removes its C++ QSSGModelHelpers by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QSSGModelHelpers is created at the first use, not by
    'QSSGModelHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGModelHelpers back gives a copy the ritual made
    for Python, in a new cute QSSGModelHelpers.
  - Qt's 'setModelMaterials' is written by hand: its 'MaterialList' is a
    cute 'QList[QSSGResourceId]', or a list or tuple of Python of
    'QSSGResourceId' members, whose rituals are written by hand in
    QtQuick3DUtils, since Qt declares the enum 'QSSGResourceId' in no
    class; see '_createResourceIdList'. A QSSGFrameData with no context is
    refused there with 'ValueError', since Qt reads through its context
    with no check.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId, QSSGPrepContextId)
  def getGlobalTransform(
      frameData: QSSGFrameData,
      model: QSSGNodeId,
      prepId: QSSGPrepContextId,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const
    QSSGFrameData &frameData, QSSGNodeId model, QSSGPrepContextId prepId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getGlobalTransform

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    model : QSSGNodeId
      Passed on as its number.

    prepId : QSSGPrepContextId
      Passed on as its number.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const QSSGFrameData
    #      &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers18getGlobalTransformERK13QSSGFrameData1'
        '0QSSGNodeId17QSSGPrepContextId',
        CuteMixin._valueOf(frameData), model.value, prepId.value,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  def getLocalTransform(
      frameData: QSSGFrameData,
      model: QSSGNodeId,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGModelHelpers::getLocalTransform(const
    QSSGFrameData &frameData, QSSGNodeId model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getLocalTransform

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    model : QSSGNodeId
      Passed on as its number.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGModelHelpers::getLocalTransform(const QSSGFrameData
    #      &frameData, QSSGNodeId model)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers17getLocalTransformERK13QSSGFrameData10'
        'QSSGNodeId',
        CuteMixin._valueOf(frameData), model.value,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  def getGlobalOpacity(frameData: QSSGFrameData, model: QSSGNodeId) -> float:
    """
    Calls Qt's 'float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    &frameData, QSSGNodeId model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getGlobalOpacity

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    model : QSSGNodeId
      Passed on as its number.
    """
    #  float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    #      &frameData, QSSGNodeId model)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers16getGlobalOpacityERK13QSSGFrameData10Q'
        'SSGNodeId',
        CuteMixin._valueOf(frameData), model.value,
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId, QSSGPrepContextId)
  def getGlobalOpacity(
      frameData: QSSGFrameData,
      model: QSSGNodeId,
      prepId: QSSGPrepContextId,
  ) -> float:
    """
    Calls Qt's 'float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    &frameData, QSSGNodeId model, QSSGPrepContextId prepId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getGlobalOpacity

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    model : QSSGNodeId
      Passed on as its number.

    prepId : QSSGPrepContextId
      Passed on as its number.
    """
    #  float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    #      &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers16getGlobalOpacityERK13QSSGFrameData10Q'
        'SSGNodeId17QSSGPrepContextId',
        CuteMixin._valueOf(frameData), model.value, prepId.value,
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  def getLocalOpacity(frameData: QSSGFrameData, model: QSSGNodeId) -> float:
    """
    Calls Qt's 'float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData
    &frameData, QSSGNodeId model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getLocalOpacity

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    model : QSSGNodeId
      Passed on as its number.
    """
    #  float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData
    #      &frameData, QSSGNodeId model)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers15getLocalOpacityERK13QSSGFrameData10QS'
        'SGNodeId',
        CuteMixin._valueOf(frameData), model.value,
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, QMatrix4x4)
  def setGlobalTransform(
      frameData: QSSGFrameData,
      prepId: QSSGRenderablesId,
      model: QSSGNodeId,
      transform: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData
    &frameData, QSSGRenderablesId prepId, QSSGNodeId model, const QMatrix4x4
    &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setGlobalTransform

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    prepId : QSSGRenderablesId
      Passed on as its number.

    model : QSSGNodeId
      Passed on as its number.

    transform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData
    #      &frameData, QSSGRenderablesId prepId, QSSGNodeId model, const
    #      QMatrix4x4 &transform)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers18setGlobalTransformERK13QSSGFrameData1'
        '7QSSGRenderablesId10QSSGNodeIdRK10QMatrix4x4',
        CuteMixin._valueOf(frameData), prepId.value, model.value,
        CuteMixin._valueOf(transform),
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, float)
  def setGlobalOpacity(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      model: QSSGNodeId,
      opacity: float,
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model, float
    opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setGlobalOpacity

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    model : QSSGNodeId
      Passed on as its number.

    opacity : float
      Passed on as it is.
    """
    #  void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    #      float opacity)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers16setGlobalOpacityERK13QSSGFrameData17Q'
        'SSGRenderablesId10QSSGNodeIdf',
        CuteMixin._valueOf(frameData), renderablesId.value, model.value,
        opacity,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGModelHelpers'

  #  Qt's '~QSSGModelHelpers()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGModelHelpers behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSSGModelHelpersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGModelHelpers:
    """
    Gives a new QSSGModelHelpers made by Qt's copy constructor: a C++
    QSSGModelHelpers of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGModelHelpers(self)

  def __deepcopy__(self, memo: dict) -> QSSGModelHelpers:
    """As '__copy__': C++ copies a QSSGModelHelpers whole."""
    return QSSGModelHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGModelHelpers) -> None:
    """
    Notes what was given, for Qt's 'QSSGModelHelpers::QSSGModelHelpers(const
    QSSGModelHelpers &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#QSSGModelHelpers

    Parameters
    ----------

    other : QSSGModelHelpers
      Passed on as a value: Qt reads the C++ QSSGModelHelpers, which stays
      Python's own.
    """
    #  QSSGModelHelpers::QSSGModelHelpers(const QSSGModelHelpers &other)
    self._noteCreation(QSSGModelHelpers, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGModelHelpersC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def _createResourceIdList() -> type:
    """
    Completes and gives the class of Qt's 'QList<QSSGResourceId>', Qt's
    'QSSGModelHelpers::MaterialList', which 'QList[QSSGResourceId]' gives,
    on the rituals written by hand on 2026-12-07 in 'q_list_of_ids.cpp' of
    QtQuick3DUtils. Qt declares the enum 'QSSGResourceId' in no class, so
    no class file completes this list as the class files complete the
    lists of their own enums. Called at the end of this file, and by
    'setModelMaterials'; completing it again changes nothing.
    """
    from ..QtCore import QList
    from ..QtQuick3DUtils import QSSGResourceId
    return QList.createSpecialization(
        QSSGResourceId, 'enum',
        make='ritual_cute_resource_id_list_make',
        add='ritual_cute_resource_id_list_add',
        size='ritual_cute_resource_id_list_size',
        at='ritual_cute_resource_id_list_at',
        drop='ritual_cute_resource_id_list_drop',
    )

  @staticmethod
  def _cuteMaterialList(materials: Any) -> QList[QSSGResourceId]:
    """
    Gives the cute 'QList[QSSGResourceId]' Qt's 'MaterialList' takes: the
    list itself, or a new one made of a list or tuple of Python of
    'QSSGResourceId' members, as 'QSSGFrameData' and
    'QQuick3DExtensionHelpers.getResourceId' give them. Written by hand
    for 'setModelMaterials'.

    Raises
    ------

    TypeException
      'materials' is no such list, nor a list or tuple of Python.

    TypeError
      An element of a list or tuple of Python is no 'QSSGResourceId'.

    OverflowError
      An element has a number the 64 bits of Qt's enum do not hold.
    """
    from worktoy.waitaminute import TypeException
    from ..QtQuick3DUtils import QSSGResourceId
    specialization = QSSGModelHelpers._createResourceIdList()
    if isinstance(materials, specialization):
      return materials
    if not isinstance(materials, (list, tuple)):
      raise TypeException(
          'materials', materials, specialization, list, tuple)
    for material in materials:
      #  An element of another class is refused by the list, with
      #  'TypeError'; the number of a member is checked here, since the
      #  64 bits of the ritual would cut it silently.
      if not isinstance(material, QSSGResourceId):
        continue
      number = material.value
      if not 0 <= number <= 2 ** 64 - 1:
        infoSpec = """Qt keeps a 'QSSGResourceId' in 64 bits, which do not
        hold the number %d."""
        raise OverflowError(' '.join((infoSpec % number).split()))
    return specialization(list(materials))

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, list)
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, tuple)
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, CuteMixin)
  def setModelMaterials(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      model: QSSGNodeId,
      materials: Union[QList[QSSGResourceId], list, tuple],
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    MaterialList materials)': gives the model the materials, in the
    renderables of 'renderablesId'. Written by hand: Qt's 'MaterialList' is
    'QList<QSSGResourceId>', whose rituals are written by hand; see
    '_createResourceIdList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setModelMaterials

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own. Qt reads the current layer of its context, so it is
      one Qt gave, as in 'QSSGRenderExtension.prepareData'. One with no
      context is refused here, since Qt reads through it with no check.

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    model : QSSGNodeId
      Passed on as its number. Qt reads the model at it, so it is an id Qt
      gave, as 'QQuick3DExtensionHelpers.getNodeId' gives.

    materials : Union[QList[QSSGResourceId], list, tuple]
      A cute 'QList[QSSGResourceId]', or a list or tuple of Python of
      'QSSGResourceId' members it is made of; passed on as a value, which
      Qt copies.

    Raises
    ------

    TypeException
      'materials' is no list; see '_cuteMaterialList'.

    TypeError
      An element of 'materials' is no 'QSSGResourceId'.

    OverflowError
      An element has a number the 64 bits of Qt's enum do not hold.

    ValueError
      'frameData' has no context, or its context no renderer; see
      'QSSGFrameData._cuteNeedsContext'.
    """
    held = QSSGModelHelpers._cuteMaterialList(materials)
    frameData._cuteNeedsContext('QSSGModelHelpers::setModelMaterials')
    #  void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    #      MaterialList materials)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers17setModelMaterialsERK13QSSGFrameData17Q'
        'SSGRenderablesId10QSSGNodeId5QListI14QSSGResourceIdE',
        CuteMixin._valueOf(frameData), renderablesId.value, model.value,
        CuteMixin._valueOf(held),
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, list)
  @overload(QSSGFrameData, QSSGRenderablesId, tuple)
  @overload(QSSGFrameData, QSSGRenderablesId, CuteMixin)
  def setModelMaterials(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      materials: Union[QList[QSSGResourceId], list, tuple],
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, MaterialList materials)':
    gives every model in the renderables of 'renderablesId' the materials.
    Written by hand, as the other form.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setModelMaterials

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own. Qt reads the current layer of its context, so it is
      one Qt gave, as in 'QSSGRenderExtension.prepareData'. One with no
      context is refused here, since Qt reads through it with no check.

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    materials : Union[QList[QSSGResourceId], list, tuple]
      A cute 'QList[QSSGResourceId]', or a list or tuple of Python of
      'QSSGResourceId' members it is made of; passed on as a value, which
      Qt copies.

    Raises
    ------

    TypeException
      'materials' is no list; see '_cuteMaterialList'.

    TypeError
      An element of 'materials' is no 'QSSGResourceId'.

    OverflowError
      An element has a number the 64 bits of Qt's enum do not hold.

    ValueError
      'frameData' has no context, or its context no renderer; see
      'QSSGFrameData._cuteNeedsContext'.
    """
    held = QSSGModelHelpers._cuteMaterialList(materials)
    frameData._cuteNeedsContext('QSSGModelHelpers::setModelMaterials')
    #  void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, MaterialList
    #      materials)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGModelHelpers17setModelMaterialsERK13QSSGFrameData17Q'
        'SSGRenderablesId5QListI14QSSGResourceIdE',
        CuteMixin._valueOf(frameData), renderablesId.value,
        CuteMixin._valueOf(held),
    )


#  Qt's 'QList<QSSGResourceId>', its 'QSSGModelHelpers::MaterialList',
#  which 'QList[QSSGResourceId]' gives, completed here, beside the function
#  taking it (by hand, 2026-12-07).
QSSGModelHelpers._createResourceIdList()
