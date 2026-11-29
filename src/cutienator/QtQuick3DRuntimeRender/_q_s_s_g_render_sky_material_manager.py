"""
QSSGRenderSkyMaterialManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSkyMaterialManager to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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

  from . import QSSGRenderContextInterface, QSSGRenderImageTexture
  from . import QSSGRenderSkyMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderSkyMaterial = WAIT['QSSGRenderSkyMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderSkyMaterialManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderSkyMaterialManager: a plain Python object
  standing in front of one C++ QSSGRenderSkyMaterialManager.

  What exists
  -----------

  Every function of Qt's QSSGRenderSkyMaterialManager that has a ritual and
  that Python can call so far, 4 names in all: 'releaseCachedResources',
  'resolve', 'ensureEnvironmentMap', 'clearPrefilterCache'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderSkyMaterialManager that Python can read are attributes, 13 in
  all: 'm_context', 'm_skyIblTexture', 'm_envCubeMap',
  'm_prefilteredCubeMap', 'm_cubeMapSize', 'm_prefilteredMipCount',
  'm_prefilterAccumulators', 'm_finalizeIblPending', 'm_accumulatedSamples',
  'm_accumIblSampleCount', 'm_haveConvergedResult',
  'm_envTailMipsInitialized', 'm_prefilteredTailMipsInitialized'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSkyMaterialManager::~QSSGRenderSkyMaterialManager()': the
    destructor: Python never removes a C++ QSSGRenderSkyMaterialManager.

  What has no ritual
  ------------------

  11 of the 17 functions Qt declares: 8 the compiler refuses its ritual as it
  would be written here; 2 forbidden; 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QSSGRenderSkyMaterialManager is created at the first use, not by
    'QSSGRenderSkyMaterialManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderSkyMaterialManager.
  - Each name of Qt's QSSGRenderSkyMaterialManager that has no cute function
    yet, 'computeFrameState', 'deriveCycleState', 'ensureSharedResources',
    'ensureTextures', 'initializeTailMips', 'renderEnvironmentCube',
    'runEnvironmentMipChain', 'runPrefilterCycle',
    'validateAndUpdateCacheKey', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSkyMaterialManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSkyMaterialManager, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_skyIblTexture = Field()
  m_envCubeMap = Field()
  m_prefilteredCubeMap = Field()
  m_cubeMapSize = Field()
  m_prefilteredMipCount = Field()
  m_prefilterAccumulators = Field()
  m_finalizeIblPending = Field()
  m_accumulatedSamples = Field()
  m_accumIblSampleCount = Field()
  m_haveConvergedResult = Field()
  m_envTailMipsInitialized = Field()
  m_prefilteredTailMipsInitialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'const QSSGRenderContextInterface &
    QSSGRenderSkyMaterialManager::m_context'.
    """
    #  reads the data member const QSSGRenderContextInterface &
    #      QSSGRenderSkyMaterialManager::m_context
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager9m_context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @m_skyIblTexture.GET
  def _getM_skyIblTexture(self) -> QSSGRenderImageTexture:
    """
    Reads Qt's data member 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::m_skyIblTexture' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::m_skyIblTexture
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager15m_skyIblTexture',
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteInside(address, self)

  @m_envCubeMap.GET
  def _getM_envCubeMap(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_envCubeMap'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_envCubeMap
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager12m_envCubeMap',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_prefilteredCubeMap.GET
  def _getM_prefilteredCubeMap(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_prefilteredCubeMap'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_cubeMapSize.GET
  def _getM_cubeMapSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QSSGRenderSkyMaterialManager::m_cubeMapSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize
    #      QSSGRenderSkyMaterialManager::m_cubeMapSize
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager13m_cubeMapSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_prefilteredMipCount.GET
  def _getM_prefilteredMipCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_prefilteredMipCount'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount',
    )

  @m_prefilterAccumulators.GET
  def _getM_prefilterAccumulators(self) -> QList[QRhiTexture]:
    """
    Reads Qt's data member 'QList<QRhiTexture *>
    QSSGRenderSkyMaterialManager::m_prefilterAccumulators' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRhiTexture *>
    #      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators',
    )
    from ..QtGui import QRhiTexture
    return QList[QRhiTexture]._cuteInside(address, self)

  @m_finalizeIblPending.GET
  def _getM_finalizeIblPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_finalizeIblPending'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_finalizeIblPending
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_finalizeIblPending',
    )

  @m_accumulatedSamples.GET
  def _getM_accumulatedSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumulatedSamples'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_accumulatedSamples
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_accumulatedSamples',
    )

  @m_accumIblSampleCount.GET
  def _getM_accumIblSampleCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumIblSampleCount'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount',
    )

  @m_haveConvergedResult.GET
  def _getM_haveConvergedResult(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_haveConvergedResult'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_haveConvergedResult
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_haveConvergedResult',
    )

  @m_envTailMipsInitialized.GET
  def _getM_envTailMipsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_envTailMipsInitialized'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialize'
        'd',
    )

  @m_prefilteredTailMipsInitialized.GET
  def _getM_prefilteredTailMipsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsIn'
        'itialized',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skyIblTexture.SET
  def _setM_skyIblTexture(self, value: QSSGRenderImageTexture) -> None:
    """
    Writes Qt's data member 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::m_skyIblTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImageTexture
    if not isinstance(value, QSSGRenderImageTexture):
      raise TypeException('m_skyIblTexture', value, QSSGRenderImageTexture)
    #  writes the data member QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::m_skyIblTexture
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager15m_skyIblTexture',
        self._valueOf(value),
    )

  @m_envCubeMap.SET
  def _setM_envCubeMap(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_envCubeMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_envCubeMap', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_envCubeMap
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager12m_envCubeMap',
        self._addressOf(value),
    )

  @m_prefilteredCubeMap.SET
  def _setM_prefilteredCubeMap(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_prefilteredCubeMap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_prefilteredCubeMap', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap',
        self._addressOf(value),
    )

  @m_cubeMapSize.SET
  def _setM_cubeMapSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QSSGRenderSkyMaterialManager::m_cubeMapSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_cubeMapSize', value, QSize)
    #  writes the data member QSize
    #      QSSGRenderSkyMaterialManager::m_cubeMapSize
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager13m_cubeMapSize',
        self._valueOf(value),
    )

  @m_prefilteredMipCount.SET
  def _setM_prefilteredMipCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_prefilteredMipCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_prefilteredMipCount', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount',
        value,
    )

  @m_prefilterAccumulators.SET
  def _setM_prefilterAccumulators(self, value: QList[QRhiTexture]) -> None:
    """
    Writes Qt's data member 'QList<QRhiTexture *>
    QSSGRenderSkyMaterialManager::m_prefilterAccumulators'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QList[QRhiTexture](value)
    if not isinstance(value, QList[QRhiTexture]):
      raise TypeException(
          'm_prefilterAccumulators', value, QList[QRhiTexture])
    #  writes the data member QList<QRhiTexture *>
    #      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators',
        self._valueOf(value),
    )

  @m_finalizeIblPending.SET
  def _setM_finalizeIblPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_finalizeIblPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_finalizeIblPending', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_finalizeIblPending
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_finalizeIblPending',
        value,
    )

  @m_accumulatedSamples.SET
  def _setM_accumulatedSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumulatedSamples'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accumulatedSamples', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_accumulatedSamples
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_accumulatedSamples',
        value,
    )

  @m_accumIblSampleCount.SET
  def _setM_accumIblSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumIblSampleCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accumIblSampleCount', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount',
        value,
    )

  @m_haveConvergedResult.SET
  def _setM_haveConvergedResult(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_haveConvergedResult'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveConvergedResult', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_haveConvergedResult
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_haveConvergedResult',
        value,
    )

  @m_envTailMipsInitialized.SET
  def _setM_envTailMipsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_envTailMipsInitialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_envTailMipsInitialized', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialize'
        'd',
        value,
    )

  @m_prefilteredTailMipsInitialized.SET
  def _setM_prefilteredTailMipsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_prefilteredTailMipsInitialized', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsIn'
        'itialized',
        value,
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
    'QSSGRenderSkyMaterialManager::QSSGRenderSkyMaterialManager(const
    QSSGRenderContextInterface &inContext)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html

    Parameters
    ----------

    inContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderSkyMaterialManager::QSSGRenderSkyMaterialManager(const
    #      QSSGRenderContextInterface &inContext)
    self._noteCreation(QSSGRenderSkyMaterialManager, lambda: Rituals.call(
        'ritual_ZN28QSSGRenderSkyMaterialManagerC1ERK26QSSGRenderContextInt'
        'erface',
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
    Calls Qt's 'void QSSGRenderSkyMaterialManager::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html
    """
    #  void QSSGRenderSkyMaterialManager::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager22releaseCachedResourcesEv',
    )

  @overload(QSSGRenderSkyMaterial)
  @overload(NoneType)
  def resolve(
      self,
      settings: Optional[QSSGRenderSkyMaterial],
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::resolve(QSSGRenderSkyMaterial *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html#resolve

    Parameters
    ----------

    settings : Optional[QSSGRenderSkyMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::resolve(QSSGRenderSkyMaterial
    #      *settings)
    address = self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager7resolveEP21QSSGRenderSkyMa'
        'terial',
        self._addressOf(settings),
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderSkyMaterial)
  @overload(NoneType)
  def ensureEnvironmentMap(
      self,
      settings: Optional[QSSGRenderSkyMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderSkyMaterialManager::ensureEnvironmentMap(QSSGRenderSkyMaterial
    *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html

    Parameters
    ----------

    settings : Optional[QSSGRenderSkyMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSSGRenderSkyMaterialManager::ensureEnvironmentMap(
    #      QSSGRenderSkyMaterial *settings)
    return self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager20ensureEnvironmentMapEP21Q'
        'SSGRenderSkyMaterial',
        self._addressOf(settings),
    )

  def clearPrefilterCache(self) -> None:
    """
    Calls Qt's 'void QSSGRenderSkyMaterialManager::clearPrefilterCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html
    """
    #  void QSSGRenderSkyMaterialManager::clearPrefilterCache()
    self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager19clearPrefilterCacheEv',
    )

  @staticmethod
  def computeFrameState(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::computeFrameState(QSSGRenderSkyMaterial
    *inSky, FrameState &fs)': the compiler refuses its ritual as it would be
    written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.computeFrameState' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::computeFrameState(QSSGRenderSkyMateri"
        "al *inSky, FrameState &fs)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def deriveCycleState(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGRenderSkyMaterialManager::deriveCycleState(QSSGRenderSkyMaterial
    *inSky, FrameState &fs)': the compiler refuses its ritual as it would be
    written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.deriveCycleState' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::deriveCycleState(QSSGRenderSkyMateria"
        "l *inSky, FrameState &fs)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def ensureSharedResources(*__, **_) -> Never:
    """
    Qt's 'bool QSSGRenderSkyMaterialManager::ensureSharedResources(FrameState
    &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as it would
    be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.ensureSharedResources' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::ensureSharedResources(FrameState "
        "&fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def ensureTextures(*__, **_) -> Never:
    """
    Qt's 'bool QSSGRenderSkyMaterialManager::ensureTextures(FrameState &fs)':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.ensureTextures' has no cute function "
        "yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::ensureTextures(FrameState &fs)': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def initializeTailMips(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::initializeTailMips(const
    FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual
    as it would be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.initializeTailMips' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::initializeTailMips(const FrameState "
        "&fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def renderEnvironmentCube(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::renderEnvironmentCube(QSSGRenderSkyMaterial
    *inSky, const FrameState &fs, const QSSGRhiShaderPipelinePtr
    &shaderPipeline, QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *rub)':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.renderEnvironmentCube' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::renderEnvironmentCube(QSSGRenderSkyMa"
        "terial *inSky, const FrameState &fs, const "
        "QSSGRhiShaderPipelinePtr &shaderPipeline, QRhiCommandBuffer *cb, "
        "QRhiResourceUpdateBatch *rub)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def runEnvironmentMipChain(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::runEnvironmentMipChain(const
    FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual
    as it would be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.runEnvironmentMipChain' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::runEnvironmentMipChain(const "
        "FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its "
        "ritual as it would be written here: unknown type name "
        "'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def runPrefilterCycle(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::runPrefilterCycle(QSSGRenderSkyMaterial
    *inSky, const FrameState &fs, QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *&rub)': takes or gives a type that cannot be
    passed yet: QRhiResourceUpdateBatch *&.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.runPrefilterCycle' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::runPrefilterCycle(QSSGRenderSkyMateri"
        "al *inSky, const FrameState &fs, QRhiCommandBuffer *cb, "
        "QRhiResourceUpdateBatch *&rub)': takes or gives a type that cannot "
        "be passed yet: QRhiResourceUpdateBatch *&.")

  @staticmethod
  def validateAndUpdateCacheKey(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::validateAndUpdateCacheKey(const
    FrameState &fs, QSSGRhiShaderPipeline *envShaderPipelineKey)': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.validateAndUpdateCacheKey' has no "
        "cute function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::validateAndUpdateCacheKey(const "
        "FrameState &fs, QSSGRhiShaderPipeline *envShaderPipelineKey)': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")
