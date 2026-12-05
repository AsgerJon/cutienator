"""
QSSGShadowMapEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShadowMapEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGShadowMapEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShadowMapEntry: a plain Python object standing in
  front of one C++ QSSGShadowMapEntry.

  C++ hands a QSSGShadowMapEntry around as a copy, so every C++
  QSSGShadowMapEntry behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGShadowMapEntry that has a ritual and that Python
  can call so far, 2 names in all: 'withAtlas', 'destroyRhiResources'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGShadowMapEntry that Python can read are attributes, 10 in all:
  'm_lightIndex', 'm_depthArrayIndex', 'm_rhiDepthCube',
  'm_rhiDepthStencilCube', 'm_rhiRenderPassDescCube',
  'm_cubeToAtlasFrontSrb', 'm_cubeToAtlasBackSrb', 'm_lightView',
  'm_csmNumSplits', 'm_shadowMapFar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShadowMapEntry::~QSSGShadowMapEntry()': the destructor: Python
    removes its C++ QSSGShadowMapEntry by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShadowMapEntry is created at the first use, not by
    'QSSGShadowMapEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShadowMapEntry back gives a copy the ritual made
    for Python, in a new cute QSSGShadowMapEntry.
  """

  #  The classes Qt writes inside QSSGShadowMapEntry, each a class in here as
  #  in C++.

  class AtlasEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGShadowMapEntry::AtlasEntry: a plain Python
    object standing in front of one C++ QSSGShadowMapEntry::AtlasEntry.

    C++ hands a QSSGShadowMapEntry::AtlasEntry around as a copy, so every C++
    QSSGShadowMapEntry::AtlasEntry behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGShadowMapEntry::AtlasEntry yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShadowMapEntry::AtlasEntry that Python can read are attributes, 4 in
    all: 'layerIndex', 'uOffset', 'vOffset', 'uvScale'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShadowMapEntry::AtlasEntry::~AtlasEntry()': the destructor:
      Python removes its C++ QSSGShadowMapEntry::AtlasEntry by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGShadowMapEntry::AtlasEntry is created at the first use, not
      by 'QSSGShadowMapEntry::AtlasEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShadowMapEntry::AtlasEntry back gives a copy
      the ritual made for Python, in a new cute
      QSSGShadowMapEntry::AtlasEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShadowMapEntry::AtlasEntry'

    #  Qt's '~QSSGShadowMapEntry::AtlasEntry()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGShadowMapEntry::AtlasEntry behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QSSGShadowMapEntry10AtlasEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGShadowMapEntry::AtlasEntry, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    layerIndex = Field()
    uOffset = Field()
    vOffset = Field()
    uvScale = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layerIndex.GET
    def _getLayerIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGShadowMapEntry::AtlasEntry::layerIndex'.
      """
      #  reads the data member int QSSGShadowMapEntry::AtlasEntry::layerIndex
      return self.uglySide.call(
          'ritual_get_18QSSGShadowMapEntry10AtlasEntry10layerIndex',
      )

    @uOffset.GET
    def _getUOffset(self) -> float:
      """
      Reads Qt's data member 'float QSSGShadowMapEntry::AtlasEntry::uOffset'.
      """
      #  reads the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
      return self.uglySide.call(
          'ritual_get_18QSSGShadowMapEntry10AtlasEntry7uOffset',
      )

    @vOffset.GET
    def _getVOffset(self) -> float:
      """
      Reads Qt's data member 'float QSSGShadowMapEntry::AtlasEntry::vOffset'.
      """
      #  reads the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
      return self.uglySide.call(
          'ritual_get_18QSSGShadowMapEntry10AtlasEntry7vOffset',
      )

    @uvScale.GET
    def _getUvScale(self) -> float:
      """
      Reads Qt's data member 'float QSSGShadowMapEntry::AtlasEntry::uvScale'.
      """
      #  reads the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
      return self.uglySide.call(
          'ritual_get_18QSSGShadowMapEntry10AtlasEntry7uvScale',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layerIndex.SET
    def _setLayerIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGShadowMapEntry::AtlasEntry::layerIndex'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layerIndex', value, int)
      #  writes the data member int
      #      QSSGShadowMapEntry::AtlasEntry::layerIndex
      self.uglySide.call(
          'ritual_set_18QSSGShadowMapEntry10AtlasEntry10layerIndex', value,
      )

    @uOffset.SET
    def _setUOffset(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGShadowMapEntry::AtlasEntry::uOffset'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('uOffset', value, int, float)
      #  writes the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
      self.uglySide.call(
          'ritual_set_18QSSGShadowMapEntry10AtlasEntry7uOffset', value,
      )

    @vOffset.SET
    def _setVOffset(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGShadowMapEntry::AtlasEntry::vOffset'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('vOffset', value, int, float)
      #  writes the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
      self.uglySide.call(
          'ritual_set_18QSSGShadowMapEntry10AtlasEntry7vOffset', value,
      )

    @uvScale.SET
    def _setUvScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGShadowMapEntry::AtlasEntry::uvScale'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('uvScale', value, int, float)
      #  writes the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
      self.uglySide.call(
          'ritual_set_18QSSGShadowMapEntry10AtlasEntry7uvScale', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AtlasEntry:
      """
      Gives a new QSSGShadowMapEntry::AtlasEntry made by Qt's copy
      constructor: a C++ QSSGShadowMapEntry::AtlasEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGShadowMapEntry.AtlasEntry(self)

    def __deepcopy__(self, memo: dict) -> AtlasEntry:
      """As '__copy__': C++ copies a QSSGShadowMapEntry::AtlasEntry whole."""
      return QSSGShadowMapEntry.AtlasEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShadowMapEntry::AtlasEntry::AtlasEntry()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshadowmapentry-atlasentry.html#AtlasEntry
      """
      #  QSSGShadowMapEntry::AtlasEntry::AtlasEntry()
      self._noteCreation(
          QSSGShadowMapEntry.AtlasEntry, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGShadowMapEntry.AtlasEntry) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShadowMapEntry::AtlasEntry::AtlasEntry(const
      QSSGShadowMapEntry::AtlasEntry &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshadowmapentry-atlasentry.html#AtlasEntry

      Parameters
      ----------

      other : QSSGShadowMapEntry.AtlasEntry
        Passed on as a value: Qt reads the C++
        QSSGShadowMapEntry::AtlasEntry, which stays Python's own.
      """
      #  QSSGShadowMapEntry::AtlasEntry::AtlasEntry(const
      #      QSSGShadowMapEntry::AtlasEntry &other)
      self._noteCreation(
          QSSGShadowMapEntry.AtlasEntry, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1ERKS0_',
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

  #  Qt's 'QList<QSSGShadowMapEntry::AtlasEntry>': the list of
  #  QSSGShadowMapEntry::AtlasEntry, which 'QList[AtlasEntry]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QSSGShadowMapEntry::AtlasEntry.
  QList.createSpecialization(
      AtlasEntry, 'value',
      make='ritual_list_make_QSSGShadowMapEntry__AtlasEntry',
      add='ritual_list_add_QSSGShadowMapEntry__AtlasEntry',
      size='ritual_list_size_QSSGShadowMapEntry__AtlasEntry',
      at='ritual_list_at_QSSGShadowMapEntry__AtlasEntry',
      drop='ritual_list_drop_QSSGShadowMapEntry__AtlasEntry',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def withAtlas(lightIdx: int) -> QSSGShadowMapEntry:
    """
    Calls Qt's 'QSSGShadowMapEntry QSSGShadowMapEntry::withAtlas(quint32
    lightIdx)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgshadowmapentry.html#withAtlas

    Parameters
    ----------

    lightIdx : int
      Passed on as it is.

    Returns
    -------

    QSSGShadowMapEntry
      A new cute QSSGShadowMapEntry around the copy Qt gave back. Python owns
      it.
    """
    #  QSSGShadowMapEntry QSSGShadowMapEntry::withAtlas(quint32 lightIdx)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGShadowMapEntry9withAtlasEj',
        lightIdx,
    )
    return QSSGShadowMapEntry._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShadowMapEntry'

  #  Qt's '~QSSGShadowMapEntry()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGShadowMapEntry behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSSGShadowMapEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShadowMapEntry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_lightIndex = Field()
  m_depthArrayIndex = Field()
  m_rhiDepthCube = Field()
  m_rhiDepthStencilCube = Field()
  m_rhiRenderPassDescCube = Field()
  m_cubeToAtlasFrontSrb = Field()
  m_cubeToAtlasBackSrb = Field()
  m_lightView = Field()
  m_csmNumSplits = Field()
  m_shadowMapFar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lightIndex.GET
  def _getM_lightIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShadowMapEntry::m_lightIndex'.
    """
    #  reads the data member quint32 QSSGShadowMapEntry::m_lightIndex
    return self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry12m_lightIndex',
    )

  @m_depthArrayIndex.GET
  def _getM_depthArrayIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShadowMapEntry::m_depthArrayIndex'.
    """
    #  reads the data member quint32 QSSGShadowMapEntry::m_depthArrayIndex
    return self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry17m_depthArrayIndex',
    )

  @m_rhiDepthCube.GET
  def _getM_rhiDepthCube(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGShadowMapEntry::m_rhiDepthCube'.
    """
    #  reads the data member QRhiTexture * QSSGShadowMapEntry::m_rhiDepthCube
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry14m_rhiDepthCube',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_rhiDepthStencilCube.GET
  def _getM_rhiDepthStencilCube(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QSSGShadowMapEntry::m_rhiDepthStencilCube'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QSSGShadowMapEntry::m_rhiDepthStencilCube
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry21m_rhiDepthStencilCube',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_rhiRenderPassDescCube.GET
  def _getM_rhiRenderPassDescCube(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGShadowMapEntry::m_rhiRenderPassDescCube'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGShadowMapEntry::m_rhiRenderPassDescCube
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry23m_rhiRenderPassDescCube',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_cubeToAtlasFrontSrb.GET
  def _getM_cubeToAtlasFrontSrb(
      self,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGShadowMapEntry::m_cubeToAtlasFrontSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGShadowMapEntry::m_cubeToAtlasFrontSrb
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry21m_cubeToAtlasFrontSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @m_cubeToAtlasBackSrb.GET
  def _getM_cubeToAtlasBackSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGShadowMapEntry::m_cubeToAtlasBackSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGShadowMapEntry::m_cubeToAtlasBackSrb
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry20m_cubeToAtlasBackSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @m_lightView.GET
  def _getM_lightView(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGShadowMapEntry::m_lightView' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShadowMapEntry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QSSGShadowMapEntry::m_lightView
    address = self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry11m_lightView',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_csmNumSplits.GET
  def _getM_csmNumSplits(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGShadowMapEntry::m_csmNumSplits'.
    """
    #  reads the data member quint32 QSSGShadowMapEntry::m_csmNumSplits
    return self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry14m_csmNumSplits',
    )

  @m_shadowMapFar.GET
  def _getM_shadowMapFar(self) -> float:
    """
    Reads Qt's data member 'float QSSGShadowMapEntry::m_shadowMapFar'.
    """
    #  reads the data member float QSSGShadowMapEntry::m_shadowMapFar
    return self.uglySide.call(
        'ritual_get_18QSSGShadowMapEntry14m_shadowMapFar',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lightIndex.SET
  def _setM_lightIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShadowMapEntry::m_lightIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lightIndex', value, int)
    #  writes the data member quint32 QSSGShadowMapEntry::m_lightIndex
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry12m_lightIndex', value,
    )

  @m_depthArrayIndex.SET
  def _setM_depthArrayIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShadowMapEntry::m_depthArrayIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthArrayIndex', value, int)
    #  writes the data member quint32 QSSGShadowMapEntry::m_depthArrayIndex
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry17m_depthArrayIndex', value,
    )

  @m_rhiDepthCube.SET
  def _setM_rhiDepthCube(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGShadowMapEntry::m_rhiDepthCube'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_rhiDepthCube', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGShadowMapEntry::m_rhiDepthCube
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry14m_rhiDepthCube',
        self._addressOf(value),
    )

  @m_rhiDepthStencilCube.SET
  def _setM_rhiDepthStencilCube(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QSSGShadowMapEntry::m_rhiDepthStencilCube'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_rhiDepthStencilCube', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QSSGShadowMapEntry::m_rhiDepthStencilCube
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry21m_rhiDepthStencilCube',
        self._addressOf(value),
    )

  @m_rhiRenderPassDescCube.SET
  def _setM_rhiRenderPassDescCube(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGShadowMapEntry::m_rhiRenderPassDescCube'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_rhiRenderPassDescCube', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGShadowMapEntry::m_rhiRenderPassDescCube
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry23m_rhiRenderPassDescCube',
        self._addressOf(value),
    )

  @m_cubeToAtlasFrontSrb.SET
  def _setM_cubeToAtlasFrontSrb(
      self,
      value: QRhiShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGShadowMapEntry::m_cubeToAtlasFrontSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'm_cubeToAtlasFrontSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGShadowMapEntry::m_cubeToAtlasFrontSrb
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry21m_cubeToAtlasFrontSrb',
        self._addressOf(value),
    )

  @m_cubeToAtlasBackSrb.SET
  def _setM_cubeToAtlasBackSrb(
      self,
      value: QRhiShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGShadowMapEntry::m_cubeToAtlasBackSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'm_cubeToAtlasBackSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGShadowMapEntry::m_cubeToAtlasBackSrb
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry20m_cubeToAtlasBackSrb',
        self._addressOf(value),
    )

  @m_lightView.SET
  def _setM_lightView(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSSGShadowMapEntry::m_lightView'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_lightView', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGShadowMapEntry::m_lightView
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry11m_lightView', self._valueOf(value),
    )

  @m_csmNumSplits.SET
  def _setM_csmNumSplits(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGShadowMapEntry::m_csmNumSplits'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_csmNumSplits', value, int)
    #  writes the data member quint32 QSSGShadowMapEntry::m_csmNumSplits
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry14m_csmNumSplits', value,
    )

  @m_shadowMapFar.SET
  def _setM_shadowMapFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGShadowMapEntry::m_shadowMapFar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowMapFar', value, int, float)
    #  writes the data member float QSSGShadowMapEntry::m_shadowMapFar
    self.uglySide.call(
        'ritual_set_18QSSGShadowMapEntry14m_shadowMapFar', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShadowMapEntry:
    """
    Gives a new QSSGShadowMapEntry made by Qt's copy constructor: a C++
    QSSGShadowMapEntry of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGShadowMapEntry(self)

  def __deepcopy__(self, memo: dict) -> QSSGShadowMapEntry:
    """As '__copy__': C++ copies a QSSGShadowMapEntry whole."""
    return QSSGShadowMapEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShadowMapEntry::QSSGShadowMapEntry()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadowmapentry.html#QSSGShadowMapEntry
    """
    #  QSSGShadowMapEntry::QSSGShadowMapEntry()
    self._noteCreation(QSSGShadowMapEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGShadowMapEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShadowMapEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShadowMapEntry::QSSGShadowMapEntry(const QSSGShadowMapEntry
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadowmapentry.html#QSSGShadowMapEntry

    Parameters
    ----------

    other : QSSGShadowMapEntry
      Passed on as a value: Qt reads the C++ QSSGShadowMapEntry, which stays
      Python's own.
    """
    #  QSSGShadowMapEntry::QSSGShadowMapEntry(const QSSGShadowMapEntry
    #      &other)
    self._noteCreation(QSSGShadowMapEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGShadowMapEntryC1ERKS_',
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

  def destroyRhiResources(self) -> None:
    """
    Calls Qt's 'void QSSGShadowMapEntry::destroyRhiResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshadowmapentry.html#destroyRhiResources
    """
    #  void QSSGShadowMapEntry::destroyRhiResources()
    self.uglySide.call(
        'ritual_ZN18QSSGShadowMapEntry19destroyRhiResourcesEv',
    )


#  Qt's 'QList<QSSGShadowMapEntry>': the list of QSSGShadowMapEntry, which
#  'QList[QSSGShadowMapEntry]' gives. It is made here, so that there is one
#  as soon as there can be a QSSGShadowMapEntry.
QList.createSpecialization(
    QSSGShadowMapEntry, 'value',
    make='ritual_list_make_QSSGShadowMapEntry',
    add='ritual_list_add_QSSGShadowMapEntry',
    size='ritual_list_size_QSSGShadowMapEntry',
    at='ritual_list_at_QSSGShadowMapEntry',
    drop='ritual_list_drop_QSSGShadowMapEntry',
)
