"""
QSSGModelHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGNodeId
from . import QSSGPrepContextId, QSSGRenderablesId

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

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
  can call so far, 6 names in all: 'getGlobalTransform', 'getLocalTransform',
  'getGlobalOpacity', 'getLocalOpacity', 'setGlobalTransform',
  'setGlobalOpacity'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    MaterialList materials)': names a list of the enum 'QSSGResourceId',
    which no class declares, so no class has the rituals of its list.
  - Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, MaterialList materials)':
    names a list of the enum 'QSSGResourceId', which no class declares, so no
    class has the rituals of its list.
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
  - Each name of Qt's QSSGModelHelpers that has no cute function yet,
    'setModelMaterials', holds a function that raises 'NotImplementedError',
    and its docstring says why.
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
  def setModelMaterials(*__, **_) -> Never:
    """
    - Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
      MaterialList materials)': names a list of the enum 'QSSGResourceId',
      which no class declares, so no class has the rituals of its list.
    - Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
      &frameData, QSSGRenderablesId renderablesId, MaterialList materials)':
      names a list of the enum 'QSSGResourceId', which no class declares, so
      no class has the rituals of its list.
    """
    raise NotImplementedError(
        "'QSSGModelHelpers.setModelMaterials' has no cute function yet. "
        "Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData "
        "&frameData, QSSGRenderablesId renderablesId, QSSGNodeId model, "
        "MaterialList materials)': names a list of the enum "
        "'QSSGResourceId', which no class declares, so no class has the "
        "rituals of its list. Qt's 'void "
        "QSSGModelHelpers::setModelMaterials(const QSSGFrameData "
        "&frameData, QSSGRenderablesId renderablesId, MaterialList "
        "materials)': names a list of the enum 'QSSGResourceId', which no "
        "class declares, so no class has the rituals of its list.")
