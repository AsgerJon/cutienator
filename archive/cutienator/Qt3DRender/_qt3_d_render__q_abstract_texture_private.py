"""
Qt3DRender::QAbstractTexturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qabstracttexture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QAbstractTexturePrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QAbstractTexturePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QAbstractTexturePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QAbstractTexturePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QAbstractTexturePrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QAbstractTexturePrivate that has a
  ritual and that Python can call so far, 5 names in all: 'q_func',
  'dataFunctor', 'setStatus', 'setHandle', 'setHandleType'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QAbstractTexturePrivate that Python can read are attributes, 21
  in all: 'm_target', 'm_format', 'm_width', 'm_height', 'm_depth',
  'm_autoMipMap', 'm_minFilter', 'm_magFilter', 'm_status',
  'm_maximumAnisotropy', 'm_comparisonFunction', 'm_comparisonMode',
  'm_textureImages', 'm_layers', 'm_samples', 'm_mipmapLevels',
  'm_sharedTextureId', 'm_handleType', 'm_handle', 'm_pendingDataUpdates',
  'm_dataFunctor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractTexture
    *Qt3DRender::QAbstractTexturePrivate::q_func() const': takes in Python
    what 'QAbstractTexture *Qt3DRender::QAbstractTexturePrivate::q_func()'
    takes.
  - Qt's 'void Qt3DRender::QAbstractTexturePrivate::setDataFunctor(const
    QTextureGeneratorPtr &generator)': names
    'Qt3DRender::QTextureGeneratorPtr', which has no cute class yet.
  - Qt's 'writes the data member QTextureGeneratorPtr
    Qt3DRender::QAbstractTexturePrivate::m_dataFunctor': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QAbstractTexturePrivate is created at the first use,
    not by 'Qt3DRender::QAbstractTexturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QAbstractTexturePrivate.
  - Each name of Qt's Qt3DRender::QAbstractTexturePrivate that has no cute
    function yet, 'setDataFunctor', holds a function that raises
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
  __qt_class__ = 'Qt3DRender::QAbstractTexturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QAbstractTexturePrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_target = Field()
  m_format = Field()
  m_width = Field()
  m_height = Field()
  m_depth = Field()
  m_autoMipMap = Field()
  m_minFilter = Field()
  m_magFilter = Field()
  m_status = Field()
  m_maximumAnisotropy = Field()
  m_comparisonFunction = Field()
  m_comparisonMode = Field()
  m_textureImages = Field()
  m_layers = Field()
  m_samples = Field()
  m_mipmapLevels = Field()
  m_sharedTextureId = Field()
  m_handleType = Field()
  m_handle = Field()
  m_pendingDataUpdates = Field()
  m_dataFunctor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Qt3DRender.QAbstractTexture.Target:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Target
    Qt3DRender::QAbstractTexturePrivate::m_target'.
    """
    #  reads the data member QAbstractTexture::Target
    #      Qt3DRender::QAbstractTexturePrivate::m_target
    return Qt3DRender.QAbstractTexture.Target(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_target',
    ))

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QAbstractTexture.TextureFormat:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::QAbstractTexturePrivate::m_format'.
    """
    #  reads the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::QAbstractTexturePrivate::m_format
    return Qt3DRender.QAbstractTexture.TextureFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_format',
    ))

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_width'.
    """
    #  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_height'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_height',
    )

  @m_depth.GET
  def _getM_depth(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_depth'.
    """
    #  reads the data member int Qt3DRender::QAbstractTexturePrivate::m_depth
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate7m_depth',
    )

  @m_autoMipMap.GET
  def _getM_autoMipMap(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QAbstractTexturePrivate::m_autoMipMap'.
    """
    #  reads the data member bool
    #      Qt3DRender::QAbstractTexturePrivate::m_autoMipMap
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate12m_autoMipMap',
    )

  @m_minFilter.GET
  def _getM_minFilter(self) -> Qt3DRender.QAbstractTexture.Filter:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::QAbstractTexturePrivate::m_minFilter'.
    """
    #  reads the data member QAbstractTexture::Filter
    #      Qt3DRender::QAbstractTexturePrivate::m_minFilter
    return Qt3DRender.QAbstractTexture.Filter(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate11m_minFilter',
    ))

  @m_magFilter.GET
  def _getM_magFilter(self) -> Qt3DRender.QAbstractTexture.Filter:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::QAbstractTexturePrivate::m_magFilter'.
    """
    #  reads the data member QAbstractTexture::Filter
    #      Qt3DRender::QAbstractTexturePrivate::m_magFilter
    return Qt3DRender.QAbstractTexture.Filter(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate11m_magFilter',
    ))

  @m_status.GET
  def _getM_status(self) -> Qt3DRender.QAbstractTexture.Status:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::QAbstractTexturePrivate::m_status'.
    """
    #  reads the data member QAbstractTexture::Status
    #      Qt3DRender::QAbstractTexturePrivate::m_status
    return Qt3DRender.QAbstractTexture.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_status',
    ))

  @m_maximumAnisotropy.GET
  def _getM_maximumAnisotropy(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy'.
    """
    #  reads the data member float
    #      Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate19m_maximumAnisotr'
        'opy',
    )

  @m_comparisonFunction.GET
  def _getM_comparisonFunction(
      self,
  ) -> Qt3DRender.QAbstractTexture.ComparisonFunction:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonFunction
    Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction'.
    """
    #  reads the data member QAbstractTexture::ComparisonFunction
    #      Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction
    return Qt3DRender.QAbstractTexture.ComparisonFunction(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate20m_comparisonFunc'
        'tion',
    ))

  @m_comparisonMode.GET
  def _getM_comparisonMode(
      self,
  ) -> Qt3DRender.QAbstractTexture.ComparisonMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonMode
    Qt3DRender::QAbstractTexturePrivate::m_comparisonMode'.
    """
    #  reads the data member QAbstractTexture::ComparisonMode
    #      Qt3DRender::QAbstractTexturePrivate::m_comparisonMode
    return Qt3DRender.QAbstractTexture.ComparisonMode(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate16m_comparisonMode',
    ))

  @m_textureImages.GET
  def _getM_textureImages(self) -> QList[Qt3DRender.QAbstractTextureImage]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QAbstractTextureImage *>
    Qt3DRender::QAbstractTexturePrivate::m_textureImages' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QAbstractTexturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QAbstractTextureImage *>
    #      Qt3DRender::QAbstractTexturePrivate::m_textureImages
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate15m_textureImages',
    )
    return QList[Qt3DRender.QAbstractTextureImage]._cuteInside(address, self)

  @m_layers.GET
  def _getM_layers(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_layers'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_layers
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_layers',
    )

  @m_samples.GET
  def _getM_samples(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_samples'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_samples
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate9m_samples',
    )

  @m_mipmapLevels.GET
  def _getM_mipmapLevels(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate14m_mipmapLevels',
    )

  @m_sharedTextureId.GET
  def _getM_sharedTextureId(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId'.
    """
    #  reads the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate17m_sharedTextureI'
        'd',
    )

  @m_handleType.GET
  def _getM_handleType(self) -> Qt3DRender.QAbstractTexture.HandleType:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::HandleType
    Qt3DRender::QAbstractTexturePrivate::m_handleType'.
    """
    #  reads the data member QAbstractTexture::HandleType
    #      Qt3DRender::QAbstractTexturePrivate::m_handleType
    return Qt3DRender.QAbstractTexture.HandleType(self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate12m_handleType',
    ))

  @m_handle.GET
  def _getM_handle(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    Qt3DRender::QAbstractTexturePrivate::m_handle' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QAbstractTexturePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVariant
    #      Qt3DRender::QAbstractTexturePrivate::m_handle
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate8m_handle',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_pendingDataUpdates.GET
  def _getM_pendingDataUpdates(self) -> QList[Qt3DRender.QTextureDataUpdate]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QTextureDataUpdate>
    Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QAbstractTexturePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QTextureDataUpdate>
    #      Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate20m_pendingDataUpd'
        'ates',
    )
    return QList[Qt3DRender.QTextureDataUpdate]._cuteInside(address, self)

  @m_dataFunctor.GET
  def _getM_dataFunctor(self) -> Optional[Qt3DRender.QTextureGenerator]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureGeneratorPtr
    Qt3DRender::QAbstractTexturePrivate::m_dataFunctor'.
    """
    #  reads the data member QTextureGeneratorPtr
    #      Qt3DRender::QAbstractTexturePrivate::m_dataFunctor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QAbstractTexturePrivate13m_dataFunctor',
    )
    return Qt3DRender.QTextureGenerator._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QAbstractTexturePrivate__qsp_Qt3DRender_QTextureGe'
            'nerator'))

  def dataFunctor(self) -> Optional[Qt3DRender.QTextureGenerator]:
    """
    Calls Qt's 'QTextureGeneratorPtr
    Qt3DRender::QAbstractTexturePrivate::dataFunctor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html

    Returns
    -------

    Optional[Qt3DRender.QTextureGenerator]
      The cute object the QSharedPointer<Qt3DRender::QTextureGenerator> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  QTextureGeneratorPtr
    #      Qt3DRender::QAbstractTexturePrivate::dataFunctor() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender23QAbstractTexturePrivate11dataFunctorEv',
    )
    return Qt3DRender.QTextureGenerator._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QAbstractTexturePrivate__qsp_Qt3DRender_QTextureGe'
            'nerator'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.SET
  def _setM_target(self, value: Qt3DRender.QAbstractTexture.Target) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Target
    Qt3DRender::QAbstractTexturePrivate::m_target'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Target):
      raise TypeException(
          'm_target', value, Qt3DRender.QAbstractTexture.Target)
    #  writes the data member QAbstractTexture::Target
    #      Qt3DRender::QAbstractTexturePrivate::m_target
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_target',
        value.value,
    )

  @m_format.SET
  def _setM_format(
      self,
      value: Qt3DRender.QAbstractTexture.TextureFormat,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::QAbstractTexturePrivate::m_format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.TextureFormat):
      raise TypeException(
          'm_format', value, Qt3DRender.QAbstractTexture.TextureFormat)
    #  writes the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::QAbstractTexturePrivate::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_format',
        value.value,
    )

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate7m_width', value,
    )

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_height', value,
    )

  @m_depth.SET
  def _setM_depth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depth', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_depth
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate7m_depth', value,
    )

  @m_autoMipMap.SET
  def _setM_autoMipMap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QAbstractTexturePrivate::m_autoMipMap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoMipMap', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QAbstractTexturePrivate::m_autoMipMap
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate12m_autoMipMap',
        value,
    )

  @m_minFilter.SET
  def _setM_minFilter(
      self,
      value: Qt3DRender.QAbstractTexture.Filter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::QAbstractTexturePrivate::m_minFilter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Filter):
      raise TypeException(
          'm_minFilter', value, Qt3DRender.QAbstractTexture.Filter)
    #  writes the data member QAbstractTexture::Filter
    #      Qt3DRender::QAbstractTexturePrivate::m_minFilter
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate11m_minFilter',
        value.value,
    )

  @m_magFilter.SET
  def _setM_magFilter(
      self,
      value: Qt3DRender.QAbstractTexture.Filter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::QAbstractTexturePrivate::m_magFilter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Filter):
      raise TypeException(
          'm_magFilter', value, Qt3DRender.QAbstractTexture.Filter)
    #  writes the data member QAbstractTexture::Filter
    #      Qt3DRender::QAbstractTexturePrivate::m_magFilter
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate11m_magFilter',
        value.value,
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DRender.QAbstractTexture.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::QAbstractTexturePrivate::m_status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Status):
      raise TypeException(
          'm_status', value, Qt3DRender.QAbstractTexture.Status)
    #  writes the data member QAbstractTexture::Status
    #      Qt3DRender::QAbstractTexturePrivate::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_status',
        value.value,
    )

  @m_maximumAnisotropy.SET
  def _setM_maximumAnisotropy(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maximumAnisotropy', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QAbstractTexturePrivate::m_maximumAnisotropy
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate19m_maximumAnisotr'
        'opy',
        value,
    )

  @m_comparisonFunction.SET
  def _setM_comparisonFunction(
      self,
      value: Qt3DRender.QAbstractTexture.ComparisonFunction,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonFunction
    Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.ComparisonFunction):
      raise TypeException(
          'm_comparisonFunction', value, Qt3DRender.QAbstractTexture.ComparisonFunction)
    #  writes the data member QAbstractTexture::ComparisonFunction
    #      Qt3DRender::QAbstractTexturePrivate::m_comparisonFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate20m_comparisonFunc'
        'tion',
        value.value,
    )

  @m_comparisonMode.SET
  def _setM_comparisonMode(
      self,
      value: Qt3DRender.QAbstractTexture.ComparisonMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonMode
    Qt3DRender::QAbstractTexturePrivate::m_comparisonMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.ComparisonMode):
      raise TypeException(
          'm_comparisonMode', value, Qt3DRender.QAbstractTexture.ComparisonMode)
    #  writes the data member QAbstractTexture::ComparisonMode
    #      Qt3DRender::QAbstractTexturePrivate::m_comparisonMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate16m_comparisonMode',
        value.value,
    )

  @m_textureImages.SET
  def _setM_textureImages(
      self,
      value: QList[Qt3DRender.QAbstractTextureImage],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QAbstractTextureImage *>
    Qt3DRender::QAbstractTexturePrivate::m_textureImages'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QAbstractTextureImage](value)
    if not isinstance(value, QList[Qt3DRender.QAbstractTextureImage]):
      raise TypeException(
          'm_textureImages', value, QList[Qt3DRender.QAbstractTextureImage])
    #  writes the data member QList<QAbstractTextureImage *>
    #      Qt3DRender::QAbstractTexturePrivate::m_textureImages
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate15m_textureImages',
        self._valueOf(value),
    )

  @m_layers.SET
  def _setM_layers(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_layers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layers', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_layers
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_layers', value,
    )

  @m_samples.SET
  def _setM_samples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_samples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_samples', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_samples
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate9m_samples', value,
    )

  @m_mipmapLevels.SET
  def _setM_mipmapLevels(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmapLevels', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_mipmapLevels
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate14m_mipmapLevels',
        value,
    )

  @m_sharedTextureId.SET
  def _setM_sharedTextureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sharedTextureId', value, int)
    #  writes the data member int
    #      Qt3DRender::QAbstractTexturePrivate::m_sharedTextureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate17m_sharedTextureI'
        'd',
        value,
    )

  @m_handleType.SET
  def _setM_handleType(
      self,
      value: Qt3DRender.QAbstractTexture.HandleType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::HandleType
    Qt3DRender::QAbstractTexturePrivate::m_handleType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.HandleType):
      raise TypeException(
          'm_handleType', value, Qt3DRender.QAbstractTexture.HandleType)
    #  writes the data member QAbstractTexture::HandleType
    #      Qt3DRender::QAbstractTexturePrivate::m_handleType
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate12m_handleType',
        value.value,
    )

  @m_handle.SET
  def _setM_handle(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::QAbstractTexturePrivate::m_handle'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_handle', value, QVariant)
    #  writes the data member QVariant
    #      Qt3DRender::QAbstractTexturePrivate::m_handle
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate8m_handle',
        self._valueOf(value),
    )

  @m_pendingDataUpdates.SET
  def _setM_pendingDataUpdates(
      self,
      value: QList[Qt3DRender.QTextureDataUpdate],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QTextureDataUpdate>
    Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QTextureDataUpdate](value)
    if not isinstance(value, QList[Qt3DRender.QTextureDataUpdate]):
      raise TypeException(
          'm_pendingDataUpdates', value, QList[Qt3DRender.QTextureDataUpdate])
    #  writes the data member QList<QTextureDataUpdate>
    #      Qt3DRender::QAbstractTexturePrivate::m_pendingDataUpdates
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QAbstractTexturePrivate20m_pendingDataUpd'
        'ates',
        self._valueOf(value),
    )

  @overload(Qt3DRender.QAbstractTexture.Status)
  def setStatus(self, status: Qt3DRender.QAbstractTexture.Status) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QAbstractTexturePrivate::setStatus(QAbstractTexture::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html#setStatus

    Parameters
    ----------

    status : Qt3DRender.QAbstractTexture.Status
      Passed on as its number.
    """
    #  void Qt3DRender::QAbstractTexturePrivate::setStatus(QAbstractTexture::
    #      Status status)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender23QAbstractTexturePrivate9setStatusENS_16QAbs'
        'tractTexture6StatusE',
        status.value,
    )

  @overload(QVariant)
  def setHandle(self, handle: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DRender::QAbstractTexturePrivate::setHandle(const
    QVariant &handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html#setHandle

    Parameters
    ----------

    handle : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DRender::QAbstractTexturePrivate::setHandle(const QVariant
    #      &handle)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender23QAbstractTexturePrivate9setHandleERK8QVaria'
        'nt',
        self._valueOf(handle),
    )

  @overload(Qt3DRender.QAbstractTexture.HandleType)
  def setHandleType(
      self,
      type: Qt3DRender.QAbstractTexture.HandleType,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QAbstractTexturePrivate::setHandleType(QAbstractTexture::
    HandleType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html

    Parameters
    ----------

    type : Qt3DRender.QAbstractTexture.HandleType
      Passed on as its number.
    """
    #  void Qt3DRender::QAbstractTexturePrivate::setHandleType(
    #      QAbstractTexture::HandleType type)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender23QAbstractTexturePrivate13setHandleTypeENS_1'
        '6QAbstractTexture10HandleTypeE',
        type.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QAbstractTexturePrivate::QAbstractTexturePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html
    """
    #  Qt3DRender::QAbstractTexturePrivate::QAbstractTexturePrivate()
    self._noteCreation(QAbstractTexturePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QAbstractTexturePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Calls Qt's 'QAbstractTexture
    *Qt3DRender::QAbstractTexturePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstracttextureprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QAbstractTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractTexture *Qt3DRender::QAbstractTexturePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender23QAbstractTexturePrivate6q_funcEv',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @staticmethod
  def setDataFunctor(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::QAbstractTexturePrivate::setDataFunctor(const
    QTextureGeneratorPtr &generator)': names
    'Qt3DRender::QTextureGeneratorPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.QAbstractTexturePrivate.setDataFunctor' has no cute "
        "function yet. Qt's 'void "
        "Qt3DRender::QAbstractTexturePrivate::setDataFunctor(const "
        "QTextureGeneratorPtr &generator)': names "
        "'Qt3DRender::QTextureGeneratorPtr', which has no cute class yet.")
