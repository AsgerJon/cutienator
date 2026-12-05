"""
QSSGRenderShadowMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderShadowMap to be private: it declares the class in a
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
from ..QtGui import QRhiTexture
from . import QSSGShadowMapEntry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from ..QtGui import QRhiRenderPassDescriptor, QRhiShaderResourceBindings
  from ..QtGui import QRhiTextureRenderTarget
  from . import QSSGRenderContextInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSize = WAIT['QSize']


class QSSGRenderShadowMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderShadowMap: a plain Python object standing
  in front of one C++ QSSGRenderShadowMap.

  What exists
  -----------

  Every function of Qt's QSSGRenderShadowMap that has a ritual and that
  Python can call so far, 9 names in all: 'releaseCachedResources',
  'shadowMapEntry', 'layerRenderTarget', 'layerRenderPassDescriptor',
  'shadowMapAtlasTexture', 'shadowMapBlueNoiseTexture',
  'shadowMapEntryCount', 'shadowClearSrb', 'addShadowMap'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderShadowMap that Python can read are attributes, 5 in all:
  'm_context', 'm_shadowMapList', 'm_layerDepthStencilBuffers',
  'm_layerRenderTargets', 'm_layerRenderPassDescriptors'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderShadowMap::~QSSGRenderShadowMap()': the destructor:
    Python never removes a C++ QSSGRenderShadowMap.
  - Qt's 'void QSSGRenderShadowMap::addShadowMaps(const QSSGShaderLightList
    &renderableLights)': names 'QSSGShaderLightList', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderShadowMap is created at the first use, not by
    'QSSGRenderShadowMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderShadowMap.
  - Each name of Qt's QSSGRenderShadowMap that has no cute function yet,
    'addShadowMaps', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderShadowMap'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderShadowMap, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_shadowMapList = Field()
  m_layerDepthStencilBuffers = Field()
  m_layerRenderTargets = Field()
  m_layerRenderPassDescriptors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'const QSSGRenderContextInterface &
    QSSGRenderShadowMap::m_context'.
    """
    #  reads the data member const QSSGRenderContextInterface &
    #      QSSGRenderShadowMap::m_context
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderShadowMap9m_context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @m_shadowMapList.GET
  def _getM_shadowMapList(self) -> QList[QSSGShadowMapEntry]:
    """
    Reads Qt's data member 'QVector<QSSGShadowMapEntry>
    QSSGRenderShadowMap::m_shadowMapList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderShadowMap. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGShadowMapEntry>
    #      QSSGRenderShadowMap::m_shadowMapList
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderShadowMap15m_shadowMapList',
    )
    return QList[QSSGShadowMapEntry]._cuteInside(address, self)

  @m_layerDepthStencilBuffers.GET
  def _getM_layerDepthStencilBuffers(self) -> QList[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QVector<QRhiRenderBuffer *>
    QSSGRenderShadowMap::m_layerDepthStencilBuffers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShadowMap. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QRhiRenderBuffer *>
    #      QSSGRenderShadowMap::m_layerDepthStencilBuffers
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderShadowMap26m_layerDepthStencilBuffers',
    )
    from ..QtGui import QRhiRenderBuffer
    return QList[QRhiRenderBuffer]._cuteInside(address, self)

  @m_layerRenderTargets.GET
  def _getM_layerRenderTargets(self) -> QList[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QVector<QRhiTextureRenderTarget *>
    QSSGRenderShadowMap::m_layerRenderTargets' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderShadowMap. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QRhiTextureRenderTarget *>
    #      QSSGRenderShadowMap::m_layerRenderTargets
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderShadowMap20m_layerRenderTargets',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QList[QRhiTextureRenderTarget]._cuteInside(address, self)

  @m_layerRenderPassDescriptors.GET
  def _getM_layerRenderPassDescriptors(
      self,
  ) -> QList[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QVector<QRhiRenderPassDescriptor *>
    QSSGRenderShadowMap::m_layerRenderPassDescriptors' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderShadowMap. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QRhiRenderPassDescriptor *>
    #      QSSGRenderShadowMap::m_layerRenderPassDescriptors
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderShadowMap28m_layerRenderPassDescriptors',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QList[QRhiRenderPassDescriptor]._cuteInside(address, self)

  def shadowMapAtlasTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRenderShadowMap::shadowMapAtlasTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#shadowMapAtlasTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRenderShadowMap::shadowMapAtlasTexture() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGRenderShadowMap21shadowMapAtlasTextureEv',
    )
    return QRhiTexture._cuteAt(address)

  def shadowMapBlueNoiseTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRenderShadowMap::shadowMapBlueNoiseTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#shadowMapBlueNoiseTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRenderShadowMap::shadowMapBlueNoiseTexture() const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGRenderShadowMap25shadowMapBlueNoiseTextureEv',
    )
    return QRhiTexture._cuteAt(address)

  def shadowClearSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QSSGRenderShadowMap::shadowClearSrb() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#shadowClearSrb

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShaderResourceBindings *QSSGRenderShadowMap::shadowClearSrb()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QSSGRenderShadowMap14shadowClearSrbEv',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shadowMapList.SET
  def _setM_shadowMapList(self, value: QList[QSSGShadowMapEntry]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGShadowMapEntry>
    QSSGRenderShadowMap::m_shadowMapList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGShadowMapEntry](value)
    if not isinstance(value, QList[QSSGShadowMapEntry]):
      raise TypeException(
          'm_shadowMapList', value, QList[QSSGShadowMapEntry])
    #  writes the data member QVector<QSSGShadowMapEntry>
    #      QSSGRenderShadowMap::m_shadowMapList
    self.uglySide.call(
        'ritual_set_19QSSGRenderShadowMap15m_shadowMapList',
        self._valueOf(value),
    )

  @m_layerDepthStencilBuffers.SET
  def _setM_layerDepthStencilBuffers(
      self,
      value: QList[QRhiRenderBuffer],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QRhiRenderBuffer *>
    QSSGRenderShadowMap::m_layerDepthStencilBuffers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if isinstance(value, (list, tuple)):
      value = QList[QRhiRenderBuffer](value)
    if not isinstance(value, QList[QRhiRenderBuffer]):
      raise TypeException(
          'm_layerDepthStencilBuffers', value, QList[QRhiRenderBuffer])
    #  writes the data member QVector<QRhiRenderBuffer *>
    #      QSSGRenderShadowMap::m_layerDepthStencilBuffers
    self.uglySide.call(
        'ritual_set_19QSSGRenderShadowMap26m_layerDepthStencilBuffers',
        self._valueOf(value),
    )

  @m_layerRenderTargets.SET
  def _setM_layerRenderTargets(
      self,
      value: QList[QRhiTextureRenderTarget],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QRhiTextureRenderTarget *>
    QSSGRenderShadowMap::m_layerRenderTargets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if isinstance(value, (list, tuple)):
      value = QList[QRhiTextureRenderTarget](value)
    if not isinstance(value, QList[QRhiTextureRenderTarget]):
      raise TypeException(
          'm_layerRenderTargets', value, QList[QRhiTextureRenderTarget])
    #  writes the data member QVector<QRhiTextureRenderTarget *>
    #      QSSGRenderShadowMap::m_layerRenderTargets
    self.uglySide.call(
        'ritual_set_19QSSGRenderShadowMap20m_layerRenderTargets',
        self._valueOf(value),
    )

  @m_layerRenderPassDescriptors.SET
  def _setM_layerRenderPassDescriptors(
      self,
      value: QList[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QRhiRenderPassDescriptor *>
    QSSGRenderShadowMap::m_layerRenderPassDescriptors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if isinstance(value, (list, tuple)):
      value = QList[QRhiRenderPassDescriptor](value)
    if not isinstance(value, QList[QRhiRenderPassDescriptor]):
      raise TypeException(
          'm_layerRenderPassDescriptors', value, QList[QRhiRenderPassDescriptor])
    #  writes the data member QVector<QRhiRenderPassDescriptor *>
    #      QSSGRenderShadowMap::m_layerRenderPassDescriptors
    self.uglySide.call(
        'ritual_set_19QSSGRenderShadowMap28m_layerRenderPassDescriptors',
        self._valueOf(value),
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

  @overload(QSSGRenderContextInterface)
  def __init__(self, inContext: QSSGRenderContextInterface) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShadowMap::QSSGRenderShadowMap(const
    QSSGRenderContextInterface &inContext)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#QSSGRenderShadowMap

    Parameters
    ----------

    inContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderShadowMap::QSSGRenderShadowMap(const
    #      QSSGRenderContextInterface &inContext)
    self._noteCreation(QSSGRenderShadowMap, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRenderShadowMapC1ERK26QSSGRenderContextInterface',
        self._addressOf(inContext),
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

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderShadowMap::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#releaseCachedResources
    """
    #  void QSSGRenderShadowMap::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap22releaseCachedResourcesEv',
    )

  @overload(int)
  def shadowMapEntry(self, lightIdx: int) -> Optional[QSSGShadowMapEntry]:
    """
    Calls Qt's 'QSSGShadowMapEntry *QSSGRenderShadowMap::shadowMapEntry(int
    lightIdx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#shadowMapEntry

    Parameters
    ----------

    lightIdx : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGShadowMapEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGShadowMapEntry *QSSGRenderShadowMap::shadowMapEntry(int lightIdx)
    address = self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap14shadowMapEntryEi', lightIdx,
    )
    return QSSGShadowMapEntry._cuteAt(address)

  @overload(int)
  def layerRenderTarget(
      self,
      layerIndex: int,
  ) -> Optional[QRhiTextureRenderTarget]:
    """
    Calls Qt's 'QRhiTextureRenderTarget
    *QSSGRenderShadowMap::layerRenderTarget(int layerIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#layerRenderTarget

    Parameters
    ----------

    layerIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiTextureRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTextureRenderTarget *QSSGRenderShadowMap::layerRenderTarget(int
    #      layerIndex)
    address = self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap17layerRenderTargetEi', layerIndex,
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @overload(int)
  def layerRenderPassDescriptor(
      self,
      layerIndex: int,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QSSGRenderShadowMap::layerRenderPassDescriptor(int layerIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#layerRenderPassDescriptor

    Parameters
    ----------

    layerIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QSSGRenderShadowMap::layerRenderPassDescriptor(int layerIndex)
    address = self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap25layerRenderPassDescriptorEi',
        layerIndex,
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def shadowMapEntryCount(self) -> int:
    """
    Calls Qt's 'qsizetype QSSGRenderShadowMap::shadowMapEntryCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#shadowMapEntryCount
    """
    #  qsizetype QSSGRenderShadowMap::shadowMapEntryCount()
    return self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap19shadowMapEntryCountEv',
    )

  @overload(
      int, QSize, QList[QSSGShadowMapEntry.AtlasEntry], int,
      QRhiTexture.Format, bool, str,
  )
  def addShadowMap(
      self,
      lightIdx: int,
      size: QSize,
      atlasEntries: QList[QSSGShadowMapEntry.AtlasEntry],
      csmNumSplits: int,
      format: QRhiTexture.Format,
      isPointLight: bool,
      renderNodeObjName: str,
  ) -> Optional[QSSGShadowMapEntry]:
    """
    Calls Qt's 'QSSGShadowMapEntry *QSSGRenderShadowMap::addShadowMap(quint32
    lightIdx, QSize size, QVector<QSSGShadowMapEntry::AtlasEntry>
    atlasEntries, quint32 csmNumSplits, QRhiTexture::Format format, bool
    isPointLight, const QString &renderNodeObjName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadowmap.html#addShadowMap

    Parameters
    ----------

    lightIdx : int
      Passed on as it is.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    atlasEntries : QList[QSSGShadowMapEntry.AtlasEntry]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    csmNumSplits : int
      Passed on as it is.

    format : QRhiTexture.Format
      Passed on as its number.

    isPointLight : bool
      Passed on as it is.

    renderNodeObjName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGShadowMapEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGShadowMapEntry *QSSGRenderShadowMap::addShadowMap(quint32
    #      lightIdx, QSize size, QVector<QSSGShadowMapEntry::AtlasEntry>
    #      atlasEntries, quint32 csmNumSplits, QRhiTexture::Format format,
    #      bool isPointLight, const QString &renderNodeObjName)
    address = self.uglySide.call(
        'ritual_ZN19QSSGRenderShadowMap12addShadowMapEj5QSize5QListIN18QSSG'
        'ShadowMapEntry10AtlasEntryEEjN11QRhiTexture6FormatEbRK7QString',
        lightIdx, self._valueOf(size), self._valueOf(atlasEntries),
        csmNumSplits, format.value, isPointLight, renderNodeObjName,
    )
    return QSSGShadowMapEntry._cuteAt(address)

  @staticmethod
  def addShadowMaps(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderShadowMap::addShadowMaps(const QSSGShaderLightList
    &renderableLights)': names 'QSSGShaderLightList', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGRenderShadowMap.addShadowMaps' has no cute function yet. Qt's "
        "'void QSSGRenderShadowMap::addShadowMaps(const QSSGShaderLightList "
        "&renderableLights)': names 'QSSGShaderLightList', which has no "
        "cute class yet.")
