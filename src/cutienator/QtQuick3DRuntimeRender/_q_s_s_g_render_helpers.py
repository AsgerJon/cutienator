"""
QSSGRenderHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost, save '_cuteNodeIdList',
#  'createRenderables', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGCameraId
from . import QSSGPrepContextId, QSSGPrepResultId, QSSGRenderablesFilters
from . import QSSGRenderablesId

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Union

  from ..QtGui import QRhiRenderPassDescriptor
  from . import QSSGFrameData, QSSGRenderExtension
  from . import QSSGRhiGraphicsPipelineState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QSSGFrameData = WAIT['QSSGFrameData']
  QSSGRenderExtension = WAIT['QSSGRenderExtension']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderHelpers: a plain Python object standing in
  front of one C++ QSSGRenderHelpers.

  C++ hands a QSSGRenderHelpers around as a copy, so every C++
  QSSGRenderHelpers behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderHelpers that has a ritual and that Python
  can call so far, 5 names in all: 'createRenderables', 'prepareForRender',
  'commit', 'prepareRenderables', 'renderRenderables'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderHelpers::~QSSGRenderHelpers()': the destructor: Python
    removes its C++ QSSGRenderHelpers by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderHelpers is created at the first use, not by
    'QSSGRenderHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderHelpers back gives a copy the ritual made
    for Python, in a new cute QSSGRenderHelpers.
  - Qt's 'createRenderables' is written by hand: its 'QSSGNodeIdList' is a
    cute 'QList[QSSGNodeId]', or a list or tuple of Python of 'QSSGNodeId'
    members, whose rituals are written by hand in QtQuick3DUtils, since Qt
    declares the enum 'QSSGNodeId' in no class; see
    'QSSGFrameData._createNodeIdList'. For a list that is not empty, a
    QSSGFrameData with no context is refused with 'ValueError', since Qt
    reads through its context with no check.
  """

  #  The enums Qt writes inside QSSGRenderHelpers, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class CreateFlag(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGRenderHelpers::CreateFlag' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QSSGRenderHelpers::CreateFlags'. C++ keeps these names inside the enum,
    so the class that holds the enum does not have them.
    """

    NULL = 0x0
    Recurse = 0x1
    Steal = 0x2

  CreateFlags = CreateFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderExtension, QSSGCameraId)
  @overload(QSSGFrameData, QSSGRenderExtension, QSSGCameraId, int)
  def prepareForRender(
      frameData: QSSGFrameData,
      ext: QSSGRenderExtension,
      cameraId: QSSGCameraId,
      slot: int = 0,
  ) -> QSSGPrepContextId:
    """
    Calls Qt's 'QSSGPrepContextId QSSGRenderHelpers::prepareForRender(const
    QSSGFrameData &frameData, const QSSGRenderExtension &ext, QSSGCameraId
    cameraId, quint32 slot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#prepareForRender

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    ext : QSSGRenderExtension
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    cameraId : QSSGCameraId
      Passed on as its number.

    slot : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QSSGPrepContextId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGPrepContextId(number)' gives.
    """
    #  QSSGPrepContextId QSSGRenderHelpers::prepareForRender(const
    #      QSSGFrameData &frameData, const QSSGRenderExtension &ext,
    #      QSSGCameraId cameraId, quint32 slot)
    return QSSGPrepContextId(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGRenderHelpers16prepareForRenderERK13QSSGFrameDataRK'
        '19QSSGRenderExtension12QSSGCameraIdj',
        CuteMixin._valueOf(frameData), CuteMixin._addressOf(ext),
        cameraId.value, slot,
    ))

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepContextId, QSSGRenderablesId)
  @overload(QSSGFrameData, QSSGPrepContextId, QSSGRenderablesId, float)
  def commit(
      frameData: QSSGFrameData,
      prepId: QSSGPrepContextId,
      renderablesId: QSSGRenderablesId,
      lodThreshold: float = 1.0,
  ) -> QSSGPrepResultId:
    """
    Calls Qt's 'QSSGPrepResultId QSSGRenderHelpers::commit(const
    QSSGFrameData &frameData, QSSGPrepContextId prepId, QSSGRenderablesId
    renderablesId, float lodThreshold)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderhelpers.html#commit

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    prepId : QSSGPrepContextId
      Passed on as its number.

    renderablesId : QSSGRenderablesId
      Passed on as its number.

    lodThreshold : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    Returns
    -------

    QSSGPrepResultId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGPrepResultId(number)'
      gives.
    """
    #  QSSGPrepResultId QSSGRenderHelpers::commit(const QSSGFrameData
    #      &frameData, QSSGPrepContextId prepId, QSSGRenderablesId
    #      renderablesId, float lodThreshold)
    return QSSGPrepResultId(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGRenderHelpers6commitERK13QSSGFrameData17QSSGPrepCon'
        'textId17QSSGRenderablesIdf',
        CuteMixin._valueOf(frameData), prepId.value, renderablesId.value,
        lodThreshold,
    ))

  @staticmethod
  @overload(
      QSSGFrameData, QSSGPrepResultId, QRhiRenderPassDescriptor,
      QSSGRhiGraphicsPipelineState,
  )
  @overload(
      QSSGFrameData, QSSGPrepResultId, NoneType,
      QSSGRhiGraphicsPipelineState,
  )
  @overload(
      QSSGFrameData, QSSGPrepResultId, QRhiRenderPassDescriptor,
      QSSGRhiGraphicsPipelineState, QSSGRenderablesFilters,
  )
  @overload(
      QSSGFrameData, QSSGPrepResultId, NoneType,
      QSSGRhiGraphicsPipelineState, QSSGRenderablesFilters,
  )
  def prepareRenderables(
      frameData: QSSGFrameData,
      prepId: QSSGPrepResultId,
      renderPassDescriptor: Optional[QRhiRenderPassDescriptor],
      ps: QSSGRhiGraphicsPipelineState,
      filter: QSSGRenderablesFilters = QSSGRenderablesFilters.All,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderHelpers::prepareRenderables(const
    QSSGFrameData &frameData, QSSGPrepResultId prepId,
    QRhiRenderPassDescriptor *renderPassDescriptor,
    QSSGRhiGraphicsPipelineState &ps, QSSGRenderablesFilters filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#prepareRenderables

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    prepId : QSSGPrepResultId
      Passed on as its number.

    renderPassDescriptor : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : QSSGRhiGraphicsPipelineState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    filter : QSSGRenderablesFilters
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderablesFilters.All.
    """
    #  void QSSGRenderHelpers::prepareRenderables(const QSSGFrameData
    #      &frameData, QSSGPrepResultId prepId, QRhiRenderPassDescriptor
    #      *renderPassDescriptor, QSSGRhiGraphicsPipelineState &ps,
    #      QSSGRenderablesFilters filter)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGRenderHelpers18prepareRenderablesERK13QSSGFrameData'
        '16QSSGPrepResultIdP24QRhiRenderPassDescriptorR28QSSGRhiGraphicsPip'
        'elineState6QFlagsI21QSSGRenderablesFilterE',
        CuteMixin._valueOf(frameData), prepId.value,
        CuteMixin._addressOf(renderPassDescriptor), CuteMixin._addressOf(ps),
        filter.value,
    )

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepResultId)
  def renderRenderables(
      frameData: QSSGFrameData,
      prepId: QSSGPrepResultId,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderHelpers::renderRenderables(const QSSGFrameData
    &frameData, QSSGPrepResultId prepId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#renderRenderables

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    prepId : QSSGPrepResultId
      Passed on as its number.
    """
    #  void QSSGRenderHelpers::renderRenderables(const QSSGFrameData
    #      &frameData, QSSGPrepResultId prepId)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGRenderHelpers17renderRenderablesERK13QSSGFrameData1'
        '6QSSGPrepResultId',
        CuteMixin._valueOf(frameData), prepId.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderHelpers'

  #  Qt's '~QSSGRenderHelpers()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGRenderHelpers behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSSGRenderHelpersD1Ev'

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

  def __copy__(self) -> QSSGRenderHelpers:
    """
    Gives a new QSSGRenderHelpers made by Qt's copy constructor: a C++
    QSSGRenderHelpers of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRenderHelpers(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderHelpers:
    """As '__copy__': C++ copies a QSSGRenderHelpers whole."""
    return QSSGRenderHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderHelpers::QSSGRenderHelpers()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#QSSGRenderHelpers
    """
    #  QSSGRenderHelpers::QSSGRenderHelpers()
    self._noteCreation(QSSGRenderHelpers, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGRenderHelpersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderHelpers::QSSGRenderHelpers(const QSSGRenderHelpers &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#QSSGRenderHelpers

    Parameters
    ----------

    other : QSSGRenderHelpers
      Passed on as a value: Qt reads the C++ QSSGRenderHelpers, which stays
      Python's own.
    """
    #  QSSGRenderHelpers::QSSGRenderHelpers(const QSSGRenderHelpers &other)
    self._noteCreation(QSSGRenderHelpers, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGRenderHelpersC1ERKS_',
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
  def _cuteNodeIdList(nodes: Any) -> QList[QSSGNodeId]:
    """
    Gives the cute 'QList[QSSGNodeId]' Qt's 'QSSGNodeIdList' takes: the
    list itself, or a new one made of a list or tuple of Python of
    'QSSGNodeId' members, as 'QSSGFrameData.getLayerNodes' and
    'QQuick3DExtensionHelpers.getNodeId' give them. The class of the list
    is completed by 'QSSGFrameData._createNodeIdList'. Written by hand for
    'createRenderables'.

    Raises
    ------

    TypeException
      'nodes' is no such list, nor a list or tuple of Python.

    TypeError
      An element of a list or tuple of Python is no 'QSSGNodeId'.

    OverflowError
      An element has a number the 64 bits of Qt's enum do not hold.
    """
    from worktoy.waitaminute import TypeException
    from ..QtQuick3DUtils import QSSGNodeId
    from . import QSSGFrameData
    specialization = QSSGFrameData._createNodeIdList()
    if isinstance(nodes, specialization):
      return nodes
    if not isinstance(nodes, (list, tuple)):
      raise TypeException('nodes', nodes, specialization, list, tuple)
    for node in nodes:
      #  An element of another class is refused by the list, with
      #  'TypeError'; the number of a member is checked here, since the
      #  64 bits of the ritual would cut it silently.
      if not isinstance(node, QSSGNodeId):
        continue
      if not 0 <= node.value <= 2 ** 64 - 1:
        infoSpec = """Qt keeps a 'QSSGNodeId' in 64 bits, which do not hold
        the number %d."""
        raise OverflowError(' '.join((infoSpec % node.value).split()))
    return specialization(list(nodes))

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepContextId, list)
  @overload(QSSGFrameData, QSSGPrepContextId, tuple)
  @overload(QSSGFrameData, QSSGPrepContextId, CuteMixin)
  @overload(QSSGFrameData, QSSGPrepContextId, list, CreateFlags)
  @overload(QSSGFrameData, QSSGPrepContextId, tuple, CreateFlags)
  @overload(QSSGFrameData, QSSGPrepContextId, CuteMixin, CreateFlags)
  def createRenderables(
      frameData: QSSGFrameData,
      prepId: QSSGPrepContextId,
      nodes: Union[QList[QSSGNodeId], list, tuple],
      flags: CreateFlags = CreateFlag.NULL,
  ) -> QSSGRenderablesId:
    """
    Calls Qt's 'QSSGRenderablesId QSSGRenderHelpers::createRenderables(const
    QSSGFrameData &frameData, QSSGPrepContextId prepId, const QSSGNodeIdList
    &nodes, CreateFlags flags)': makes the renderables of the nodes, for
    the preparation context 'prepId'. Written by hand: Qt's
    'QSSGNodeIdList' is a cute 'QList[QSSGNodeId]', whose rituals are
    written by hand; see 'QSSGFrameData._createNodeIdList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#createRenderables

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own. For a list that is not empty Qt reads the current layer
      of its context, so it is one Qt gave, as in
      'QSSGRenderExtension.prepareData'; one with no context is then
      refused here, since Qt reads through it with no check.

    prepId : QSSGPrepContextId
      Passed on as its number.

    nodes : Union[QList[QSSGNodeId], list, tuple]
      A cute 'QList[QSSGNodeId]', or a list or tuple of Python of
      'QSSGNodeId' members it is made of; passed on as the address of the
      C++ list, which Qt reads.

    flags : CreateFlags
      Passed on as its number. May be left out, as in Qt: it is then
      CreateFlag.NULL, Qt's 'CreateFlag::None'.

    Returns
    -------

    QSSGRenderablesId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderablesId(number)' gives. 'QSSGRenderablesId.Invalid' for an
      empty list.

    Raises
    ------

    TypeException
      'nodes' is no list; see '_cuteNodeIdList'.

    TypeError
      An element of 'nodes' is no 'QSSGNodeId'.

    OverflowError
      An element has a number the 64 bits of Qt's enum do not hold.

    ValueError
      The list is not empty and 'frameData' has no context, or its context
      no renderer; see 'QSSGFrameData._cuteNeedsContext'.
    """
    held = QSSGRenderHelpers._cuteNodeIdList(nodes)
    if len(held) > 0:
      frameData._cuteNeedsContext('QSSGRenderHelpers::createRenderables')
    #  QSSGRenderablesId QSSGRenderHelpers::createRenderables(const
    #      QSSGFrameData &frameData, QSSGPrepContextId prepId, const
    #      QSSGNodeIdList &nodes, CreateFlags flags)
    return QSSGRenderablesId(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGRenderHelpers17createRenderablesERK13QSSGFrameData17'
        'QSSGPrepContextIdRK5QListI10QSSGNodeIdE6QFlagsINS_10CreateFlagEE',
        CuteMixin._valueOf(frameData), prepId.value,
        CuteMixin._valueOf(held), flags.value,
    ))
