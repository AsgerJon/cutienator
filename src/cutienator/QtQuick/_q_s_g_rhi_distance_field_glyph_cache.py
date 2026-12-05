"""
QSGRhiDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhidistancefieldglyphcache_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGRhiDistanceFieldGlyphCache to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QSGDistanceFieldGlyphCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from ..QtGui import QDistanceField, QRawFont, QRhiResourceUpdateBatch
  from . import QSGDefaultRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDistanceField = WAIT['QDistanceField']
  QRawFont = WAIT['QRawFont']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSGDefaultRenderContext = WAIT['QSGDefaultRenderContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiDistanceFieldGlyphCache(QSGDistanceFieldGlyphCache):
  """
  The cute side of Qt's QSGRhiDistanceFieldGlyphCache: a plain Python object
  standing in front of one C++ QSGRhiDistanceFieldGlyphCache.

  It is built on the cute 'QSGDistanceFieldGlyphCache', as Qt's
  QSGRhiDistanceFieldGlyphCache is built on Qt's QSGDistanceFieldGlyphCache,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiDistanceFieldGlyphCache that has a ritual and
  that Python can call so far, 17 names in all: 'requestGlyphs',
  'storeGlyphs', 'referenceGlyphs', 'releaseGlyphs',
  'useTextureResizeWorkaround', 'createFullSizeTextures', 'isActive',
  'maxTextureSize', 'setMaxTextureCount', 'maxTextureCount',
  'commitResourceUpdates', 'eightBitFormatIsAlphaSwizzled',
  'screenSpaceDerivativesSupported', 'loadPregeneratedCache',
  'createTexture', 'resizeTexture', 'textureInfo'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGRhiDistanceFieldGlyphCache that Python can read are attributes, 9 in
  all: 'm_rc', 'm_rhi', 'm_maxTextureSize', 'm_maxTextureCount',
  'm_areaAllocator', 'm_textures', 'm_unusedGlyphs', 'm_referencedGlyphs',
  'm_pendingDispose'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRhiDistanceFieldGlyphCache::~QSGRhiDistanceFieldGlyphCache()':
    the destructor: Python never removes a C++ QSGRhiDistanceFieldGlyphCache.

  What to expect
  --------------

  - The C++ QSGRhiDistanceFieldGlyphCache is created at the first use, not by
    'QSGRhiDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiDistanceFieldGlyphCache.
  """

  #  The classes Qt writes inside QSGRhiDistanceFieldGlyphCache, each a class
  #  in here as in C++.

  class TextureInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGRhiDistanceFieldGlyphCache::TextureInfo: a plain
    Python object standing in front of one C++
    QSGRhiDistanceFieldGlyphCache::TextureInfo.

    C++ hands a QSGRhiDistanceFieldGlyphCache::TextureInfo around as a copy,
    so every C++ QSGRhiDistanceFieldGlyphCache::TextureInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGRhiDistanceFieldGlyphCache::TextureInfo yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSGRhiDistanceFieldGlyphCache::TextureInfo that Python can read are
    attributes, 5 in all: 'texture', 'size', 'allocatedArea', 'image',
    'padding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGRhiDistanceFieldGlyphCache::TextureInfo::~TextureInfo()': the
      destructor: Python removes its C++
      QSGRhiDistanceFieldGlyphCache::TextureInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGRhiDistanceFieldGlyphCache::TextureInfo is created at the
      first use, not by 'QSGRhiDistanceFieldGlyphCache::TextureInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGRhiDistanceFieldGlyphCache::TextureInfo back
      gives a copy the ritual made for Python, in a new cute
      QSGRhiDistanceFieldGlyphCache::TextureInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRect = WAIT['QRect']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGRhiDistanceFieldGlyphCache::TextureInfo'

    #  What C++ makes a QSGRhiDistanceFieldGlyphCache::TextureInfo of,
    #  unasked, where a QSGRhiDistanceFieldGlyphCache::TextureInfo is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QSGRhiDistanceFieldGlyphCache::TextureInfo is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QRect',)

    #  Qt's '~QSGRhiDistanceFieldGlyphCache::TextureInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGRhiDistanceFieldGlyphCache::TextureInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache11TextureInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGRhiDistanceFieldGlyphCache::TextureInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    texture = Field()
    size = Field()
    allocatedArea = Field()
    image = Field()
    padding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.GET
    def _getTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture'.
      """
      #  reads the data member QRhiTexture *
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture
      address = self.uglySide.call(
          'ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo7texture',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSGRhiDistanceFieldGlyphCache::TextureInfo::size' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGRhiDistanceFieldGlyphCache::TextureInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::size
      address = self.uglySide.call(
          'ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo4size',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @allocatedArea.GET
    def _getAllocatedArea(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSGRhiDistanceFieldGlyphCache::TextureInfo. It keeps
      this object alive while it is held.
      """
      #  reads the data member QRect
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
      address = self.uglySide.call(
          'ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo13allocat'
          'edArea',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @image.GET
    def _getImage(self) -> QDistanceField:
      """
      Reads Qt's data member 'QDistanceField
      QSGRhiDistanceFieldGlyphCache::TextureInfo::image' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGRhiDistanceFieldGlyphCache::TextureInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QDistanceField
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::image
      address = self.uglySide.call(
          'ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo5image',
      )
      from ..QtGui import QDistanceField
      return QDistanceField._cuteInside(address, self)

    @padding.GET
    def _getPadding(self) -> int:
      """
      Reads Qt's data member 'int
      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding'.
      """
      #  reads the data member int
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding
      return self.uglySide.call(
          'ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo7padding',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.SET
    def _setTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('texture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture
      self.uglySide.call(
          'ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo7texture',
          self._addressOf(value),
      )

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSGRhiDistanceFieldGlyphCache::TextureInfo::size'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::size
      self.uglySide.call(
          'ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo4size',
          self._valueOf(value),
      )

    @allocatedArea.SET
    def _setAllocatedArea(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('allocatedArea', value, QRect)
      #  writes the data member QRect
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
      self.uglySide.call(
          'ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo13allocat'
          'edArea',
          self._valueOf(value),
      )

    @image.SET
    def _setImage(self, value: QDistanceField) -> None:
      """
      Writes Qt's data member 'QDistanceField
      QSGRhiDistanceFieldGlyphCache::TextureInfo::image'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QDistanceField
      if not isinstance(value, QDistanceField):
        raise TypeException('image', value, QDistanceField)
      #  writes the data member QDistanceField
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::image
      self.uglySide.call(
          'ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo5image',
          self._valueOf(value),
      )

    @padding.SET
    def _setPadding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('padding', value, int)
      #  writes the data member int
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding
      self.uglySide.call(
          'ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo7padding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureInfo:
      """
      Gives a new QSGRhiDistanceFieldGlyphCache::TextureInfo made by Qt's
      copy constructor: a C++ QSGRhiDistanceFieldGlyphCache::TextureInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGRhiDistanceFieldGlyphCache.TextureInfo(self)

    def __deepcopy__(self, memo: dict) -> TextureInfo:
      """As '__copy__': C++ copies a QSGRhiDistanceFieldGlyphCache::TextureInfo whole."""
      return QSGRhiDistanceFieldGlyphCache.TextureInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QRect)
    def __init__(self, preallocRect: Optional[QRect] = None) -> None:
      """
      Notes what was given, for Qt's
      'QSGRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
      &preallocRect)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache-textureinfo.html

      Parameters
      ----------

      preallocRect : Optional[QRect]
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own. May be left out, as in Qt: a new 'QRect()' is then passed on.
      """
      #  QSGRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
      #      &preallocRect)
      if preallocRect is None:
        from ..QtCore import QRect
        preallocRect = QRect()
      self._noteCreation(
          QSGRhiDistanceFieldGlyphCache.TextureInfo,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN29QSGRhiDistanceFieldGlyphCache11TextureInfoC1ERK5Q'
              'Rect',
              self._valueOf(preallocRect),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGRhiDistanceFieldGlyphCache.TextureInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const
      QSGRhiDistanceFieldGlyphCache::TextureInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache-textureinfo.html

      Parameters
      ----------

      other : QSGRhiDistanceFieldGlyphCache.TextureInfo
        Passed on as a value: Qt reads the C++
        QSGRhiDistanceFieldGlyphCache::TextureInfo, which stays Python's own.
      """
      #  QSGRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const
      #      QSGRhiDistanceFieldGlyphCache::TextureInfo &other)
      self._noteCreation(
          QSGRhiDistanceFieldGlyphCache.TextureInfo,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN29QSGRhiDistanceFieldGlyphCache11TextureInfoC1ERKS0'
              '_',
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

  #  Qt's 'QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>': the list of
  #  QSGRhiDistanceFieldGlyphCache::TextureInfo, which 'QList[TextureInfo]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSGRhiDistanceFieldGlyphCache::TextureInfo.
  QList.createSpecialization(
      TextureInfo, 'value',
      make='ritual_list_make_QSGRhiDistanceFieldGlyphCache__TextureInfo',
      add='ritual_list_add_QSGRhiDistanceFieldGlyphCache__TextureInfo',
      size='ritual_list_size_QSGRhiDistanceFieldGlyphCache__TextureInfo',
      at='ritual_list_at_QSGRhiDistanceFieldGlyphCache__TextureInfo',
      drop='ritual_list_drop_QSGRhiDistanceFieldGlyphCache__TextureInfo',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiDistanceFieldGlyphCache'

  #  A C++ QSGRhiDistanceFieldGlyphCache Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiDistanceFieldGlyphCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiDistanceFieldGlyphCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_rhi = Field()
  m_maxTextureSize = Field()
  m_maxTextureCount = Field()
  m_areaAllocator = Field()
  m_textures = Field()
  m_unusedGlyphs = Field()
  m_referencedGlyphs = Field()
  m_pendingDispose = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiDistanceFieldGlyphCache::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGRhiDistanceFieldGlyphCache::m_rc
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache4m_rc',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_maxTextureSize.GET
  def _getM_maxTextureSize(self) -> int:
    """
    Reads Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureSize'.
    """
    #  reads the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
    return self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize',
    )

  @m_maxTextureCount.GET
  def _getM_maxTextureCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureCount'.
    """
    #  reads the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
    return self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount',
    )

  @m_areaAllocator.GET
  def _getM_areaAllocator(self) -> Optional[QSGAreaAllocator]:
    """
    Reads Qt's data member 'QSGAreaAllocator *
    QSGRhiDistanceFieldGlyphCache::m_areaAllocator'.
    """
    #  reads the data member QSGAreaAllocator *
    #      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator',
    )
    from . import QSGAreaAllocator
    return QSGAreaAllocator._cuteAt(address)

  @m_textures.GET
  def _getM_textures(self) -> QList[TextureInfo]:
    """
    Reads Qt's data member 'QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>
    QSGRhiDistanceFieldGlyphCache::m_textures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<TextureInfo>
    #      QSGRhiDistanceFieldGlyphCache::m_textures
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache10m_textures',
    )
    return QList[QSGRhiDistanceFieldGlyphCache.TextureInfo]._cuteInside(address, self)

  @m_unusedGlyphs.GET
  def _getM_unusedGlyphs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<glyph_t>
    #      QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache14m_unusedGlyphs',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_referencedGlyphs.GET
  def _getM_referencedGlyphs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGRhiDistanceFieldGlyphCache. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSet<glyph_t>
    #      QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache18m_referencedGlyphs',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_pendingDispose.GET
  def _getM_pendingDispose(self) -> QSet[QRhiTexture]:
    """
    Reads Qt's data member 'QSet<QRhiTexture *>
    QSGRhiDistanceFieldGlyphCache::m_pendingDispose' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<QRhiTexture *>
    #      QSGRhiDistanceFieldGlyphCache::m_pendingDispose
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache16m_pendingDispose',
    )
    from ..QtGui import QRhiTexture
    return QSet[QRhiTexture]._cuteInside(address, self)

  def useTextureResizeWorkaround(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache26useTextureResizeWorkaro'
        'undEv',
    )

  def createFullSizeTextures(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiDistanceFieldGlyphCache::createFullSizeTextures()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::createFullSizeTextures() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache22createFullSizeTexturesE'
        'v',
    )

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiDistanceFieldGlyphCache::isActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#isActive
    """
    #  bool QSGRhiDistanceFieldGlyphCache::isActive() const
    ritual = 'ritual_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv'
    return self.uglySide.call(ritual)

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QSGRhiDistanceFieldGlyphCache::maxTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#maxTextureSize
    """
    #  int QSGRhiDistanceFieldGlyphCache::maxTextureSize() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache14maxTextureSizeEv',
    )

  def maxTextureCount(self) -> int:
    """
    Calls Qt's 'int QSGRhiDistanceFieldGlyphCache::maxTextureCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#maxTextureCount
    """
    #  int QSGRhiDistanceFieldGlyphCache::maxTextureCount() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache15maxTextureCountEv',
    )

  def eightBitFormatIsAlphaSwizzled(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled()
    #      const
    ritual = (
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsAlphaSw'
        'izzledEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsA'
          'lphaSwizzledEv')
    return self.uglySide.call(ritual)

  def screenSpaceDerivativesSupported(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
    #      const
    ritual = (
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDerivativesS'
        'upportedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDeriva'
          'tivesSupportedEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiDistanceFieldGlyphCache::m_rc'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiDistanceFieldGlyphCache::m_rc
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache4m_rc',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache5m_rhi',
        self._addressOf(value),
    )

  @m_maxTextureSize.SET
  def _setM_maxTextureSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureSize', value, int)
    #  writes the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize',
        value,
    )

  @m_maxTextureCount.SET
  def _setM_maxTextureCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureCount', value, int)
    #  writes the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount',
        value,
    )

  @m_areaAllocator.SET
  def _setM_areaAllocator(self, value: QSGAreaAllocator) -> None:
    """
    Writes Qt's data member 'QSGAreaAllocator *
    QSGRhiDistanceFieldGlyphCache::m_areaAllocator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGAreaAllocator
    if not isinstance(value, (QSGAreaAllocator, NoneType)):
      raise TypeException(
          'm_areaAllocator', value, QSGAreaAllocator, NoneType)
    #  writes the data member QSGAreaAllocator *
    #      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator',
        self._addressOf(value),
    )

  @m_textures.SET
  def _setM_textures(self, value: QList[TextureInfo]) -> None:
    """
    Writes Qt's data member
    'QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>
    QSGRhiDistanceFieldGlyphCache::m_textures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGRhiDistanceFieldGlyphCache.TextureInfo](value)
    if not isinstance(value, QList[QSGRhiDistanceFieldGlyphCache.TextureInfo]):
      raise TypeException(
          'm_textures', value, QList[QSGRhiDistanceFieldGlyphCache.TextureInfo])
    #  writes the data member QList<TextureInfo>
    #      QSGRhiDistanceFieldGlyphCache::m_textures
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache10m_textures',
        self._valueOf(value),
    )

  @m_unusedGlyphs.SET
  def _setM_unusedGlyphs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_unusedGlyphs', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache14m_unusedGlyphs',
        self._valueOf(value),
    )

  @m_referencedGlyphs.SET
  def _setM_referencedGlyphs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_referencedGlyphs', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache18m_referencedGlyphs',
        self._valueOf(value),
    )

  @m_pendingDispose.SET
  def _setM_pendingDispose(self, value: QSet[QRhiTexture]) -> None:
    """
    Writes Qt's data member 'QSet<QRhiTexture *>
    QSGRhiDistanceFieldGlyphCache::m_pendingDispose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiTexture](value)
    if not isinstance(value, QSet[QRhiTexture]):
      raise TypeException('m_pendingDispose', value, QSet[QRhiTexture])
    #  writes the data member QSet<QRhiTexture *>
    #      QSGRhiDistanceFieldGlyphCache::m_pendingDispose
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache16m_pendingDispose',
        self._valueOf(value),
    )

  @overload(int)
  def setMaxTextureCount(self, max: int) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::setMaxTextureCount(int
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    max : int
      Passed on as it is.
    """
    #  void QSGRhiDistanceFieldGlyphCache::setMaxTextureCount(int max)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache18setMaxTextureCountEi',
        max,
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

  @overload(QSGDefaultRenderContext, QRawFont, int)
  @overload(NoneType, QRawFont, int)
  def __init__(
      self,
      rc: Optional[QSGDefaultRenderContext],
      font: QRawFont,
      renderTypeQuality: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache(
    QSGDefaultRenderContext *rc, const QRawFont &font, int
    renderTypeQuality)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    rc : Optional[QSGDefaultRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    renderTypeQuality : int
      Passed on as it is.
    """
    #  QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache(
    #      QSGDefaultRenderContext *rc, const QRawFont &font, int
    #      renderTypeQuality)
    self._noteCreation(
        QSGRhiDistanceFieldGlyphCache, lambda: Rituals.callFrom(
            'QtQuick',
            'ritual_ZN29QSGRhiDistanceFieldGlyphCacheC1EP23QSGDefaultRender'
            'ContextRK8QRawFonti',
            self._addressOf(rc), self._valueOf(font), renderTypeQuality,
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

  @overload(QSet['quint32'])
  def requestGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const
    QSet<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#requestGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
    #      &glyphs)
    ritual = (
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGRhiDistanceFieldGlyphCache13requestGlyphsERK4Q'
          'SetIjE')
    self.uglySide.call(ritual, self._valueOf(glyphs))

  @overload(QList[QDistanceField])
  def storeGlyphs(self, glyphs: QList[QDistanceField]) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
    QList<QDistanceField> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#storeGlyphs

    Parameters
    ----------

    glyphs : QList[QDistanceField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
    #      QList<QDistanceField> &glyphs)
    ritual = (
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache11storeGlyphsERK5QListI14Q'
        'DistanceFieldE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGRhiDistanceFieldGlyphCache11storeGlyphsERK5QLi'
          'stI14QDistanceFieldE')
    self.uglySide.call(ritual, self._valueOf(glyphs))

  @overload(QSet['quint32'])
  def referenceGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const
    QSet<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#referenceGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const
    #      QSet<glyph_t> &glyphs)
    ritual = (
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache15referenceGlyphsERK4QSetI'
        'jE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGRhiDistanceFieldGlyphCache15referenceGlyphsERK'
          '4QSetIjE')
    self.uglySide.call(ritual, self._valueOf(glyphs))

  @overload(QSet['quint32'])
  def releaseGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const
    QSet<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#releaseGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
    #      &glyphs)
    ritual = (
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QSGRhiDistanceFieldGlyphCache13releaseGlyphsERK4Q'
          'SetIjE')
    self.uglySide.call(ritual, self._valueOf(glyphs))

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdates(
      self,
      mergeInto: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::commitResourceUpdates(
    QRhiResourceUpdateBatch *mergeInto)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    mergeInto : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiDistanceFieldGlyphCache::commitResourceUpdates(
    #      QRhiResourceUpdateBatch *mergeInto)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache21commitResourceUpdatesEP2'
        '3QRhiResourceUpdateBatch',
        self._addressOf(mergeInto),
    )

  @overload(QRawFont)
  def loadPregeneratedCache(self, font: QRawFont) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::loadPregeneratedCache(const QRawFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  bool QSGRhiDistanceFieldGlyphCache::loadPregeneratedCache(const
    #      QRawFont &font)
    return self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache21loadPregeneratedCacheERK'
        '8QRawFont',
        self._valueOf(font),
    )

  @overload(TextureInfo, int, int)
  @overload(NoneType, int, int)
  def createTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#createTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    #      *texInfo, int width, int height)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache13createTextureEPNS_11Text'
        'ureInfoEii',
        self._addressOf(texInfo), width, height,
    )

  @overload(TextureInfo, int, int, object)
  @overload(NoneType, int, int, object)
  def createTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#createTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    #      *texInfo, int width, int height, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache13createTextureEPNS_11Text'
        'ureInfoEiiPKv',
        self._addressOf(texInfo), width, height, pixels[0],
    )

  @overload(TextureInfo, int, int)
  @overload(NoneType, int, int)
  def resizeTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo
    *texInfo, int width, int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#resizeTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo
    #      *texInfo, int width, int height)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache13resizeTextureEPNS_11Text'
        'ureInfoEii',
        self._addressOf(texInfo), width, height,
    )

  @overload(int)
  def textureInfo(self, index: int) -> Optional[TextureInfo]:
    """
    Calls Qt's 'TextureInfo *QSGRhiDistanceFieldGlyphCache::textureInfo(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#textureInfo

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[TextureInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TextureInfo *QSGRhiDistanceFieldGlyphCache::textureInfo(int index)
    address = self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache11textureInfoEi', index,
    )
    return QSGRhiDistanceFieldGlyphCache.TextureInfo._cuteAt(address)
