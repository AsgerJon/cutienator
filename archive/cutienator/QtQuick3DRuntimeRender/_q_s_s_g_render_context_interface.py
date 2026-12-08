"""
QSSGRenderContextInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi
  from . import QSSGBufferManager, QSSGCustomMaterialSystem
  from . import QSSGDebugDrawSystem, QSSGPerFrameAllocator
  from . import QSSGProgramGenerator, QSSGRenderer, QSSGRhiContext
  from . import QSSGShaderCache, QSSGShaderLibraryManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']
  QSSGBufferManager = WAIT['QSSGBufferManager']
  QSSGCustomMaterialSystem = WAIT['QSSGCustomMaterialSystem']
  QSSGDebugDrawSystem = WAIT['QSSGDebugDrawSystem']
  QSSGProgramGenerator = WAIT['QSSGProgramGenerator']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGShaderCache = WAIT['QSSGShaderCache']
  QSSGShaderLibraryManager = WAIT['QSSGShaderLibraryManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderContextInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderContextInterface: a plain Python object
  standing in front of one C++ QSSGRenderContextInterface.

  What exists
  -----------

  Every function of Qt's QSSGRenderContextInterface that has a ritual and
  that Python can call so far, 12 names in all: 'renderer', 'bufferManager',
  'rhiContext', 'shaderCache', 'shaderLibraryManager',
  'customMaterialSystem', 'shaderProgramGenerator', 'debugDrawSystem', 'rhi',
  'init', 'releaseCachedResources', 'perFrameAllocator'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGRenderContextInterface that Python can read are attributes, 1 in all:
  'm_shaderLibraryManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderContextInterface::~QSSGRenderContextInterface()': the
    destructor: Python never removes a C++ QSSGRenderContextInterface.
  - Qt's 'writes the data member std::shared_ptr<QSSGShaderLibraryManager>
    QSSGRenderContextInterface::m_shaderLibraryManager': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderContextInterface is created at the first use, not by
    'QSSGRenderContextInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderContextInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderContextInterface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderContextInterface, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shaderLibraryManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderLibraryManager.GET
  def _getM_shaderLibraryManager(self) -> Optional[QSSGShaderLibraryManager]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGShaderLibraryManager>
    QSSGRenderContextInterface::m_shaderLibraryManager'.
    """
    #  reads the data member std::shared_ptr<QSSGShaderLibraryManager>
    #      QSSGRenderContextInterface::m_shaderLibraryManager
    address = self.uglySide.call(
        'ritual_get_26QSSGRenderContextInterface22m_shaderLibraryManager',
    )
    from . import QSSGShaderLibraryManager
    return QSSGShaderLibraryManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager')

  def renderer(self) -> Optional[QSSGRenderer]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGRenderer>
    &QSSGRenderContextInterface::renderer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#renderer

    Returns
    -------

    Optional[QSSGRenderer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGRenderer>
    #      &QSSGRenderContextInterface::renderer() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface8rendererEv',
    )
    from . import QSSGRenderer
    return QSSGRenderer._cuteAt(address)

  def bufferManager(self) -> Optional[QSSGBufferManager]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGBufferManager>
    &QSSGRenderContextInterface::bufferManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#bufferManager

    Returns
    -------

    Optional[QSSGBufferManager]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGBufferManager>
    #      &QSSGRenderContextInterface::bufferManager() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface13bufferManagerEv',
    )
    from . import QSSGBufferManager
    return QSSGBufferManager._cuteAt(address)

  def rhiContext(self) -> Optional[QSSGRhiContext]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGRhiContext>
    &QSSGRenderContextInterface::rhiContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#rhiContext

    Returns
    -------

    Optional[QSSGRhiContext]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGRhiContext>
    #      &QSSGRenderContextInterface::rhiContext() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface10rhiContextEv',
    )
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  def shaderCache(self) -> Optional[QSSGShaderCache]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGShaderCache>
    &QSSGRenderContextInterface::shaderCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#shaderCache

    Returns
    -------

    Optional[QSSGShaderCache]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGShaderCache>
    #      &QSSGRenderContextInterface::shaderCache() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface11shaderCacheEv',
    )
    from . import QSSGShaderCache
    return QSSGShaderCache._cuteAt(address)

  def shaderLibraryManager(self) -> Optional[QSSGShaderLibraryManager]:
    """
    Calls Qt's 'const std::shared_ptr<QSSGShaderLibraryManager>
    &QSSGRenderContextInterface::shaderLibraryManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Returns
    -------

    Optional[QSSGShaderLibraryManager]
      The cute object the std::shared_ptr<QSSGShaderLibraryManager> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  const std::shared_ptr<QSSGShaderLibraryManager>
    #      &QSSGRenderContextInterface::shaderLibraryManager() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface20shaderLibraryManagerEv',
    )
    from . import QSSGShaderLibraryManager
    return QSSGShaderLibraryManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager')

  def customMaterialSystem(self) -> Optional[QSSGCustomMaterialSystem]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGCustomMaterialSystem>
    &QSSGRenderContextInterface::customMaterialSystem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Returns
    -------

    Optional[QSSGCustomMaterialSystem]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGCustomMaterialSystem>
    #      &QSSGRenderContextInterface::customMaterialSystem() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface20customMaterialSystemEv',
    )
    from . import QSSGCustomMaterialSystem
    return QSSGCustomMaterialSystem._cuteAt(address)

  def shaderProgramGenerator(self) -> Optional[QSSGProgramGenerator]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGProgramGenerator>
    &QSSGRenderContextInterface::shaderProgramGenerator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Returns
    -------

    Optional[QSSGProgramGenerator]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGProgramGenerator>
    #      &QSSGRenderContextInterface::shaderProgramGenerator() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface22shaderProgramGeneratorEv',
    )
    from . import QSSGProgramGenerator
    return QSSGProgramGenerator._cuteAt(address)

  def debugDrawSystem(self) -> Optional[QSSGDebugDrawSystem]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGDebugDrawSystem>
    &QSSGRenderContextInterface::debugDrawSystem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#debugDrawSystem

    Returns
    -------

    Optional[QSSGDebugDrawSystem]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGDebugDrawSystem>
    #      &QSSGRenderContextInterface::debugDrawSystem() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface15debugDrawSystemEv',
    )
    from . import QSSGDebugDrawSystem
    return QSSGDebugDrawSystem._cuteAt(address)

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QSSGRenderContextInterface::rhi() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QSSGRenderContextInterface::rhi() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface3rhiEv',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def perFrameAllocator(self) -> Optional[QSSGPerFrameAllocator]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGPerFrameAllocator>
    &QSSGRenderContextInterface::perFrameAllocator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#perFrameAllocator

    Returns
    -------

    Optional[QSSGPerFrameAllocator]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGPerFrameAllocator>
    #      &QSSGRenderContextInterface::perFrameAllocator() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRenderContextInterface17perFrameAllocatorEv',
    )
    from . import QSSGPerFrameAllocator
    return QSSGPerFrameAllocator._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhi)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhi]) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)
    self._noteCreation(QSSGRenderContextInterface, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderContextInterfaceC1EP4QRhi',
        self._addressOf(rhi),
    ))

  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
  )
  def __init__(
      self,
      bufferManager: Optional[QSSGBufferManager],
      renderer: Optional[QSSGRenderer],
      shaderLibraryManager: Optional[QSSGShaderLibraryManager],
      shaderCache: Optional[QSSGShaderCache],
      customMaterialSystem: Optional[QSSGCustomMaterialSystem],
      shaderProgramGenerator: Optional[QSSGProgramGenerator],
      ctx: Optional[QSSGRhiContext],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderContextInterface::QSSGRenderContextInterface(std::
    unique_ptr<QSSGBufferManager> bufferManager,
    std::unique_ptr<QSSGRenderer> renderer,
    std::shared_ptr<QSSGShaderLibraryManager> shaderLibraryManager,
    std::unique_ptr<QSSGShaderCache> shaderCache,
    std::unique_ptr<QSSGCustomMaterialSystem> customMaterialSystem,
    std::unique_ptr<QSSGProgramGenerator> shaderProgramGenerator,
    std::unique_ptr<QSSGRhiContext> ctx)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Parameters
    ----------

    bufferManager : Optional[QSSGBufferManager]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGBufferManager> of C++; Python must have owned it
      alone. None is passed on as no object.

    renderer : Optional[QSSGRenderer]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGRenderer> of C++; Python must have owned it alone.
      None is passed on as no object.

    shaderLibraryManager : Optional[QSSGShaderLibraryManager]
      Passed on as a std::shared_ptr<QSSGShaderLibraryManager> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    shaderCache : Optional[QSSGShaderCache]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGShaderCache> of C++; Python must have owned it
      alone. None is passed on as no object.

    customMaterialSystem : Optional[QSSGCustomMaterialSystem]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGCustomMaterialSystem> of C++; Python must have
      owned it alone. None is passed on as no object.

    shaderProgramGenerator : Optional[QSSGProgramGenerator]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGProgramGenerator> of C++; Python must have owned it
      alone. None is passed on as no object.

    ctx : Optional[QSSGRhiContext]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGRhiContext> of C++; Python must have owned it
      alone. None is passed on as no object.
    """
    #  QSSGRenderContextInterface::QSSGRenderContextInterface(std::
    #      unique_ptr<QSSGBufferManager> bufferManager,
    #      std::unique_ptr<QSSGRenderer> renderer,
    #      std::shared_ptr<QSSGShaderLibraryManager> shaderLibraryManager,
    #      std::unique_ptr<QSSGShaderCache> shaderCache,
    #      std::unique_ptr<QSSGCustomMaterialSystem> customMaterialSystem,
    #      std::unique_ptr<QSSGProgramGenerator> shaderProgramGenerator,
    #      std::unique_ptr<QSSGRhiContext> ctx)
    self._noteCreation(QSSGRenderContextInterface, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderContextInterfaceC1ESt10unique_ptrI17QSSGBuffe'
        'rManagerSt14default_deleteIS1_EES0_I12QSSGRendererS2_IS5_EESt10sha'
        'red_ptrI24QSSGShaderLibraryManagerES0_I15QSSGShaderCacheS2_ISB_EES'
        '0_I24QSSGCustomMaterialSystemS2_ISE_EES0_I20QSSGProgramGeneratorS2'
        '_ISH_EES0_I14QSSGRhiContextS2_ISK_EE',
        self._addressOf(bufferManager), self._addressOf(renderer),
        self._sharedOf(shaderLibraryManager, 'QtQuick3DRuntimeRender',
        'QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager'),
        self._addressOf(shaderCache), self._addressOf(customMaterialSystem),
        self._addressOf(shaderProgramGenerator), self._addressOf(ctx),
    ))

  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, QSSGProgramGenerator,
      NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGCustomMaterialSystem, NoneType, NoneType,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager,
      QSSGShaderCache, NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, QSSGRenderer, NoneType, NoneType, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, QSSGShaderLibraryManager, NoneType,
      NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, QSSGShaderCache, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, NoneType,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      QSSGBufferManager, NoneType, NoneType, NoneType, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, QSSGRenderer, NoneType, NoneType, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, QSSGShaderCache,
      NoneType, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, QSSGShaderLibraryManager, NoneType, NoneType,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, QSSGRhiContext,
      NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache,
      QSSGCustomMaterialSystem, NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, QSSGShaderCache, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      QSSGProgramGenerator, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QSSGCustomMaterialSystem,
      NoneType, NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      NoneType, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QSSGProgramGenerator,
      NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGRhiContext, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
      QSSGDebugDrawSystem,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
      NoneType,
  )
  def __init__(
      self,
      bufferManager: Optional[QSSGBufferManager],
      renderer: Optional[QSSGRenderer],
      shaderLibraryManager: Optional[QSSGShaderLibraryManager],
      shaderCache: Optional[QSSGShaderCache],
      customMaterialSystem: Optional[QSSGCustomMaterialSystem],
      shaderProgramGenerator: Optional[QSSGProgramGenerator],
      ctx: Optional[QSSGRhiContext],
      debugDrawSystem: Optional[QSSGDebugDrawSystem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderContextInterface::QSSGRenderContextInterface(std::
    unique_ptr<QSSGBufferManager> bufferManager,
    std::unique_ptr<QSSGRenderer> renderer,
    std::shared_ptr<QSSGShaderLibraryManager> shaderLibraryManager,
    std::unique_ptr<QSSGShaderCache> shaderCache,
    std::unique_ptr<QSSGCustomMaterialSystem> customMaterialSystem,
    std::unique_ptr<QSSGProgramGenerator> shaderProgramGenerator,
    std::unique_ptr<QSSGRhiContext> ctx, std::unique_ptr<QSSGDebugDrawSystem>
    debugDrawSystem)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html

    Parameters
    ----------

    bufferManager : Optional[QSSGBufferManager]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGBufferManager> of C++; Python must have owned it
      alone. None is passed on as no object.

    renderer : Optional[QSSGRenderer]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGRenderer> of C++; Python must have owned it alone.
      None is passed on as no object.

    shaderLibraryManager : Optional[QSSGShaderLibraryManager]
      Passed on as a std::shared_ptr<QSSGShaderLibraryManager> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    shaderCache : Optional[QSSGShaderCache]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGShaderCache> of C++; Python must have owned it
      alone. None is passed on as no object.

    customMaterialSystem : Optional[QSSGCustomMaterialSystem]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGCustomMaterialSystem> of C++; Python must have
      owned it alone. None is passed on as no object.

    shaderProgramGenerator : Optional[QSSGProgramGenerator]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGProgramGenerator> of C++; Python must have owned it
      alone. None is passed on as no object.

    ctx : Optional[QSSGRhiContext]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGRhiContext> of C++; Python must have owned it
      alone. None is passed on as no object.

    debugDrawSystem : Optional[QSSGDebugDrawSystem]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSSGDebugDrawSystem> of C++; Python must have owned it
      alone. None is passed on as no object.
    """
    #  QSSGRenderContextInterface::QSSGRenderContextInterface(std::
    #      unique_ptr<QSSGBufferManager> bufferManager,
    #      std::unique_ptr<QSSGRenderer> renderer,
    #      std::shared_ptr<QSSGShaderLibraryManager> shaderLibraryManager,
    #      std::unique_ptr<QSSGShaderCache> shaderCache,
    #      std::unique_ptr<QSSGCustomMaterialSystem> customMaterialSystem,
    #      std::unique_ptr<QSSGProgramGenerator> shaderProgramGenerator,
    #      std::unique_ptr<QSSGRhiContext> ctx,
    #      std::unique_ptr<QSSGDebugDrawSystem> debugDrawSystem)
    self._noteCreation(QSSGRenderContextInterface, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderContextInterfaceC1ESt10unique_ptrI17QSSGBuffe'
        'rManagerSt14default_deleteIS1_EES0_I12QSSGRendererS2_IS5_EESt10sha'
        'red_ptrI24QSSGShaderLibraryManagerES0_I15QSSGShaderCacheS2_ISB_EES'
        '0_I24QSSGCustomMaterialSystemS2_ISE_EES0_I20QSSGProgramGeneratorS2'
        '_ISH_EES0_I14QSSGRhiContextS2_ISK_EES0_I19QSSGDebugDrawSystemS2_IS'
        'N_EE',
        self._addressOf(bufferManager), self._addressOf(renderer),
        self._sharedOf(shaderLibraryManager, 'QtQuick3DRuntimeRender',
        'QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager'),
        self._addressOf(shaderCache), self._addressOf(customMaterialSystem),
        self._addressOf(shaderProgramGenerator), self._addressOf(ctx),
        self._addressOf(debugDrawSystem),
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

  def init(self) -> None:
    """
    Calls Qt's 'void QSSGRenderContextInterface::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html#init
    """
    #  void QSSGRenderContextInterface::init()
    self.uglySide.call('ritual_ZN26QSSGRenderContextInterface4initEv')

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderContextInterface::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercontextinterface.html
    """
    #  void QSSGRenderContextInterface::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN26QSSGRenderContextInterface22releaseCachedResourcesEv',
    )
