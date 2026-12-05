"""
QCContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCContext to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCContext: a plain Python object standing in front of
  one C++ QCContext.

  C++ hands a QCContext around as a copy, so every C++ QCContext behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCContext yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QCContext that Python can read are
  attributes, 29 in all: 'currentPath', 'preparedPathTransform',
  'cachedFillPaths', 'cachedStrokePaths', 'states', 'view', 'bounds',
  'customMatrix', 'debugCounters', 'dpr', 'divsTol', 'tessTol', 'distTol',
  'devicePxRatio', 'prevX', 'prevY', 'commandsCount', 'commandsDataCount',
  'verticesCount', 'pointsCount', 'pathsCount', 'fontId', 'colorFontId',
  'fontAlphaMin', 'fontAlphaMax', 'preparedPathSerial',
  'preparedPathIterations', 'preparedPathCommandsCount', 'customMatrixValid';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCContext::~QCContext()': the destructor: Python removes its C++
    QCContext by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCContext is created at the first use, not by 'QCContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCContext back gives a copy the ritual made for
    Python, in a new cute QCContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCContext'

  #  Qt's '~QCContext()'. Naming it makes this a value class: Python owns
  #  every C++ QCContext behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QCContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCContext, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  currentPath = Field()
  preparedPathTransform = Field()
  cachedFillPaths = Field()
  cachedStrokePaths = Field()
  states = Field()
  view = Field()
  bounds = Field()
  customMatrix = Field()
  debugCounters = Field()
  dpr = Field()
  divsTol = Field()
  tessTol = Field()
  distTol = Field()
  devicePxRatio = Field()
  prevX = Field()
  prevY = Field()
  commandsCount = Field()
  commandsDataCount = Field()
  verticesCount = Field()
  pointsCount = Field()
  pathsCount = Field()
  fontId = Field()
  colorFontId = Field()
  fontAlphaMin = Field()
  fontAlphaMax = Field()
  preparedPathSerial = Field()
  preparedPathIterations = Field()
  preparedPathCommandsCount = Field()
  customMatrixValid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPath.GET
  def _getCurrentPath(self) -> Optional[QCPath]:
    """
    Reads Qt's data member 'QCPath * QCContext::currentPath'.
    """
    #  reads the data member QCPath * QCContext::currentPath
    address = self.uglySide.call('ritual_get_9QCContext11currentPath')
    from . import QCPath
    return QCPath._cuteAt(address)

  @preparedPathTransform.GET
  def _getPreparedPathTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QCContext::preparedPathTransform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCContext. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTransform QCContext::preparedPathTransform
    address = self.uglySide.call(
        'ritual_get_9QCContext21preparedPathTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @cachedFillPaths.GET
  def _getCachedFillPaths(self) -> QHash['quint32', QCCachedPath]:
    """
    Reads Qt's data member 'QHash<uint, QCCachedPath>
    QCContext::cachedFillPaths' in place: what it gives stands for the member
    itself, and a change made through it changes this QCContext. It keeps
    this object alive while it is held.
    """
    #  reads the data member QHash<uint, QCCachedPath>
    #      QCContext::cachedFillPaths
    address = self.uglySide.call('ritual_get_9QCContext15cachedFillPaths')
    from . import QCCachedPath
    return QHash['quint32', QCCachedPath]._cuteInside(address, self)

  @cachedStrokePaths.GET
  def _getCachedStrokePaths(self) -> QHash['quint32', QCCachedPath]:
    """
    Reads Qt's data member 'QHash<uint, QCCachedPath>
    QCContext::cachedStrokePaths' in place: what it gives stands for the
    member itself, and a change made through it changes this QCContext. It
    keeps this object alive while it is held.
    """
    #  reads the data member QHash<uint, QCCachedPath>
    #      QCContext::cachedStrokePaths
    address = self.uglySide.call('ritual_get_9QCContext17cachedStrokePaths')
    from . import QCCachedPath
    return QHash['quint32', QCCachedPath]._cuteInside(address, self)

  @states.GET
  def _getStates(self) -> QList[QCState]:
    """
    Reads Qt's data member 'QList<QCState> QCContext::states' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QCContext. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCState> QCContext::states
    address = self.uglySide.call('ritual_get_9QCContext6states')
    from . import QCState
    return QList[QCState]._cuteInside(address, self)

  @view.GET
  def _getView(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QCContext::view' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCContext. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QCContext::view
    address = self.uglySide.call('ritual_get_9QCContext4view')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @bounds.GET
  def _getBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QCContext::bounds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCContext. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QCContext::bounds
    address = self.uglySide.call('ritual_get_9QCContext6bounds')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @customMatrix.GET
  def _getCustomMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QCContext::customMatrix' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCContext. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4 QCContext::customMatrix
    address = self.uglySide.call('ritual_get_9QCContext12customMatrix')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @debugCounters.GET
  def _getDebugCounters(self) -> QCDebugCounters:
    """
    Reads Qt's data member 'QCDebugCounters QCContext::debugCounters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCContext. It keeps this object alive while it is
    held.
    """
    #  reads the data member QCDebugCounters QCContext::debugCounters
    address = self.uglySide.call('ritual_get_9QCContext13debugCounters')
    from . import QCDebugCounters
    return QCDebugCounters._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QCContext::dpr'.
    """
    #  reads the data member float QCContext::dpr
    return self.uglySide.call('ritual_get_9QCContext3dpr')

  @divsTol.GET
  def _getDivsTol(self) -> float:
    """
    Reads Qt's data member 'float QCContext::divsTol'.
    """
    #  reads the data member float QCContext::divsTol
    return self.uglySide.call('ritual_get_9QCContext7divsTol')

  @tessTol.GET
  def _getTessTol(self) -> float:
    """
    Reads Qt's data member 'float QCContext::tessTol'.
    """
    #  reads the data member float QCContext::tessTol
    return self.uglySide.call('ritual_get_9QCContext7tessTol')

  @distTol.GET
  def _getDistTol(self) -> float:
    """
    Reads Qt's data member 'float QCContext::distTol'.
    """
    #  reads the data member float QCContext::distTol
    return self.uglySide.call('ritual_get_9QCContext7distTol')

  @devicePxRatio.GET
  def _getDevicePxRatio(self) -> float:
    """
    Reads Qt's data member 'float QCContext::devicePxRatio'.
    """
    #  reads the data member float QCContext::devicePxRatio
    return self.uglySide.call('ritual_get_9QCContext13devicePxRatio')

  @prevX.GET
  def _getPrevX(self) -> float:
    """
    Reads Qt's data member 'float QCContext::prevX'.
    """
    #  reads the data member float QCContext::prevX
    return self.uglySide.call('ritual_get_9QCContext5prevX')

  @prevY.GET
  def _getPrevY(self) -> float:
    """
    Reads Qt's data member 'float QCContext::prevY'.
    """
    #  reads the data member float QCContext::prevY
    return self.uglySide.call('ritual_get_9QCContext5prevY')

  @commandsCount.GET
  def _getCommandsCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::commandsCount'.
    """
    #  reads the data member int QCContext::commandsCount
    return self.uglySide.call('ritual_get_9QCContext13commandsCount')

  @commandsDataCount.GET
  def _getCommandsDataCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::commandsDataCount'.
    """
    #  reads the data member int QCContext::commandsDataCount
    return self.uglySide.call('ritual_get_9QCContext17commandsDataCount')

  @verticesCount.GET
  def _getVerticesCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::verticesCount'.
    """
    #  reads the data member int QCContext::verticesCount
    return self.uglySide.call('ritual_get_9QCContext13verticesCount')

  @pointsCount.GET
  def _getPointsCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::pointsCount'.
    """
    #  reads the data member int QCContext::pointsCount
    return self.uglySide.call('ritual_get_9QCContext11pointsCount')

  @pathsCount.GET
  def _getPathsCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::pathsCount'.
    """
    #  reads the data member int QCContext::pathsCount
    return self.uglySide.call('ritual_get_9QCContext10pathsCount')

  @fontId.GET
  def _getFontId(self) -> int:
    """
    Reads Qt's data member 'int QCContext::fontId'.
    """
    #  reads the data member int QCContext::fontId
    return self.uglySide.call('ritual_get_9QCContext6fontId')

  @colorFontId.GET
  def _getColorFontId(self) -> int:
    """
    Reads Qt's data member 'int QCContext::colorFontId'.
    """
    #  reads the data member int QCContext::colorFontId
    return self.uglySide.call('ritual_get_9QCContext11colorFontId')

  @fontAlphaMin.GET
  def _getFontAlphaMin(self) -> float:
    """
    Reads Qt's data member 'float QCContext::fontAlphaMin'.
    """
    #  reads the data member float QCContext::fontAlphaMin
    return self.uglySide.call('ritual_get_9QCContext12fontAlphaMin')

  @fontAlphaMax.GET
  def _getFontAlphaMax(self) -> float:
    """
    Reads Qt's data member 'float QCContext::fontAlphaMax'.
    """
    #  reads the data member float QCContext::fontAlphaMax
    return self.uglySide.call('ritual_get_9QCContext12fontAlphaMax')

  @preparedPathSerial.GET
  def _getPreparedPathSerial(self) -> int:
    """
    Reads Qt's data member 'uint QCContext::preparedPathSerial'.
    """
    #  reads the data member uint QCContext::preparedPathSerial
    return self.uglySide.call('ritual_get_9QCContext18preparedPathSerial')

  @preparedPathIterations.GET
  def _getPreparedPathIterations(self) -> int:
    """
    Reads Qt's data member 'int QCContext::preparedPathIterations'.
    """
    #  reads the data member int QCContext::preparedPathIterations
    return self.uglySide.call(
        'ritual_get_9QCContext22preparedPathIterations',
    )

  @preparedPathCommandsCount.GET
  def _getPreparedPathCommandsCount(self) -> int:
    """
    Reads Qt's data member 'int QCContext::preparedPathCommandsCount'.
    """
    #  reads the data member int QCContext::preparedPathCommandsCount
    return self.uglySide.call(
        'ritual_get_9QCContext25preparedPathCommandsCount',
    )

  @customMatrixValid.GET
  def _getCustomMatrixValid(self) -> bool:
    """
    Reads Qt's data member 'bool QCContext::customMatrixValid'.
    """
    #  reads the data member bool QCContext::customMatrixValid
    return self.uglySide.call('ritual_get_9QCContext17customMatrixValid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPath.SET
  def _setCurrentPath(self, value: QCPath) -> None:
    """
    Writes Qt's data member 'QCPath * QCContext::currentPath'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QCPath
    if not isinstance(value, (QCPath, NoneType)):
      raise TypeException('currentPath', value, QCPath, NoneType)
    #  writes the data member QCPath * QCContext::currentPath
    self.uglySide.call(
        'ritual_set_9QCContext11currentPath', self._addressOf(value),
    )

  @preparedPathTransform.SET
  def _setPreparedPathTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QCContext::preparedPathTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('preparedPathTransform', value, QTransform)
    #  writes the data member QTransform QCContext::preparedPathTransform
    self.uglySide.call(
        'ritual_set_9QCContext21preparedPathTransform', self._valueOf(value),
    )

  @cachedFillPaths.SET
  def _setCachedFillPaths(
      self,
      value: QHash['quint32', QCCachedPath],
  ) -> None:
    """
    Writes Qt's data member 'QHash<uint, QCCachedPath>
    QCContext::cachedFillPaths'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCCachedPath
    if isinstance(value, (list, tuple)):
      value = QHash['quint32', QCCachedPath](value)
    if not isinstance(value, QHash['quint32', QCCachedPath]):
      raise TypeException(
          'cachedFillPaths', value, QHash['quint32', QCCachedPath])
    #  writes the data member QHash<uint, QCCachedPath>
    #      QCContext::cachedFillPaths
    self.uglySide.call(
        'ritual_set_9QCContext15cachedFillPaths', self._valueOf(value),
    )

  @cachedStrokePaths.SET
  def _setCachedStrokePaths(
      self,
      value: QHash['quint32', QCCachedPath],
  ) -> None:
    """
    Writes Qt's data member 'QHash<uint, QCCachedPath>
    QCContext::cachedStrokePaths'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCCachedPath
    if isinstance(value, (list, tuple)):
      value = QHash['quint32', QCCachedPath](value)
    if not isinstance(value, QHash['quint32', QCCachedPath]):
      raise TypeException(
          'cachedStrokePaths', value, QHash['quint32', QCCachedPath])
    #  writes the data member QHash<uint, QCCachedPath>
    #      QCContext::cachedStrokePaths
    self.uglySide.call(
        'ritual_set_9QCContext17cachedStrokePaths', self._valueOf(value),
    )

  @states.SET
  def _setStates(self, value: QList[QCState]) -> None:
    """
    Writes Qt's data member 'QList<QCState> QCContext::states'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QCState
    if isinstance(value, (list, tuple)):
      value = QList[QCState](value)
    if not isinstance(value, QList[QCState]):
      raise TypeException('states', value, QList[QCState])
    #  writes the data member QList<QCState> QCContext::states
    self.uglySide.call('ritual_set_9QCContext6states', self._valueOf(value))

  @view.SET
  def _setView(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QCContext::view'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('view', value, QRectF)
    #  writes the data member QRectF QCContext::view
    self.uglySide.call('ritual_set_9QCContext4view', self._valueOf(value))

  @bounds.SET
  def _setBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QCContext::bounds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('bounds', value, QRectF)
    #  writes the data member QRectF QCContext::bounds
    self.uglySide.call('ritual_set_9QCContext6bounds', self._valueOf(value))

  @customMatrix.SET
  def _setCustomMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QCContext::customMatrix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('customMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QCContext::customMatrix
    self.uglySide.call(
        'ritual_set_9QCContext12customMatrix', self._valueOf(value),
    )

  @debugCounters.SET
  def _setDebugCounters(self, value: QCDebugCounters) -> None:
    """
    Writes Qt's data member 'QCDebugCounters QCContext::debugCounters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCDebugCounters
    if not isinstance(value, QCDebugCounters):
      raise TypeException('debugCounters', value, QCDebugCounters)
    #  writes the data member QCDebugCounters QCContext::debugCounters
    self.uglySide.call(
        'ritual_set_9QCContext13debugCounters', self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::dpr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QCContext::dpr
    self.uglySide.call('ritual_set_9QCContext3dpr', value)

  @divsTol.SET
  def _setDivsTol(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::divsTol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('divsTol', value, int, float)
    #  writes the data member float QCContext::divsTol
    self.uglySide.call('ritual_set_9QCContext7divsTol', value)

  @tessTol.SET
  def _setTessTol(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::tessTol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tessTol', value, int, float)
    #  writes the data member float QCContext::tessTol
    self.uglySide.call('ritual_set_9QCContext7tessTol', value)

  @distTol.SET
  def _setDistTol(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::distTol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('distTol', value, int, float)
    #  writes the data member float QCContext::distTol
    self.uglySide.call('ritual_set_9QCContext7distTol', value)

  @devicePxRatio.SET
  def _setDevicePxRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::devicePxRatio'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePxRatio', value, int, float)
    #  writes the data member float QCContext::devicePxRatio
    self.uglySide.call('ritual_set_9QCContext13devicePxRatio', value)

  @prevX.SET
  def _setPrevX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::prevX'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('prevX', value, int, float)
    #  writes the data member float QCContext::prevX
    self.uglySide.call('ritual_set_9QCContext5prevX', value)

  @prevY.SET
  def _setPrevY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::prevY'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('prevY', value, int, float)
    #  writes the data member float QCContext::prevY
    self.uglySide.call('ritual_set_9QCContext5prevY', value)

  @commandsCount.SET
  def _setCommandsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::commandsCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('commandsCount', value, int)
    #  writes the data member int QCContext::commandsCount
    self.uglySide.call('ritual_set_9QCContext13commandsCount', value)

  @commandsDataCount.SET
  def _setCommandsDataCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::commandsDataCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('commandsDataCount', value, int)
    #  writes the data member int QCContext::commandsDataCount
    self.uglySide.call('ritual_set_9QCContext17commandsDataCount', value)

  @verticesCount.SET
  def _setVerticesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::verticesCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('verticesCount', value, int)
    #  writes the data member int QCContext::verticesCount
    self.uglySide.call('ritual_set_9QCContext13verticesCount', value)

  @pointsCount.SET
  def _setPointsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::pointsCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointsCount', value, int)
    #  writes the data member int QCContext::pointsCount
    self.uglySide.call('ritual_set_9QCContext11pointsCount', value)

  @pathsCount.SET
  def _setPathsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::pathsCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathsCount', value, int)
    #  writes the data member int QCContext::pathsCount
    self.uglySide.call('ritual_set_9QCContext10pathsCount', value)

  @fontId.SET
  def _setFontId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::fontId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fontId', value, int)
    #  writes the data member int QCContext::fontId
    self.uglySide.call('ritual_set_9QCContext6fontId', value)

  @colorFontId.SET
  def _setColorFontId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::colorFontId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colorFontId', value, int)
    #  writes the data member int QCContext::colorFontId
    self.uglySide.call('ritual_set_9QCContext11colorFontId', value)

  @fontAlphaMin.SET
  def _setFontAlphaMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::fontAlphaMin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fontAlphaMin', value, int, float)
    #  writes the data member float QCContext::fontAlphaMin
    self.uglySide.call('ritual_set_9QCContext12fontAlphaMin', value)

  @fontAlphaMax.SET
  def _setFontAlphaMax(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCContext::fontAlphaMax'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('fontAlphaMax', value, int, float)
    #  writes the data member float QCContext::fontAlphaMax
    self.uglySide.call('ritual_set_9QCContext12fontAlphaMax', value)

  @preparedPathSerial.SET
  def _setPreparedPathSerial(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCContext::preparedPathSerial'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preparedPathSerial', value, int)
    #  writes the data member uint QCContext::preparedPathSerial
    self.uglySide.call('ritual_set_9QCContext18preparedPathSerial', value)

  @preparedPathIterations.SET
  def _setPreparedPathIterations(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::preparedPathIterations'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preparedPathIterations', value, int)
    #  writes the data member int QCContext::preparedPathIterations
    self.uglySide.call(
        'ritual_set_9QCContext22preparedPathIterations', value,
    )

  @preparedPathCommandsCount.SET
  def _setPreparedPathCommandsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCContext::preparedPathCommandsCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preparedPathCommandsCount', value, int)
    #  writes the data member int QCContext::preparedPathCommandsCount
    self.uglySide.call(
        'ritual_set_9QCContext25preparedPathCommandsCount', value,
    )

  @customMatrixValid.SET
  def _setCustomMatrixValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCContext::customMatrixValid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('customMatrixValid', value, bool)
    #  writes the data member bool QCContext::customMatrixValid
    self.uglySide.call('ritual_set_9QCContext17customMatrixValid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCContext:
    """
    Gives a new QCContext made by Qt's copy constructor: a C++ QCContext of
    its own, which Python owns, holding what this one holds.
    """
    return QCContext(self)

  def __deepcopy__(self, memo: dict) -> QCContext:
    """As '__copy__': C++ copies a QCContext whole."""
    return QCContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCContext::QCContext()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccontext.html#QCContext
    """
    #  QCContext::QCContext()
    self._noteCreation(QCContext, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN9QCContextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCContext) -> None:
    """
    Notes what was given, for Qt's 'QCContext::QCContext(const QCContext
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccontext.html#QCContext

    Parameters
    ----------

    other : QCContext
      Passed on as a value: Qt reads the C++ QCContext, which stays Python's
      own.
    """
    #  QCContext::QCContext(const QCContext &other)
    self._noteCreation(QCContext, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN9QCContextC1ERKS_',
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
