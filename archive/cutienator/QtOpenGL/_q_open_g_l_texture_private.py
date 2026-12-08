"""
QOpenGLTexturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengltexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QOpenGLTexturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QOpenGLTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QOpenGLPixelTransferOptions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLPixelTransferOptions = WAIT['QOpenGLPixelTransferOptions']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLTexturePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLTexturePrivate: a plain Python object standing
  in front of one C++ QOpenGLTexturePrivate.

  C++ hands a QOpenGLTexturePrivate around as a copy, so every C++
  QOpenGLTexturePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLTexturePrivate that has a ritual and that
  Python can call so far, 19 names in all: 'q_func',
  'initializeOpenGLFunctions', 'create', 'destroy', 'bind', 'release',
  'isBound', 'allocateStorage', 'allocateMutableStorage',
  'allocateImmutableStorage', 'setData', 'setCompressedData', 'setWrapMode',
  'wrapMode', 'createTextureView', 'evaluateMipLevels',
  'maximumMipLevelCount', 'mipLevelSize', 'isUsingImmutableStorage'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLTexturePrivate that Python can read are attributes, 31 in all:
  'q_ptr', 'context', 'target', 'bindingTarget', 'textureId', 'format',
  'formatClass', 'requestedMipLevels', 'mipLevels', 'layers', 'faces',
  'samples', 'fixedSamplePositions', 'baseLevel', 'maxLevel',
  'depthStencilMode', 'comparisonFunction', 'comparisonMode', 'minFilter',
  'magFilter', 'maxAnisotropy', 'borderColor', 'minLevelOfDetail',
  'maxLevelOfDetail', 'levelOfDetailBias', 'textureView',
  'autoGenerateMipMaps', 'storageAllocated', 'texFuncs', 'functions',
  'features'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLTexturePrivate::~QOpenGLTexturePrivate()': the destructor:
    Python removes its C++ QOpenGLTexturePrivate by it, and has no other use
    for it.
  - Qt's 'const QOpenGLTexture *QOpenGLTexturePrivate::q_func() const': takes
    in Python what 'QOpenGLTexture *QOpenGLTexturePrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 29 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QOpenGLTexturePrivate is created at the first use, not by
    'QOpenGLTexturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLTexturePrivate back gives a copy the ritual
    made for Python, in a new cute QOpenGLTexturePrivate.
  - Each name of Qt's QOpenGLTexturePrivate that has no cute function yet,
    'resetFuncs', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int)
  def mipLevelSize(mipLevel: int, baseLevelSize: int) -> int:
    """
    Calls Qt's 'int QOpenGLTexturePrivate::mipLevelSize(int mipLevel, int
    baseLevelSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#mipLevelSize

    Parameters
    ----------

    mipLevel : int
      Passed on as it is.

    baseLevelSize : int
      Passed on as it is.
    """
    #  int QOpenGLTexturePrivate::mipLevelSize(int mipLevel, int
    #      baseLevelSize)
    return Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN21QOpenGLTexturePrivate12mipLevelSizeEii',
        mipLevel, baseLevelSize,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLTexturePrivate'

  #  Qt's '~QOpenGLTexturePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLTexturePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QOpenGLTexturePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLTexturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  context = Field()
  target = Field()
  bindingTarget = Field()
  textureId = Field()
  format = Field()
  formatClass = Field()
  requestedMipLevels = Field()
  mipLevels = Field()
  layers = Field()
  faces = Field()
  samples = Field()
  fixedSamplePositions = Field()
  baseLevel = Field()
  maxLevel = Field()
  depthStencilMode = Field()
  comparisonFunction = Field()
  comparisonMode = Field()
  minFilter = Field()
  magFilter = Field()
  maxAnisotropy = Field()
  borderColor = Field()
  minLevelOfDetail = Field()
  maxLevelOfDetail = Field()
  levelOfDetailBias = Field()
  textureView = Field()
  autoGenerateMipMaps = Field()
  storageAllocated = Field()
  texFuncs = Field()
  functions = Field()
  features = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QOpenGLTexture]:
    """
    Reads Qt's data member 'QOpenGLTexture * QOpenGLTexturePrivate::q_ptr'.
    """
    #  reads the data member QOpenGLTexture * QOpenGLTexturePrivate::q_ptr
    address = self.uglySide.call('ritual_get_21QOpenGLTexturePrivate5q_ptr')
    return QOpenGLTexture._cuteAt(address)

  @context.GET
  def _getContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext * QOpenGLTexturePrivate::context'.
    """
    #  reads the data member QOpenGLContext * QOpenGLTexturePrivate::context
    address = self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate7context',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @target.GET
  def _getTarget(self) -> QOpenGLTexture.Target:
    """
    Reads Qt's data member 'QOpenGLTexture::Target
    QOpenGLTexturePrivate::target'.
    """
    #  reads the data member QOpenGLTexture::Target
    #      QOpenGLTexturePrivate::target
    return QOpenGLTexture.Target(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate6target',
    ))

  @bindingTarget.GET
  def _getBindingTarget(self) -> QOpenGLTexture.BindingTarget:
    """
    Reads Qt's data member 'QOpenGLTexture::BindingTarget
    QOpenGLTexturePrivate::bindingTarget'.
    """
    #  reads the data member QOpenGLTexture::BindingTarget
    #      QOpenGLTexturePrivate::bindingTarget
    return QOpenGLTexture.BindingTarget(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate13bindingTarget',
    ))

  @textureId.GET
  def _getTextureId(self) -> int:
    """
    Reads Qt's data member 'GLuint QOpenGLTexturePrivate::textureId'.
    """
    #  reads the data member GLuint QOpenGLTexturePrivate::textureId
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate9textureId')

  @format.GET
  def _getFormat(self) -> QOpenGLTexture.TextureFormat:
    """
    Reads Qt's data member 'QOpenGLTexture::TextureFormat
    QOpenGLTexturePrivate::format'.
    """
    #  reads the data member QOpenGLTexture::TextureFormat
    #      QOpenGLTexturePrivate::format
    return QOpenGLTexture.TextureFormat(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate6format',
    ))

  @formatClass.GET
  def _getFormatClass(self) -> QOpenGLTexture.TextureFormatClass:
    """
    Reads Qt's data member 'QOpenGLTexture::TextureFormatClass
    QOpenGLTexturePrivate::formatClass'.
    """
    #  reads the data member QOpenGLTexture::TextureFormatClass
    #      QOpenGLTexturePrivate::formatClass
    return QOpenGLTexture.TextureFormatClass(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate11formatClass',
    ))

  @requestedMipLevels.GET
  def _getRequestedMipLevels(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::requestedMipLevels'.
    """
    #  reads the data member int QOpenGLTexturePrivate::requestedMipLevels
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate18requestedMipLevels',
    )

  @mipLevels.GET
  def _getMipLevels(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::mipLevels'.
    """
    #  reads the data member int QOpenGLTexturePrivate::mipLevels
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate9mipLevels')

  @layers.GET
  def _getLayers(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::layers'.
    """
    #  reads the data member int QOpenGLTexturePrivate::layers
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate6layers')

  @faces.GET
  def _getFaces(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::faces'.
    """
    #  reads the data member int QOpenGLTexturePrivate::faces
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate5faces')

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::samples'.
    """
    #  reads the data member int QOpenGLTexturePrivate::samples
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate7samples')

  @fixedSamplePositions.GET
  def _getFixedSamplePositions(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLTexturePrivate::fixedSamplePositions'.
    """
    #  reads the data member bool QOpenGLTexturePrivate::fixedSamplePositions
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate20fixedSamplePositions',
    )

  @baseLevel.GET
  def _getBaseLevel(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::baseLevel'.
    """
    #  reads the data member int QOpenGLTexturePrivate::baseLevel
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate9baseLevel')

  @maxLevel.GET
  def _getMaxLevel(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLTexturePrivate::maxLevel'.
    """
    #  reads the data member int QOpenGLTexturePrivate::maxLevel
    return self.uglySide.call('ritual_get_21QOpenGLTexturePrivate8maxLevel')

  @depthStencilMode.GET
  def _getDepthStencilMode(self) -> QOpenGLTexture.DepthStencilMode:
    """
    Reads Qt's data member 'QOpenGLTexture::DepthStencilMode
    QOpenGLTexturePrivate::depthStencilMode'.
    """
    #  reads the data member QOpenGLTexture::DepthStencilMode
    #      QOpenGLTexturePrivate::depthStencilMode
    return QOpenGLTexture.DepthStencilMode(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate16depthStencilMode',
    ))

  @comparisonFunction.GET
  def _getComparisonFunction(self) -> QOpenGLTexture.ComparisonFunction:
    """
    Reads Qt's data member 'QOpenGLTexture::ComparisonFunction
    QOpenGLTexturePrivate::comparisonFunction'.
    """
    #  reads the data member QOpenGLTexture::ComparisonFunction
    #      QOpenGLTexturePrivate::comparisonFunction
    return QOpenGLTexture.ComparisonFunction(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate18comparisonFunction',
    ))

  @comparisonMode.GET
  def _getComparisonMode(self) -> QOpenGLTexture.ComparisonMode:
    """
    Reads Qt's data member 'QOpenGLTexture::ComparisonMode
    QOpenGLTexturePrivate::comparisonMode'.
    """
    #  reads the data member QOpenGLTexture::ComparisonMode
    #      QOpenGLTexturePrivate::comparisonMode
    return QOpenGLTexture.ComparisonMode(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate14comparisonMode',
    ))

  @minFilter.GET
  def _getMinFilter(self) -> QOpenGLTexture.Filter:
    """
    Reads Qt's data member 'QOpenGLTexture::Filter
    QOpenGLTexturePrivate::minFilter'.
    """
    #  reads the data member QOpenGLTexture::Filter
    #      QOpenGLTexturePrivate::minFilter
    return QOpenGLTexture.Filter(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate9minFilter',
    ))

  @magFilter.GET
  def _getMagFilter(self) -> QOpenGLTexture.Filter:
    """
    Reads Qt's data member 'QOpenGLTexture::Filter
    QOpenGLTexturePrivate::magFilter'.
    """
    #  reads the data member QOpenGLTexture::Filter
    #      QOpenGLTexturePrivate::magFilter
    return QOpenGLTexture.Filter(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate9magFilter',
    ))

  @maxAnisotropy.GET
  def _getMaxAnisotropy(self) -> float:
    """
    Reads Qt's data member 'float QOpenGLTexturePrivate::maxAnisotropy'.
    """
    #  reads the data member float QOpenGLTexturePrivate::maxAnisotropy
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate13maxAnisotropy',
    )

  @borderColor.GET
  def _getBorderColor(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QOpenGLTexturePrivate::borderColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLTexturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantList QOpenGLTexturePrivate::borderColor
    address = self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate11borderColor',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @minLevelOfDetail.GET
  def _getMinLevelOfDetail(self) -> float:
    """
    Reads Qt's data member 'float QOpenGLTexturePrivate::minLevelOfDetail'.
    """
    #  reads the data member float QOpenGLTexturePrivate::minLevelOfDetail
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate16minLevelOfDetail',
    )

  @maxLevelOfDetail.GET
  def _getMaxLevelOfDetail(self) -> float:
    """
    Reads Qt's data member 'float QOpenGLTexturePrivate::maxLevelOfDetail'.
    """
    #  reads the data member float QOpenGLTexturePrivate::maxLevelOfDetail
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate16maxLevelOfDetail',
    )

  @levelOfDetailBias.GET
  def _getLevelOfDetailBias(self) -> float:
    """
    Reads Qt's data member 'float QOpenGLTexturePrivate::levelOfDetailBias'.
    """
    #  reads the data member float QOpenGLTexturePrivate::levelOfDetailBias
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate17levelOfDetailBias',
    )

  @textureView.GET
  def _getTextureView(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLTexturePrivate::textureView'.
    """
    #  reads the data member bool QOpenGLTexturePrivate::textureView
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate11textureView',
    )

  @autoGenerateMipMaps.GET
  def _getAutoGenerateMipMaps(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLTexturePrivate::autoGenerateMipMaps'.
    """
    #  reads the data member bool QOpenGLTexturePrivate::autoGenerateMipMaps
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate19autoGenerateMipMaps',
    )

  @storageAllocated.GET
  def _getStorageAllocated(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLTexturePrivate::storageAllocated'.
    """
    #  reads the data member bool QOpenGLTexturePrivate::storageAllocated
    return self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate16storageAllocated',
    )

  @texFuncs.GET
  def _getTexFuncs(self) -> Optional[QOpenGLTextureHelper]:
    """
    Reads Qt's data member 'QOpenGLTextureHelper *
    QOpenGLTexturePrivate::texFuncs'.
    """
    #  reads the data member QOpenGLTextureHelper *
    #      QOpenGLTexturePrivate::texFuncs
    address = self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate8texFuncs',
    )
    from . import QOpenGLTextureHelper
    return QOpenGLTextureHelper._cuteAt(address)

  @functions.GET
  def _getFunctions(self) -> Optional[QOpenGLFunctions]:
    """
    Reads Qt's data member 'QOpenGLFunctions *
    QOpenGLTexturePrivate::functions'.
    """
    #  reads the data member QOpenGLFunctions *
    #      QOpenGLTexturePrivate::functions
    address = self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate9functions',
    )
    from ..QtGui import QOpenGLFunctions
    return QOpenGLFunctions._cuteAt(address)

  @features.GET
  def _getFeatures(self) -> QOpenGLTexture.Features:
    """
    Reads Qt's data member 'QOpenGLTexture::Features
    QOpenGLTexturePrivate::features'.
    """
    #  reads the data member QOpenGLTexture::Features
    #      QOpenGLTexturePrivate::features
    return QOpenGLTexture.Features(self.uglySide.call(
        'ritual_get_21QOpenGLTexturePrivate8features',
    ))

  @overload()
  def isBound(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTexturePrivate::isBound() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#isBound
    """
    #  bool QOpenGLTexturePrivate::isBound() const
    return self.uglySide.call('ritual_ZNK21QOpenGLTexturePrivate7isBoundEv')

  @overload(int)
  def isBound(self, unit: int) -> bool:
    """
    Calls Qt's 'bool QOpenGLTexturePrivate::isBound(uint unit) const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#isBound

    Parameters
    ----------

    unit : int
      Passed on as it is.
    """
    #  bool QOpenGLTexturePrivate::isBound(uint unit) const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate7isBoundEj', unit,
    )

  @overload(QOpenGLTexture.CoordinateDirection)
  def wrapMode(
      self,
      direction: QOpenGLTexture.CoordinateDirection,
  ) -> QOpenGLTexture.WrapMode:
    """
    Calls Qt's 'QOpenGLTexture::WrapMode
    QOpenGLTexturePrivate::wrapMode(QOpenGLTexture::CoordinateDirection
    direction) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#wrapMode

    Parameters
    ----------

    direction : QOpenGLTexture.CoordinateDirection
      Passed on as its number.

    Returns
    -------

    QOpenGLTexture.WrapMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLTexture.WrapMode(number)' gives.
    """
    #  QOpenGLTexture::WrapMode
    #      QOpenGLTexturePrivate::wrapMode(QOpenGLTexture::
    #      CoordinateDirection direction) const
    return QOpenGLTexture.WrapMode(self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate8wrapModeEN14QOpenGLTexture19Coor'
        'dinateDirectionE',
        direction.value,
    ))

  @overload(
      QOpenGLTexture.Target, QOpenGLTexture.TextureFormat, int, int, int,
      int,
  )
  def createTextureView(
      self,
      target: QOpenGLTexture.Target,
      viewFormat: QOpenGLTexture.TextureFormat,
      minimumMipmapLevel: int,
      maximumMipmapLevel: int,
      minimumLayer: int,
      maximumLayer: int,
  ) -> Optional[QOpenGLTexture]:
    """
    Calls Qt's 'QOpenGLTexture
    *QOpenGLTexturePrivate::createTextureView(QOpenGLTexture::Target target,
    QOpenGLTexture::TextureFormat viewFormat, int minimumMipmapLevel, int
    maximumMipmapLevel, int minimumLayer, int maximumLayer) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#createTextureView

    Parameters
    ----------

    target : QOpenGLTexture.Target
      Passed on as its number.

    viewFormat : QOpenGLTexture.TextureFormat
      Passed on as its number.

    minimumMipmapLevel : int
      Passed on as it is.

    maximumMipmapLevel : int
      Passed on as it is.

    minimumLayer : int
      Passed on as it is.

    maximumLayer : int
      Passed on as it is.

    Returns
    -------

    Optional[QOpenGLTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLTexture
    #      *QOpenGLTexturePrivate::createTextureView(QOpenGLTexture::Target
    #      target, QOpenGLTexture::TextureFormat viewFormat, int
    #      minimumMipmapLevel, int maximumMipmapLevel, int minimumLayer, int
    #      maximumLayer) const
    address = self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate17createTextureViewEN14QOpenGLTex'
        'ture6TargetENS0_13TextureFormatEiiii',
        target.value, viewFormat.value, minimumMipmapLevel,
        maximumMipmapLevel, minimumLayer, maximumLayer,
    )
    return QOpenGLTexture._cuteAt(address)

  def evaluateMipLevels(self) -> int:
    """
    Calls Qt's 'int QOpenGLTexturePrivate::evaluateMipLevels() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#evaluateMipLevels
    """
    #  int QOpenGLTexturePrivate::evaluateMipLevels() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate17evaluateMipLevelsEv',
    )

  def maximumMipLevelCount(self) -> int:
    """
    Calls Qt's 'int QOpenGLTexturePrivate::maximumMipLevelCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#maximumMipLevelCount
    """
    #  int QOpenGLTexturePrivate::maximumMipLevelCount() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate20maximumMipLevelCountEv',
    )

  def isUsingImmutableStorage(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTexturePrivate::isUsingImmutableStorage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#isUsingImmutableStorage
    """
    #  bool QOpenGLTexturePrivate::isUsingImmutableStorage() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGLTexturePrivate23isUsingImmutableStorageEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QOpenGLTexture) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture * QOpenGLTexturePrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QOpenGLTexture, NoneType)):
      raise TypeException('q_ptr', value, QOpenGLTexture, NoneType)
    #  writes the data member QOpenGLTexture * QOpenGLTexturePrivate::q_ptr
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate5q_ptr', self._addressOf(value),
    )

  @context.SET
  def _setContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QOpenGLTexturePrivate::context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext * QOpenGLTexturePrivate::context
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate7context', self._addressOf(value),
    )

  @target.SET
  def _setTarget(self, value: QOpenGLTexture.Target) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::Target
    QOpenGLTexturePrivate::target'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.Target):
      raise TypeException('target', value, QOpenGLTexture.Target)
    #  writes the data member QOpenGLTexture::Target
    #      QOpenGLTexturePrivate::target
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate6target', value.value,
    )

  @bindingTarget.SET
  def _setBindingTarget(self, value: QOpenGLTexture.BindingTarget) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::BindingTarget
    QOpenGLTexturePrivate::bindingTarget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.BindingTarget):
      raise TypeException(
          'bindingTarget', value, QOpenGLTexture.BindingTarget)
    #  writes the data member QOpenGLTexture::BindingTarget
    #      QOpenGLTexturePrivate::bindingTarget
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate13bindingTarget', value.value,
    )

  @textureId.SET
  def _setTextureId(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QOpenGLTexturePrivate::textureId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textureId', value, int)
    #  writes the data member GLuint QOpenGLTexturePrivate::textureId
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate9textureId', value)

  @format.SET
  def _setFormat(self, value: QOpenGLTexture.TextureFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::TextureFormat
    QOpenGLTexturePrivate::format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.TextureFormat):
      raise TypeException('format', value, QOpenGLTexture.TextureFormat)
    #  writes the data member QOpenGLTexture::TextureFormat
    #      QOpenGLTexturePrivate::format
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate6format', value.value,
    )

  @formatClass.SET
  def _setFormatClass(
      self,
      value: QOpenGLTexture.TextureFormatClass,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::TextureFormatClass
    QOpenGLTexturePrivate::formatClass'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.TextureFormatClass):
      raise TypeException(
          'formatClass', value, QOpenGLTexture.TextureFormatClass)
    #  writes the data member QOpenGLTexture::TextureFormatClass
    #      QOpenGLTexturePrivate::formatClass
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate11formatClass', value.value,
    )

  @requestedMipLevels.SET
  def _setRequestedMipLevels(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::requestedMipLevels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedMipLevels', value, int)
    #  writes the data member int QOpenGLTexturePrivate::requestedMipLevels
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate18requestedMipLevels', value,
    )

  @mipLevels.SET
  def _setMipLevels(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::mipLevels'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipLevels', value, int)
    #  writes the data member int QOpenGLTexturePrivate::mipLevels
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate9mipLevels', value)

  @layers.SET
  def _setLayers(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::layers'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layers', value, int)
    #  writes the data member int QOpenGLTexturePrivate::layers
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate6layers', value)

  @faces.SET
  def _setFaces(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::faces'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('faces', value, int)
    #  writes the data member int QOpenGLTexturePrivate::faces
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate5faces', value)

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::samples'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QOpenGLTexturePrivate::samples
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate7samples', value)

  @fixedSamplePositions.SET
  def _setFixedSamplePositions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLTexturePrivate::fixedSamplePositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fixedSamplePositions', value, bool)
    #  writes the data member bool
    #      QOpenGLTexturePrivate::fixedSamplePositions
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate20fixedSamplePositions', value,
    )

  @baseLevel.SET
  def _setBaseLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::baseLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('baseLevel', value, int)
    #  writes the data member int QOpenGLTexturePrivate::baseLevel
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate9baseLevel', value)

  @maxLevel.SET
  def _setMaxLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLTexturePrivate::maxLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxLevel', value, int)
    #  writes the data member int QOpenGLTexturePrivate::maxLevel
    self.uglySide.call('ritual_set_21QOpenGLTexturePrivate8maxLevel', value)

  @depthStencilMode.SET
  def _setDepthStencilMode(
      self,
      value: QOpenGLTexture.DepthStencilMode,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::DepthStencilMode
    QOpenGLTexturePrivate::depthStencilMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.DepthStencilMode):
      raise TypeException(
          'depthStencilMode', value, QOpenGLTexture.DepthStencilMode)
    #  writes the data member QOpenGLTexture::DepthStencilMode
    #      QOpenGLTexturePrivate::depthStencilMode
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate16depthStencilMode', value.value,
    )

  @comparisonFunction.SET
  def _setComparisonFunction(
      self,
      value: QOpenGLTexture.ComparisonFunction,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::ComparisonFunction
    QOpenGLTexturePrivate::comparisonFunction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.ComparisonFunction):
      raise TypeException(
          'comparisonFunction', value, QOpenGLTexture.ComparisonFunction)
    #  writes the data member QOpenGLTexture::ComparisonFunction
    #      QOpenGLTexturePrivate::comparisonFunction
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate18comparisonFunction',
        value.value,
    )

  @comparisonMode.SET
  def _setComparisonMode(self, value: QOpenGLTexture.ComparisonMode) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::ComparisonMode
    QOpenGLTexturePrivate::comparisonMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.ComparisonMode):
      raise TypeException(
          'comparisonMode', value, QOpenGLTexture.ComparisonMode)
    #  writes the data member QOpenGLTexture::ComparisonMode
    #      QOpenGLTexturePrivate::comparisonMode
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate14comparisonMode', value.value,
    )

  @minFilter.SET
  def _setMinFilter(self, value: QOpenGLTexture.Filter) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::Filter
    QOpenGLTexturePrivate::minFilter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.Filter):
      raise TypeException('minFilter', value, QOpenGLTexture.Filter)
    #  writes the data member QOpenGLTexture::Filter
    #      QOpenGLTexturePrivate::minFilter
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate9minFilter', value.value,
    )

  @magFilter.SET
  def _setMagFilter(self, value: QOpenGLTexture.Filter) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::Filter
    QOpenGLTexturePrivate::magFilter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.Filter):
      raise TypeException('magFilter', value, QOpenGLTexture.Filter)
    #  writes the data member QOpenGLTexture::Filter
    #      QOpenGLTexturePrivate::magFilter
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate9magFilter', value.value,
    )

  @maxAnisotropy.SET
  def _setMaxAnisotropy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QOpenGLTexturePrivate::maxAnisotropy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxAnisotropy', value, int, float)
    #  writes the data member float QOpenGLTexturePrivate::maxAnisotropy
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate13maxAnisotropy', value,
    )

  @borderColor.SET
  def _setBorderColor(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList
    QOpenGLTexturePrivate::borderColor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('borderColor', value, QList[QVariant])
    #  writes the data member QVariantList QOpenGLTexturePrivate::borderColor
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate11borderColor',
        self._valueOf(value),
    )

  @minLevelOfDetail.SET
  def _setMinLevelOfDetail(self, value: float) -> None:
    """
    Writes Qt's data member 'float QOpenGLTexturePrivate::minLevelOfDetail'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minLevelOfDetail', value, int, float)
    #  writes the data member float QOpenGLTexturePrivate::minLevelOfDetail
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate16minLevelOfDetail', value,
    )

  @maxLevelOfDetail.SET
  def _setMaxLevelOfDetail(self, value: float) -> None:
    """
    Writes Qt's data member 'float QOpenGLTexturePrivate::maxLevelOfDetail'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxLevelOfDetail', value, int, float)
    #  writes the data member float QOpenGLTexturePrivate::maxLevelOfDetail
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate16maxLevelOfDetail', value,
    )

  @levelOfDetailBias.SET
  def _setLevelOfDetailBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QOpenGLTexturePrivate::levelOfDetailBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('levelOfDetailBias', value, int, float)
    #  writes the data member float QOpenGLTexturePrivate::levelOfDetailBias
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate17levelOfDetailBias', value,
    )

  @textureView.SET
  def _setTextureView(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGLTexturePrivate::textureView'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureView', value, bool)
    #  writes the data member bool QOpenGLTexturePrivate::textureView
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate11textureView', value,
    )

  @autoGenerateMipMaps.SET
  def _setAutoGenerateMipMaps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLTexturePrivate::autoGenerateMipMaps'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoGenerateMipMaps', value, bool)
    #  writes the data member bool QOpenGLTexturePrivate::autoGenerateMipMaps
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate19autoGenerateMipMaps', value,
    )

  @storageAllocated.SET
  def _setStorageAllocated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGLTexturePrivate::storageAllocated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('storageAllocated', value, bool)
    #  writes the data member bool QOpenGLTexturePrivate::storageAllocated
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate16storageAllocated', value,
    )

  @texFuncs.SET
  def _setTexFuncs(self, value: QOpenGLTextureHelper) -> None:
    """
    Writes Qt's data member 'QOpenGLTextureHelper *
    QOpenGLTexturePrivate::texFuncs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLTextureHelper
    if not isinstance(value, (QOpenGLTextureHelper, NoneType)):
      raise TypeException('texFuncs', value, QOpenGLTextureHelper, NoneType)
    #  writes the data member QOpenGLTextureHelper *
    #      QOpenGLTexturePrivate::texFuncs
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate8texFuncs',
        self._addressOf(value),
    )

  @functions.SET
  def _setFunctions(self, value: QOpenGLFunctions) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions *
    QOpenGLTexturePrivate::functions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLFunctions
    if not isinstance(value, (QOpenGLFunctions, NoneType)):
      raise TypeException('functions', value, QOpenGLFunctions, NoneType)
    #  writes the data member QOpenGLFunctions *
    #      QOpenGLTexturePrivate::functions
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate9functions',
        self._addressOf(value, 'QOpenGLFunctions'),
    )

  @features.SET
  def _setFeatures(self, value: QOpenGLTexture.Features) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::Features
    QOpenGLTexturePrivate::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.Features):
      raise TypeException('features', value, QOpenGLTexture.Features)
    #  writes the data member QOpenGLTexture::Features
    #      QOpenGLTexturePrivate::features
    self.uglySide.call(
        'ritual_set_21QOpenGLTexturePrivate8features', value.value,
    )

  @overload(
      int, int, int, QOpenGLTexture.CubeMapFace, QOpenGLTexture.PixelFormat,
      QOpenGLTexture.PixelType, object, QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, QOpenGLTexture.CubeMapFace, QOpenGLTexture.PixelFormat,
      QOpenGLTexture.PixelType, object, NoneType,
  )
  def setData(
      self,
      mipLevel: int,
      layer: int,
      layerCount: int,
      cubeFace: QOpenGLTexture.CubeMapFace,
      sourceFormat: QOpenGLTexture.PixelFormat,
      sourceType: QOpenGLTexture.PixelType,
      data: object,
      options: Optional[QOpenGLPixelTransferOptions],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::setData(int mipLevel, int layer,
    int layerCount, QOpenGLTexture::CubeMapFace cubeFace,
    QOpenGLTexture::PixelFormat sourceFormat, QOpenGLTexture::PixelType
    sourceType, const void *data, const QOpenGLPixelTransferOptions *const
    options)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#setData

    Parameters
    ----------

    mipLevel : int
      Passed on as it is.

    layer : int
      Passed on as it is.

    layerCount : int
      Passed on as it is.

    cubeFace : QOpenGLTexture.CubeMapFace
      Passed on as its number.

    sourceFormat : QOpenGLTexture.PixelFormat
      Passed on as its number.

    sourceType : QOpenGLTexture.PixelType
      Passed on as its number.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLTexturePrivate::setData(int mipLevel, int layer, int
    #      layerCount, QOpenGLTexture::CubeMapFace cubeFace,
    #      QOpenGLTexture::PixelFormat sourceFormat,
    #      QOpenGLTexture::PixelType sourceType, const void *data, const
    #      QOpenGLPixelTransferOptions *const options)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate7setDataEiiiN14QOpenGLTexture11Cub'
        'eMapFaceENS0_11PixelFormatENS0_9PixelTypeEPKvPK27QOpenGLPixelTrans'
        'ferOptions',
        mipLevel, layer, layerCount, cubeFace.value, sourceFormat.value,
        sourceType.value, data[0], self._addressOf(options),
    )

  @overload(
      int, int, int, int, int, int, int, int, int,
      QOpenGLTexture.CubeMapFace, QOpenGLTexture.PixelFormat,
      QOpenGLTexture.PixelType, object, QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int,
      QOpenGLTexture.CubeMapFace, QOpenGLTexture.PixelFormat,
      QOpenGLTexture.PixelType, object, NoneType,
  )
  def setData(
      self,
      xOffset: int,
      yOffset: int,
      zOffset: int,
      width: int,
      height: int,
      depth: int,
      mipLevel: int,
      layer: int,
      layerCount: int,
      cubeFace: QOpenGLTexture.CubeMapFace,
      sourceFormat: QOpenGLTexture.PixelFormat,
      sourceType: QOpenGLTexture.PixelType,
      data: object,
      options: Optional[QOpenGLPixelTransferOptions],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::setData(int xOffset, int yOffset,
    int zOffset, int width, int height, int depth, int mipLevel, int layer,
    int layerCount, QOpenGLTexture::CubeMapFace cubeFace,
    QOpenGLTexture::PixelFormat sourceFormat, QOpenGLTexture::PixelType
    sourceType, const void *data, const QOpenGLPixelTransferOptions *const
    options)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#setData

    Parameters
    ----------

    xOffset : int
      Passed on as it is.

    yOffset : int
      Passed on as it is.

    zOffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    mipLevel : int
      Passed on as it is.

    layer : int
      Passed on as it is.

    layerCount : int
      Passed on as it is.

    cubeFace : QOpenGLTexture.CubeMapFace
      Passed on as its number.

    sourceFormat : QOpenGLTexture.PixelFormat
      Passed on as its number.

    sourceType : QOpenGLTexture.PixelType
      Passed on as its number.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLTexturePrivate::setData(int xOffset, int yOffset, int
    #      zOffset, int width, int height, int depth, int mipLevel, int
    #      layer, int layerCount, QOpenGLTexture::CubeMapFace cubeFace,
    #      QOpenGLTexture::PixelFormat sourceFormat,
    #      QOpenGLTexture::PixelType sourceType, const void *data, const
    #      QOpenGLPixelTransferOptions *const options)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate7setDataEiiiiiiiiiN14QOpenGLTextur'
        'e11CubeMapFaceENS0_11PixelFormatENS0_9PixelTypeEPKvPK27QOpenGLPixe'
        'lTransferOptions',
        xOffset, yOffset, zOffset, width, height, depth, mipLevel, layer,
        layerCount, cubeFace.value, sourceFormat.value, sourceType.value,
        data[0], self._addressOf(options),
    )

  @overload(
      int, int, int, QOpenGLTexture.CubeMapFace, int, object,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, QOpenGLTexture.CubeMapFace, int, object, NoneType)
  def setCompressedData(
      self,
      mipLevel: int,
      layer: int,
      layerCount: int,
      cubeFace: QOpenGLTexture.CubeMapFace,
      dataSize: int,
      data: object,
      options: Optional[QOpenGLPixelTransferOptions],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::setCompressedData(int mipLevel,
    int layer, int layerCount, QOpenGLTexture::CubeMapFace cubeFace, int
    dataSize, const void *data, const QOpenGLPixelTransferOptions *const
    options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#setCompressedData

    Parameters
    ----------

    mipLevel : int
      Passed on as it is.

    layer : int
      Passed on as it is.

    layerCount : int
      Passed on as it is.

    cubeFace : QOpenGLTexture.CubeMapFace
      Passed on as its number.

    dataSize : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLTexturePrivate::setCompressedData(int mipLevel, int layer,
    #      int layerCount, QOpenGLTexture::CubeMapFace cubeFace, int
    #      dataSize, const void *data, const QOpenGLPixelTransferOptions
    #      *const options)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate17setCompressedDataEiiiN14QOpenGLT'
        'exture11CubeMapFaceEiPKvPK27QOpenGLPixelTransferOptions',
        mipLevel, layer, layerCount, cubeFace.value, dataSize, data[0],
        self._addressOf(options),
    )

  @overload(QOpenGLTexture.WrapMode)
  def setWrapMode(self, mode: QOpenGLTexture.WrapMode) -> None:
    """
    Calls Qt's 'void
    QOpenGLTexturePrivate::setWrapMode(QOpenGLTexture::WrapMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#setWrapMode

    Parameters
    ----------

    mode : QOpenGLTexture.WrapMode
      Passed on as its number.
    """
    #  void QOpenGLTexturePrivate::setWrapMode(QOpenGLTexture::WrapMode mode)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate11setWrapModeEN14QOpenGLTexture8Wr'
        'apModeE',
        mode.value,
    )

  @overload(QOpenGLTexture.CoordinateDirection, QOpenGLTexture.WrapMode)
  def setWrapMode(
      self,
      direction: QOpenGLTexture.CoordinateDirection,
      mode: QOpenGLTexture.WrapMode,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTexturePrivate::setWrapMode(QOpenGLTexture::CoordinateDirection
    direction, QOpenGLTexture::WrapMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#setWrapMode

    Parameters
    ----------

    direction : QOpenGLTexture.CoordinateDirection
      Passed on as its number.

    mode : QOpenGLTexture.WrapMode
      Passed on as its number.
    """
    #  void QOpenGLTexturePrivate::setWrapMode(QOpenGLTexture::
    #      CoordinateDirection direction, QOpenGLTexture::WrapMode mode)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate11setWrapModeEN14QOpenGLTexture19C'
        'oordinateDirectionENS0_8WrapModeE',
        direction.value, mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLTexturePrivate:
    """
    Gives a new QOpenGLTexturePrivate made by Qt's copy constructor: a C++
    QOpenGLTexturePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLTexturePrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLTexturePrivate:
    """As '__copy__': C++ copies a QOpenGLTexturePrivate whole."""
    return QOpenGLTexturePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLTexture.Target, QOpenGLTexture)
  @overload(QOpenGLTexture.Target, NoneType)
  def __init__(
      self,
      textureTarget: QOpenGLTexture.Target,
      qq: Optional[QOpenGLTexture],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLTexturePrivate::QOpenGLTexturePrivate(QOpenGLTexture::Target
    textureTarget, QOpenGLTexture *qq)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#QOpenGLTexturePrivate

    Parameters
    ----------

    textureTarget : QOpenGLTexture.Target
      Passed on as its number.

    qq : Optional[QOpenGLTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLTexturePrivate::QOpenGLTexturePrivate(QOpenGLTexture::Target
    #      textureTarget, QOpenGLTexture *qq)
    self._noteCreation(QOpenGLTexturePrivate, lambda: Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN21QOpenGLTexturePrivateC1EN14QOpenGLTexture6TargetEPS0_',
        textureTarget.value, self._addressOf(qq),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLTexturePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLTexturePrivate::QOpenGLTexturePrivate(const QOpenGLTexturePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#QOpenGLTexturePrivate

    Parameters
    ----------

    other : QOpenGLTexturePrivate
      Passed on as a value: Qt reads the C++ QOpenGLTexturePrivate, which
      stays Python's own.
    """
    #  QOpenGLTexturePrivate::QOpenGLTexturePrivate(const
    #      QOpenGLTexturePrivate &other)
    self._noteCreation(QOpenGLTexturePrivate, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN21QOpenGLTexturePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QOpenGLTexture]:
    """
    Calls Qt's 'QOpenGLTexture *QOpenGLTexturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#q_func

    Returns
    -------

    Optional[QOpenGLTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLTexture *QOpenGLTexturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QOpenGLTexturePrivate6q_funcEv')
    return QOpenGLTexture._cuteAt(address)

  def initializeOpenGLFunctions(self) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html
    """
    #  void QOpenGLTexturePrivate::initializeOpenGLFunctions()
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate25initializeOpenGLFunctionsEv',
    )

  def create(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTexturePrivate::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#create
    """
    #  bool QOpenGLTexturePrivate::create()
    return self.uglySide.call('ritual_ZN21QOpenGLTexturePrivate6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#destroy
    """
    #  void QOpenGLTexturePrivate::destroy()
    self.uglySide.call('ritual_ZN21QOpenGLTexturePrivate7destroyEv')

  @overload()
  def bind(self) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::bind()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#bind
    """
    #  void QOpenGLTexturePrivate::bind()
    self.uglySide.call('ritual_ZN21QOpenGLTexturePrivate4bindEv')

  @overload(int)
  @overload(int, QOpenGLTexture.TextureUnitReset)
  def bind(
      self,
      unit: int,
      reset: QOpenGLTexture.TextureUnitReset = (
          QOpenGLTexture.TextureUnitReset.DontResetTextureUnit),
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::bind(uint unit,
    QOpenGLTexture::TextureUnitReset reset)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#bind

    Parameters
    ----------

    unit : int
      Passed on as it is.

    reset : QOpenGLTexture.TextureUnitReset
      Passed on as its number. May be left out, as in Qt: it is then
      QOpenGLTexture.TextureUnitReset.DontResetTextureUnit.
    """
    #  void QOpenGLTexturePrivate::bind(uint unit,
    #      QOpenGLTexture::TextureUnitReset reset)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate4bindEjN14QOpenGLTexture16TextureU'
        'nitResetE',
        unit, reset.value,
    )

  @overload()
  def release(self) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::release()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#release
    """
    #  void QOpenGLTexturePrivate::release()
    self.uglySide.call('ritual_ZN21QOpenGLTexturePrivate7releaseEv')

  @overload(int)
  @overload(int, QOpenGLTexture.TextureUnitReset)
  def release(
      self,
      unit: int,
      reset: QOpenGLTexture.TextureUnitReset = (
          QOpenGLTexture.TextureUnitReset.DontResetTextureUnit),
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::release(uint unit,
    QOpenGLTexture::TextureUnitReset reset)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltextureprivate.html#release

    Parameters
    ----------

    unit : int
      Passed on as it is.

    reset : QOpenGLTexture.TextureUnitReset
      Passed on as its number. May be left out, as in Qt: it is then
      QOpenGLTexture.TextureUnitReset.DontResetTextureUnit.
    """
    #  void QOpenGLTexturePrivate::release(uint unit,
    #      QOpenGLTexture::TextureUnitReset reset)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate7releaseEjN14QOpenGLTexture16Textu'
        'reUnitResetE',
        unit, reset.value,
    )

  @overload(QOpenGLTexture.PixelFormat, QOpenGLTexture.PixelType)
  def allocateStorage(
      self,
      pixelFormat: QOpenGLTexture.PixelFormat,
      pixelType: QOpenGLTexture.PixelType,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTexturePrivate::allocateStorage(QOpenGLTexture::PixelFormat
    pixelFormat, QOpenGLTexture::PixelType pixelType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#allocateStorage

    Parameters
    ----------

    pixelFormat : QOpenGLTexture.PixelFormat
      Passed on as its number.

    pixelType : QOpenGLTexture.PixelType
      Passed on as its number.
    """
    #  void
    #      QOpenGLTexturePrivate::allocateStorage(QOpenGLTexture::PixelFormat
    #      pixelFormat, QOpenGLTexture::PixelType pixelType)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate15allocateStorageEN14QOpenGLTextur'
        'e11PixelFormatENS0_9PixelTypeE',
        pixelFormat.value, pixelType.value,
    )

  @overload(QOpenGLTexture.PixelFormat, QOpenGLTexture.PixelType)
  def allocateMutableStorage(
      self,
      pixelFormat: QOpenGLTexture.PixelFormat,
      pixelType: QOpenGLTexture.PixelType,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTexturePrivate::allocateMutableStorage(QOpenGLTexture::PixelFormat
    pixelFormat, QOpenGLTexture::PixelType pixelType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html#allocateMutableStorage

    Parameters
    ----------

    pixelFormat : QOpenGLTexture.PixelFormat
      Passed on as its number.

    pixelType : QOpenGLTexture.PixelType
      Passed on as its number.
    """
    #  void QOpenGLTexturePrivate::allocateMutableStorage(QOpenGLTexture::
    #      PixelFormat pixelFormat, QOpenGLTexture::PixelType pixelType)
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate22allocateMutableStorageEN14QOpenG'
        'LTexture11PixelFormatENS0_9PixelTypeE',
        pixelFormat.value, pixelType.value,
    )

  def allocateImmutableStorage(self) -> None:
    """
    Calls Qt's 'void QOpenGLTexturePrivate::allocateImmutableStorage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltextureprivate.html
    """
    #  void QOpenGLTexturePrivate::allocateImmutableStorage()
    self.uglySide.call(
        'ritual_ZN21QOpenGLTexturePrivate24allocateImmutableStorageEv',
    )

  @staticmethod
  def resetFuncs(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLTexturePrivate::resetFuncs(QOpenGLTextureHelper
    *funcs)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QOpenGLTexturePrivate.resetFuncs' has no cute function yet. Qt's "
        "'void QOpenGLTexturePrivate::resetFuncs(QOpenGLTextureHelper "
        "*funcs)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
