"""
QSGDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGDistanceFieldGlyphCache to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtGui import QDistanceField, QRawFont, QRhiTexture
  from . import QSGDistanceFieldGlyphConsumer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDistanceField = WAIT['QDistanceField']
  QRawFont = WAIT['QRawFont']
  QRhiTexture = WAIT['QRhiTexture']
  QSGDistanceFieldGlyphConsumer = WAIT['QSGDistanceFieldGlyphConsumer']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDistanceFieldGlyphCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGDistanceFieldGlyphCache: a plain Python object
  standing in front of one C++ QSGDistanceFieldGlyphCache.

  What exists
  -----------

  Every function of Qt's QSGDistanceFieldGlyphCache that has a ritual and
  that Python can call so far, 31 names in all: 'referenceFont', 'fontScale',
  'distanceFieldRadius', 'glyphCount', 'doubleGlyphResolution',
  'renderTypeQuality', 'glyphMetrics', 'glyphTexCoord', 'glyphTexture',
  'populate', 'release', 'update', 'registerGlyphNode',
  'unregisterGlyphNode', 'processPendingGlyphs',
  'eightBitFormatIsAlphaSwizzled', 'screenSpaceDerivativesSupported',
  'isActive', 'requestGlyphs', 'storeGlyphs', 'referenceGlyphs',
  'releaseGlyphs', 'setGlyphsPosition', 'setGlyphsTexture',
  'markGlyphsToRender', 'removeGlyph', 'updateRhiTexture', 'containsGlyph',
  'glyphData', 'emptyData', 'baseFontSize'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSGDistanceFieldGlyphCache
  that Python can read are attributes, 6 in all: 'm_doubleGlyphResolution',
  'm_renderTypeQuality', 'm_referenceFont', 'm_glyphCount', 'm_textures',
  'm_populatingGlyphs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDistanceFieldGlyphCache::~QSGDistanceFieldGlyphCache()': the
    destructor: Python never removes a C++ QSGDistanceFieldGlyphCache.

  What to expect
  --------------

  - The C++ QSGDistanceFieldGlyphCache is created at the first use, not by
    'QSGDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDistanceFieldGlyphCache.
  """

  #  The classes Qt writes inside QSGDistanceFieldGlyphCache, each a class in
  #  here as in C++.

  class GlyphData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphCache::GlyphData: a plain
    Python object standing in front of one C++
    QSGDistanceFieldGlyphCache::GlyphData.

    C++ hands a QSGDistanceFieldGlyphCache::GlyphData around as a copy, so
    every C++ QSGDistanceFieldGlyphCache::GlyphData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGDistanceFieldGlyphCache::GlyphData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDistanceFieldGlyphCache::GlyphData that Python can read are
    attributes, 3 in all: 'boundingRect', 'path', 'ref'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphCache::GlyphData::~GlyphData()': the
      destructor: Python removes its C++
      QSGDistanceFieldGlyphCache::GlyphData by it, and has no other use for
      it.
    - Qt's 'reads the data member Texture *
      QSGDistanceFieldGlyphCache::GlyphData::texture': gives
      'QSGDistanceFieldGlyphCache::Texture', which stands beside this class
      inside 'QSGDistanceFieldGlyphCache' and cannot be named from here.
    - Qt's 'reads the data member TexCoord
      QSGDistanceFieldGlyphCache::GlyphData::texCoord': names
      'QSGDistanceFieldGlyphCache::TexCoord', which stands beside this class
      inside 'QSGDistanceFieldGlyphCache' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphCache::GlyphData is created at the first
      use, not by 'QSGDistanceFieldGlyphCache::GlyphData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphCache::GlyphData back gives a
      copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphCache::GlyphData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphCache::GlyphData'

    #  Qt's '~QSGDistanceFieldGlyphCache::GlyphData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSGDistanceFieldGlyphCache::GlyphData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN26QSGDistanceFieldGlyphCache9GlyphDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphCache::GlyphData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    boundingRect = Field()
    path = Field()
    ref = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @boundingRect.GET
    def _getBoundingRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QSGDistanceFieldGlyphCache::GlyphData::boundingRect' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGDistanceFieldGlyphCache::GlyphData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF
      #      QSGDistanceFieldGlyphCache::GlyphData::boundingRect
      address = self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache9GlyphData12boundingRect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @path.GET
    def _getPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QSGDistanceFieldGlyphCache::GlyphData::path' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGDistanceFieldGlyphCache::GlyphData. It keeps this object alive while
      it is held.
      """
      #  reads the data member QPainterPath
      #      QSGDistanceFieldGlyphCache::GlyphData::path
      address = self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache9GlyphData4path',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSGDistanceFieldGlyphCache::GlyphData::ref'.
      """
      #  reads the data member quint32
      #      QSGDistanceFieldGlyphCache::GlyphData::ref
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache9GlyphData3ref',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @boundingRect.SET
    def _setBoundingRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QSGDistanceFieldGlyphCache::GlyphData::boundingRect'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('boundingRect', value, QRectF)
      #  writes the data member QRectF
      #      QSGDistanceFieldGlyphCache::GlyphData::boundingRect
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache9GlyphData12boundingRect',
          self._valueOf(value),
      )

    @path.SET
    def _setPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QSGDistanceFieldGlyphCache::GlyphData::path'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('path', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QSGDistanceFieldGlyphCache::GlyphData::path
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache9GlyphData4path',
          self._valueOf(value),
      )

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSGDistanceFieldGlyphCache::GlyphData::ref'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member quint32
      #      QSGDistanceFieldGlyphCache::GlyphData::ref
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache9GlyphData3ref', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphData:
      """
      Gives a new QSGDistanceFieldGlyphCache::GlyphData made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphCache::GlyphData of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphCache.GlyphData(self)

    def __deepcopy__(self, memo: dict) -> GlyphData:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphCache::GlyphData whole."""
      return QSGDistanceFieldGlyphCache.GlyphData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::GlyphData::GlyphData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-glyphdata.html
      """
      #  QSGDistanceFieldGlyphCache::GlyphData::GlyphData()
      self._noteCreation(
          QSGDistanceFieldGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache9GlyphDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDistanceFieldGlyphCache.GlyphData) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::GlyphData::GlyphData(const
      QSGDistanceFieldGlyphCache::GlyphData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-glyphdata.html

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.GlyphData
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::GlyphData, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphCache::GlyphData::GlyphData(const
      #      QSGDistanceFieldGlyphCache::GlyphData &other)
      self._noteCreation(
          QSGDistanceFieldGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache9GlyphDataC1ERKS0_',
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

  class GlyphPosition(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphCache::GlyphPosition: a plain
    Python object standing in front of one C++
    QSGDistanceFieldGlyphCache::GlyphPosition.

    C++ hands a QSGDistanceFieldGlyphCache::GlyphPosition around as a copy,
    so every C++ QSGDistanceFieldGlyphCache::GlyphPosition behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGDistanceFieldGlyphCache::GlyphPosition yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDistanceFieldGlyphCache::GlyphPosition that Python can read are
    attributes, 2 in all: 'glyph', 'position'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphCache::GlyphPosition::~GlyphPosition()': the
      destructor: Python removes its C++
      QSGDistanceFieldGlyphCache::GlyphPosition by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphCache::GlyphPosition is created at the
      first use, not by 'QSGDistanceFieldGlyphCache::GlyphPosition(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphCache::GlyphPosition back
      gives a copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphCache::GlyphPosition.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphCache::GlyphPosition'

    #  Qt's '~QSGDistanceFieldGlyphCache::GlyphPosition()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGDistanceFieldGlyphCache::GlyphPosition behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN26QSGDistanceFieldGlyphCache13GlyphPositionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphCache::GlyphPosition,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    glyph = Field()
    position = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyph.GET
    def _getGlyph(self) -> int:
      """
      Reads Qt's data member 'glyph_t
      QSGDistanceFieldGlyphCache::GlyphPosition::glyph'.
      """
      #  reads the data member glyph_t
      #      QSGDistanceFieldGlyphCache::GlyphPosition::glyph
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache13GlyphPosition5glyph',
      )

    @position.GET
    def _getPosition(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QSGDistanceFieldGlyphCache::GlyphPosition::position' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGDistanceFieldGlyphCache::GlyphPosition. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QSGDistanceFieldGlyphCache::GlyphPosition::position
      address = self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache13GlyphPosition8position',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyph.SET
    def _setGlyph(self, value: int) -> None:
      """
      Writes Qt's data member 'glyph_t
      QSGDistanceFieldGlyphCache::GlyphPosition::glyph'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('glyph', value, int)
      #  writes the data member glyph_t
      #      QSGDistanceFieldGlyphCache::GlyphPosition::glyph
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache13GlyphPosition5glyph',
          value,
      )

    @position.SET
    def _setPosition(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QSGDistanceFieldGlyphCache::GlyphPosition::position'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('position', value, QPointF)
      #  writes the data member QPointF
      #      QSGDistanceFieldGlyphCache::GlyphPosition::position
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache13GlyphPosition8position',
          self._valueOf(value, 'QPointF'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphPosition:
      """
      Gives a new QSGDistanceFieldGlyphCache::GlyphPosition made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphCache::GlyphPosition of its
      own, which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphCache.GlyphPosition(self)

    def __deepcopy__(self, memo: dict) -> GlyphPosition:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphCache::GlyphPosition whole."""
      return QSGDistanceFieldGlyphCache.GlyphPosition(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-glyphposition.html
      """
      #  QSGDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()
      self._noteCreation(
          QSGDistanceFieldGlyphCache.GlyphPosition, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache13GlyphPositionC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGDistanceFieldGlyphCache.GlyphPosition,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::GlyphPosition::GlyphPosition(const
      QSGDistanceFieldGlyphCache::GlyphPosition &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-glyphposition.html

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.GlyphPosition
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::GlyphPosition, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphCache::GlyphPosition::GlyphPosition(const
      #      QSGDistanceFieldGlyphCache::GlyphPosition &other)
      self._noteCreation(
          QSGDistanceFieldGlyphCache.GlyphPosition, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache13GlyphPositionC1ERKS0_',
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

  #  Qt's 'QList<QSGDistanceFieldGlyphCache::GlyphPosition>': the list of
  #  QSGDistanceFieldGlyphCache::GlyphPosition, which 'QList[GlyphPosition]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSGDistanceFieldGlyphCache::GlyphPosition.
  QList.createSpecialization(
      GlyphPosition, 'value',
      make='ritual_list_make_QSGDistanceFieldGlyphCache__GlyphPosition',
      add='ritual_list_add_QSGDistanceFieldGlyphCache__GlyphPosition',
      size='ritual_list_size_QSGDistanceFieldGlyphCache__GlyphPosition',
      at='ritual_list_at_QSGDistanceFieldGlyphCache__GlyphPosition',
      drop='ritual_list_drop_QSGDistanceFieldGlyphCache__GlyphPosition',
  )

  class Metrics(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphCache::Metrics: a plain Python
    object standing in front of one C++ QSGDistanceFieldGlyphCache::Metrics.

    C++ hands a QSGDistanceFieldGlyphCache::Metrics around as a copy, so
    every C++ QSGDistanceFieldGlyphCache::Metrics behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGDistanceFieldGlyphCache::Metrics that has a
    ritual and that Python can call so far, 1 name in all: 'isNull'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDistanceFieldGlyphCache::Metrics that Python can read are attributes,
    4 in all: 'width', 'height', 'baselineX', 'baselineY'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphCache::Metrics::~Metrics()': the destructor:
      Python removes its C++ QSGDistanceFieldGlyphCache::Metrics by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphCache::Metrics is created at the first
      use, not by 'QSGDistanceFieldGlyphCache::Metrics(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphCache::Metrics back gives a
      copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphCache::Metrics.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphCache::Metrics'

    #  Qt's '~QSGDistanceFieldGlyphCache::Metrics()'. Naming it makes this a
    #  value class: Python owns every C++ QSGDistanceFieldGlyphCache::Metrics
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN26QSGDistanceFieldGlyphCache7MetricsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphCache::Metrics, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    width = Field()
    height = Field()
    baselineX = Field()
    baselineY = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @width.GET
    def _getWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::width'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::width
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Metrics5width',
      )

    @height.GET
    def _getHeight(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::height'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::height
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Metrics6height',
      )

    @baselineX.GET
    def _getBaselineX(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::baselineX'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::baselineX
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Metrics9baselineX',
      )

    @baselineY.GET
    def _getBaselineY(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::baselineY'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::baselineY
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Metrics9baselineY',
      )

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QSGDistanceFieldGlyphCache::Metrics::isNull() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-metrics.html#isNull
      """
      #  bool QSGDistanceFieldGlyphCache::Metrics::isNull() const
      return self.uglySide.call(
          'ritual_ZNK26QSGDistanceFieldGlyphCache7Metrics6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @width.SET
    def _setWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::width'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('width', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::width
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Metrics5width', value,
      )

    @height.SET
    def _setHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::height'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('height', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::height
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Metrics6height', value,
      )

    @baselineX.SET
    def _setBaselineX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::baselineX'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('baselineX', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::baselineX
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Metrics9baselineX', value,
      )

    @baselineY.SET
    def _setBaselineY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::Metrics::baselineY'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('baselineY', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::Metrics::baselineY
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Metrics9baselineY', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Metrics:
      """
      Gives a new QSGDistanceFieldGlyphCache::Metrics made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphCache::Metrics of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphCache.Metrics(self)

    def __deepcopy__(self, memo: dict) -> Metrics:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphCache::Metrics whole."""
      return QSGDistanceFieldGlyphCache.Metrics(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::Metrics::Metrics()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-metrics.html#Metrics
      """
      #  QSGDistanceFieldGlyphCache::Metrics::Metrics()
      self._noteCreation(
          QSGDistanceFieldGlyphCache.Metrics, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN26QSGDistanceFieldGlyphCache7MetricsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDistanceFieldGlyphCache.Metrics) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::Metrics::Metrics(const
      QSGDistanceFieldGlyphCache::Metrics &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-metrics.html#Metrics

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.Metrics
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::Metrics, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphCache::Metrics::Metrics(const
      #      QSGDistanceFieldGlyphCache::Metrics &other)
      self._noteCreation(
          QSGDistanceFieldGlyphCache.Metrics, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache7MetricsC1ERKS0_',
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

  class TexCoord(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphCache::TexCoord: a plain
    Python object standing in front of one C++
    QSGDistanceFieldGlyphCache::TexCoord.

    C++ hands a QSGDistanceFieldGlyphCache::TexCoord around as a copy, so
    every C++ QSGDistanceFieldGlyphCache::TexCoord behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGDistanceFieldGlyphCache::TexCoord that has a
    ritual and that Python can call so far, 2 names in all: 'isNull',
    'isValid'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QSGDistanceFieldGlyphCache::TexCoord that Python can
    read are attributes, 6 in all: 'x', 'y', 'width', 'height', 'xMargin',
    'yMargin'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphCache::TexCoord::~TexCoord()': the
      destructor: Python removes its C++ QSGDistanceFieldGlyphCache::TexCoord
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphCache::TexCoord is created at the first
      use, not by 'QSGDistanceFieldGlyphCache::TexCoord(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphCache::TexCoord back gives a
      copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphCache::TexCoord.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphCache::TexCoord'

    #  Qt's '~QSGDistanceFieldGlyphCache::TexCoord()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSGDistanceFieldGlyphCache::TexCoord behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphCache::TexCoord, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    x = Field()
    y = Field()
    width = Field()
    height = Field()
    xMargin = Field()
    yMargin = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qreal QSGDistanceFieldGlyphCache::TexCoord::x'.
      """
      #  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::x
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal QSGDistanceFieldGlyphCache::TexCoord::y'.
      """
      #  reads the data member qreal QSGDistanceFieldGlyphCache::TexCoord::y
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord1y',
      )

    @width.GET
    def _getWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::width'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::width
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord5width',
      )

    @height.GET
    def _getHeight(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::height'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::height
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord6height',
      )

    @xMargin.GET
    def _getXMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::xMargin'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::xMargin
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord7xMargin',
      )

    @yMargin.GET
    def _getYMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::yMargin'.
      """
      #  reads the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::yMargin
      return self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache8TexCoord7yMargin',
      )

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QSGDistanceFieldGlyphCache::TexCoord::isNull() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texcoord.html#isNull
      """
      #  bool QSGDistanceFieldGlyphCache::TexCoord::isNull() const
      return self.uglySide.call(
          'ritual_ZNK26QSGDistanceFieldGlyphCache8TexCoord6isNullEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QSGDistanceFieldGlyphCache::TexCoord::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texcoord.html#isValid
      """
      #  bool QSGDistanceFieldGlyphCache::TexCoord::isValid() const
      return self.uglySide.call(
          'ritual_ZNK26QSGDistanceFieldGlyphCache8TexCoord7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::x'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::x
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord1x', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::y'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal QSGDistanceFieldGlyphCache::TexCoord::y
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord1y', value,
      )

    @width.SET
    def _setWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::width'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('width', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::width
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord5width', value,
      )

    @height.SET
    def _setHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::height'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('height', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::height
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord6height', value,
      )

    @xMargin.SET
    def _setXMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::xMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('xMargin', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::xMargin
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord7xMargin', value,
      )

    @yMargin.SET
    def _setYMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QSGDistanceFieldGlyphCache::TexCoord::yMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('yMargin', value, int, float)
      #  writes the data member qreal
      #      QSGDistanceFieldGlyphCache::TexCoord::yMargin
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache8TexCoord7yMargin', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TexCoord:
      """
      Gives a new QSGDistanceFieldGlyphCache::TexCoord made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphCache::TexCoord of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphCache.TexCoord(self)

    def __deepcopy__(self, memo: dict) -> TexCoord:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphCache::TexCoord whole."""
      return QSGDistanceFieldGlyphCache.TexCoord(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::TexCoord::TexCoord()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texcoord.html
      """
      #  QSGDistanceFieldGlyphCache::TexCoord::TexCoord()
      self._noteCreation(
          QSGDistanceFieldGlyphCache.TexCoord, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDistanceFieldGlyphCache.TexCoord) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::TexCoord::TexCoord(const
      QSGDistanceFieldGlyphCache::TexCoord &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texcoord.html

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.TexCoord
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::TexCoord, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphCache::TexCoord::TexCoord(const
      #      QSGDistanceFieldGlyphCache::TexCoord &other)
      self._noteCreation(
          QSGDistanceFieldGlyphCache.TexCoord, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache8TexCoordC1ERKS0_',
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

  class Texture(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphCache::Texture: a plain Python
    object standing in front of one C++ QSGDistanceFieldGlyphCache::Texture.

    C++ hands a QSGDistanceFieldGlyphCache::Texture around as a copy, so
    every C++ QSGDistanceFieldGlyphCache::Texture behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGDistanceFieldGlyphCache::Texture that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDistanceFieldGlyphCache::Texture that Python can read are attributes,
    2 in all: 'texture', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphCache::Texture::~Texture()': the destructor:
      Python removes its C++ QSGDistanceFieldGlyphCache::Texture by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphCache::Texture is created at the first
      use, not by 'QSGDistanceFieldGlyphCache::Texture(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphCache::Texture back gives a
      copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphCache::Texture.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphCache::Texture'

    #  Qt's '~QSGDistanceFieldGlyphCache::Texture()'. Naming it makes this a
    #  value class: Python owns every C++ QSGDistanceFieldGlyphCache::Texture
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN26QSGDistanceFieldGlyphCache7TextureD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphCache::Texture, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    texture = Field()
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.GET
    def _getTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QSGDistanceFieldGlyphCache::Texture::texture'.
      """
      #  reads the data member QRhiTexture *
      #      QSGDistanceFieldGlyphCache::Texture::texture
      address = self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Texture7texture',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSGDistanceFieldGlyphCache::Texture::size' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGDistanceFieldGlyphCache::Texture. It keeps this object alive while
      it is held.
      """
      #  reads the data member QSize
      #      QSGDistanceFieldGlyphCache::Texture::size
      address = self.uglySide.call(
          'ritual_get_26QSGDistanceFieldGlyphCache7Texture4size',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.SET
    def _setTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QSGDistanceFieldGlyphCache::Texture::texture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('texture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QSGDistanceFieldGlyphCache::Texture::texture
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Texture7texture',
          self._addressOf(value),
      )

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSGDistanceFieldGlyphCache::Texture::size'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize
      #      QSGDistanceFieldGlyphCache::Texture::size
      self.uglySide.call(
          'ritual_set_26QSGDistanceFieldGlyphCache7Texture4size',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Texture:
      """
      Gives a new QSGDistanceFieldGlyphCache::Texture made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphCache::Texture of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphCache.Texture(self)

    def __deepcopy__(self, memo: dict) -> Texture:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphCache::Texture whole."""
      return QSGDistanceFieldGlyphCache.Texture(self)

    @overload(THIS)
    def __eq__(self, other: QSGDistanceFieldGlyphCache.Texture) -> bool:
      """
      Calls Qt's 'bool QSGDistanceFieldGlyphCache::Texture::operator==(const
      Texture &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texture.html

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.Texture
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::Texture, which stays Python's own.
      """
      #  bool QSGDistanceFieldGlyphCache::Texture::operator==(const Texture
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK26QSGDistanceFieldGlyphCache7TextureeqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::Texture::Texture()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texture.html#Texture
      """
      #  QSGDistanceFieldGlyphCache::Texture::Texture()
      self._noteCreation(
          QSGDistanceFieldGlyphCache.Texture, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN26QSGDistanceFieldGlyphCache7TextureC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDistanceFieldGlyphCache.Texture) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphCache::Texture::Texture(const
      QSGDistanceFieldGlyphCache::Texture &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphcache-texture.html#Texture

      Parameters
      ----------

      other : QSGDistanceFieldGlyphCache.Texture
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphCache::Texture, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphCache::Texture::Texture(const
      #      QSGDistanceFieldGlyphCache::Texture &other)
      self._noteCreation(
          QSGDistanceFieldGlyphCache.Texture, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QSGDistanceFieldGlyphCache7TextureC1ERKS0_',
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

  #  Qt's 'QList<QSGDistanceFieldGlyphCache::Texture>': the list of
  #  QSGDistanceFieldGlyphCache::Texture, which 'QList[Texture]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QSGDistanceFieldGlyphCache::Texture.
  QList.createSpecialization(
      Texture, 'value',
      make='ritual_list_make_QSGDistanceFieldGlyphCache__Texture',
      add='ritual_list_add_QSGDistanceFieldGlyphCache__Texture',
      size='ritual_list_size_QSGDistanceFieldGlyphCache__Texture',
      at='ritual_list_at_QSGDistanceFieldGlyphCache__Texture',
      drop='ritual_list_drop_QSGDistanceFieldGlyphCache__Texture',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDistanceFieldGlyphCache'

  #  A C++ QSGDistanceFieldGlyphCache Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDistanceFieldGlyphCache'

  #  The functions Qt calls itself that QSGDistanceFieldGlyphCache is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'processPendingGlyphs': (
          ('_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'eightBitFormatIsAlphaSwizzled': (
          ('_ZNK26QSGDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzled'
           'Ev',
           ('bool', 'number', ''),
           ()),
      ),
      'screenSpaceDerivativesSupported': (
          ('_ZNK26QSGDistanceFieldGlyphCache31screenSpaceDerivativesSupport'
           'edEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isActive': (
          ('_ZNK26QSGDistanceFieldGlyphCache8isActiveEv',
           ('bool', 'number', ''),
           ()),
      ),
      'requestGlyphs': (
          ('_ZN26QSGDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QSet|number:quint32'),
           )),
      ),
      'storeGlyphs': (
          ('_ZN26QSGDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistan'
           'ceFieldE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtGui:QDistanceField'),
           )),
      ),
      'referenceGlyphs': (
          ('_ZN26QSGDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QSet|number:quint32'),
           )),
      ),
      'releaseGlyphs': (
          ('_ZN26QSGDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QSet|number:quint32'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDistanceFieldGlyphCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_doubleGlyphResolution = Field()
  m_renderTypeQuality = Field()
  m_referenceFont = Field()
  m_glyphCount = Field()
  m_textures = Field()
  m_populatingGlyphs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_doubleGlyphResolution.GET
  def _getM_doubleGlyphResolution(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGDistanceFieldGlyphCache::m_doubleGlyphResolution'.
    """
    #  reads the data member bool
    #      QSGDistanceFieldGlyphCache::m_doubleGlyphResolution
    return self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache23m_doubleGlyphResolution',
    )

  @m_renderTypeQuality.GET
  def _getM_renderTypeQuality(self) -> int:
    """
    Reads Qt's data member 'int
    QSGDistanceFieldGlyphCache::m_renderTypeQuality'.
    """
    #  reads the data member int
    #      QSGDistanceFieldGlyphCache::m_renderTypeQuality
    return self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache19m_renderTypeQuality',
    )

  @m_referenceFont.GET
  def _getM_referenceFont(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont
    QSGDistanceFieldGlyphCache::m_referenceFont' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGDistanceFieldGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QRawFont
    #      QSGDistanceFieldGlyphCache::m_referenceFont
    address = self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache15m_referenceFont',
    )
    from ..QtGui import QRawFont
    return QRawFont._cuteInside(address, self)

  @m_glyphCount.GET
  def _getM_glyphCount(self) -> int:
    """
    Reads Qt's data member 'int QSGDistanceFieldGlyphCache::m_glyphCount'.
    """
    #  reads the data member int QSGDistanceFieldGlyphCache::m_glyphCount
    return self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache12m_glyphCount',
    )

  @m_textures.GET
  def _getM_textures(self) -> QList[Texture]:
    """
    Reads Qt's data member 'QList<QSGDistanceFieldGlyphCache::Texture>
    QSGDistanceFieldGlyphCache::m_textures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGDistanceFieldGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Texture>
    #      QSGDistanceFieldGlyphCache::m_textures
    address = self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache10m_textures',
    )
    return QList[QSGDistanceFieldGlyphCache.Texture]._cuteInside(address, self)

  @m_populatingGlyphs.GET
  def _getM_populatingGlyphs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QSGDistanceFieldGlyphCache::m_populatingGlyphs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGDistanceFieldGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<glyph_t>
    #      QSGDistanceFieldGlyphCache::m_populatingGlyphs
    address = self.uglySide.call(
        'ritual_get_26QSGDistanceFieldGlyphCache18m_populatingGlyphs',
    )
    return QSet['quint32']._cuteInside(address, self)

  def referenceFont(self) -> QRawFont:
    """
    Calls Qt's 'const QRawFont &QSGDistanceFieldGlyphCache::referenceFont()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#referenceFont

    Returns
    -------

    QRawFont
      A new cute QRawFont around the copy Qt gave back. Python owns it.
    """
    #  const QRawFont &QSGDistanceFieldGlyphCache::referenceFont() const
    address = self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache13referenceFontEv',
    )
    from ..QtGui import QRawFont
    return QRawFont._cuteOwning(address)

  @overload(float)
  def fontScale(self, pixelSize: float) -> float:
    """
    Calls Qt's 'qreal QSGDistanceFieldGlyphCache::fontScale(qreal pixelSize)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#fontScale

    Parameters
    ----------

    pixelSize : float
      Passed on as it is.
    """
    #  qreal QSGDistanceFieldGlyphCache::fontScale(qreal pixelSize) const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache9fontScaleEd', pixelSize,
    )

  def distanceFieldRadius(self) -> float:
    """
    Calls Qt's 'qreal QSGDistanceFieldGlyphCache::distanceFieldRadius()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html
    """
    #  qreal QSGDistanceFieldGlyphCache::distanceFieldRadius() const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache19distanceFieldRadiusEv',
    )

  def glyphCount(self) -> int:
    """
    Calls Qt's 'int QSGDistanceFieldGlyphCache::glyphCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#glyphCount
    """
    #  int QSGDistanceFieldGlyphCache::glyphCount() const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache10glyphCountEv',
    )

  def doubleGlyphResolution(self) -> bool:
    """
    Calls Qt's 'bool QSGDistanceFieldGlyphCache::doubleGlyphResolution()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html
    """
    #  bool QSGDistanceFieldGlyphCache::doubleGlyphResolution() const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache21doubleGlyphResolutionEv',
    )

  def renderTypeQuality(self) -> int:
    """
    Calls Qt's 'int QSGDistanceFieldGlyphCache::renderTypeQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#renderTypeQuality
    """
    #  int QSGDistanceFieldGlyphCache::renderTypeQuality() const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache17renderTypeQualityEv',
    )

  @abstract
  def eightBitFormatIsAlphaSwizzled(self) -> bool:
    """
    Qt's 'bool QSGDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled()
    const', an abstract method: a class built on QSGDistanceFieldGlyphCache
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html
    """

  @abstract
  def screenSpaceDerivativesSupported(self) -> bool:
    """
    Qt's 'bool QSGDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
    const', an abstract method: a class built on QSGDistanceFieldGlyphCache
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html
    """

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QSGDistanceFieldGlyphCache::isActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#isActive
    """
    #  bool QSGDistanceFieldGlyphCache::isActive() const
    ritual = 'ritual_ZNK26QSGDistanceFieldGlyphCache8isActiveEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QSGDistanceFieldGlyphCache8isActiveEv'
    return self.uglySide.call(ritual)

  def baseFontSize(self) -> int:
    """
    Calls Qt's 'int QSGDistanceFieldGlyphCache::baseFontSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#baseFontSize
    """
    #  int QSGDistanceFieldGlyphCache::baseFontSize() const
    return self.uglySide.call(
        'ritual_ZNK26QSGDistanceFieldGlyphCache12baseFontSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_doubleGlyphResolution.SET
  def _setM_doubleGlyphResolution(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGDistanceFieldGlyphCache::m_doubleGlyphResolution'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_doubleGlyphResolution', value, bool)
    #  writes the data member bool
    #      QSGDistanceFieldGlyphCache::m_doubleGlyphResolution
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache23m_doubleGlyphResolution',
        value,
    )

  @m_renderTypeQuality.SET
  def _setM_renderTypeQuality(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGDistanceFieldGlyphCache::m_renderTypeQuality'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_renderTypeQuality', value, int)
    #  writes the data member int
    #      QSGDistanceFieldGlyphCache::m_renderTypeQuality
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache19m_renderTypeQuality',
        value,
    )

  @m_referenceFont.SET
  def _setM_referenceFont(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont
    QSGDistanceFieldGlyphCache::m_referenceFont'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('m_referenceFont', value, QRawFont)
    #  writes the data member QRawFont
    #      QSGDistanceFieldGlyphCache::m_referenceFont
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache15m_referenceFont',
        self._valueOf(value),
    )

  @m_glyphCount.SET
  def _setM_glyphCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGDistanceFieldGlyphCache::m_glyphCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_glyphCount', value, int)
    #  writes the data member int QSGDistanceFieldGlyphCache::m_glyphCount
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache12m_glyphCount', value,
    )

  @m_textures.SET
  def _setM_textures(self, value: QList[Texture]) -> None:
    """
    Writes Qt's data member 'QList<QSGDistanceFieldGlyphCache::Texture>
    QSGDistanceFieldGlyphCache::m_textures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGDistanceFieldGlyphCache.Texture](value)
    if not isinstance(value, QList[QSGDistanceFieldGlyphCache.Texture]):
      raise TypeException(
          'm_textures', value, QList[QSGDistanceFieldGlyphCache.Texture])
    #  writes the data member QList<Texture>
    #      QSGDistanceFieldGlyphCache::m_textures
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache10m_textures',
        self._valueOf(value),
    )

  @m_populatingGlyphs.SET
  def _setM_populatingGlyphs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QSGDistanceFieldGlyphCache::m_populatingGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_populatingGlyphs', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QSGDistanceFieldGlyphCache::m_populatingGlyphs
    self.uglySide.call(
        'ritual_set_26QSGDistanceFieldGlyphCache18m_populatingGlyphs',
        self._valueOf(value),
    )

  @overload(QList[GlyphPosition])
  def setGlyphsPosition(self, glyphs: QList[GlyphPosition]) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::setGlyphsPosition(const
    QList<GlyphPosition> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#setGlyphsPosition

    Parameters
    ----------

    glyphs : QList[GlyphPosition]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphCache::setGlyphsPosition(const
    #      QList<GlyphPosition> &glyphs)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache17setGlyphsPositionERK5QListI'
        'NS_13GlyphPositionEE',
        self._valueOf(glyphs),
    )

  @overload(QList['quint32'], Texture)
  def setGlyphsTexture(self, glyphs: QList['quint32'], tex: Texture) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::setGlyphsTexture(const
    QList<glyph_t> &glyphs, const Texture &tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#setGlyphsTexture

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    tex : Texture
      Passed on as a value: Qt reads the C++
      QSGDistanceFieldGlyphCache::Texture, which stays Python's own.
    """
    #  void QSGDistanceFieldGlyphCache::setGlyphsTexture(const QList<glyph_t>
    #      &glyphs, const Texture &tex)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache16setGlyphsTextureERK5QListIj'
        'ERKNS_7TextureE',
        self._valueOf(glyphs), self._valueOf(tex),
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

  @overload(QRawFont, int)
  def __init__(self, font: QRawFont, renderTypeQuality: int) -> None:
    """
    Notes what was given, for Qt's
    'QSGDistanceFieldGlyphCache::QSGDistanceFieldGlyphCache(const QRawFont
    &font, int renderTypeQuality)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    renderTypeQuality : int
      Passed on as it is.
    """
    #  QSGDistanceFieldGlyphCache::QSGDistanceFieldGlyphCache(const QRawFont
    #      &font, int renderTypeQuality)
    self._noteCreation(QSGDistanceFieldGlyphCache, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QSGDistanceFieldGlyphCacheC1ERK8QRawFonti',
        self._valueOf(font), renderTypeQuality,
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

  @overload(int, float)
  def glyphMetrics(self, glyph: int, pixelSize: float) -> Metrics:
    """
    Calls Qt's 'Metrics QSGDistanceFieldGlyphCache::glyphMetrics(glyph_t
    glyph, qreal pixelSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#glyphMetrics

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    pixelSize : float
      Passed on as it is.

    Returns
    -------

    Metrics
      A new cute QSGDistanceFieldGlyphCache::Metrics around the copy Qt gave
      back. Python owns it.
    """
    #  Metrics QSGDistanceFieldGlyphCache::glyphMetrics(glyph_t glyph, qreal
    #      pixelSize)
    address = self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache12glyphMetricsEjd',
        glyph, pixelSize,
    )
    return QSGDistanceFieldGlyphCache.Metrics._cuteOwning(address)

  @overload(int)
  def glyphTexCoord(self, glyph: int) -> TexCoord:
    """
    Calls Qt's 'TexCoord QSGDistanceFieldGlyphCache::glyphTexCoord(glyph_t
    glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#glyphTexCoord

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    TexCoord
      A new cute QSGDistanceFieldGlyphCache::TexCoord around the copy Qt gave
      back. Python owns it.
    """
    #  TexCoord QSGDistanceFieldGlyphCache::glyphTexCoord(glyph_t glyph)
    address = self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache13glyphTexCoordEj', glyph,
    )
    return QSGDistanceFieldGlyphCache.TexCoord._cuteOwning(address)

  @overload(int)
  def glyphTexture(self, glyph: int) -> Optional[Texture]:
    """
    Calls Qt's 'const Texture
    *QSGDistanceFieldGlyphCache::glyphTexture(glyph_t glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#glyphTexture

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    Optional[Texture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Texture *QSGDistanceFieldGlyphCache::glyphTexture(glyph_t glyph)
    address = self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache12glyphTextureEj', glyph,
    )
    return QSGDistanceFieldGlyphCache.Texture._cuteAt(address)

  @overload(QList['quint32'])
  def populate(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::populate(const
    QList<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#populate

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphCache::populate(const QList<glyph_t>
    #      &glyphs)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache8populateERK5QListIjE',
        self._valueOf(glyphs),
    )

  @overload(QList['quint32'])
  def release(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::release(const QList<glyph_t>
    &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#release

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphCache::release(const QList<glyph_t> &glyphs)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache7releaseERK5QListIjE',
        self._valueOf(glyphs),
    )

  def update(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#update
    """
    #  void QSGDistanceFieldGlyphCache::update()
    self.uglySide.call('ritual_ZN26QSGDistanceFieldGlyphCache6updateEv')

  @overload(QSGDistanceFieldGlyphConsumer)
  @overload(NoneType)
  def registerGlyphNode(
      self,
      node: Optional[QSGDistanceFieldGlyphConsumer],
  ) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::registerGlyphNode(
    QSGDistanceFieldGlyphConsumer *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#registerGlyphNode

    Parameters
    ----------

    node : Optional[QSGDistanceFieldGlyphConsumer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDistanceFieldGlyphCache::registerGlyphNode(
    #      QSGDistanceFieldGlyphConsumer *node)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache17registerGlyphNodeEP29QSGDis'
        'tanceFieldGlyphConsumer',
        self._addressOf(node, 'QSGDistanceFieldGlyphConsumer'),
    )

  @overload(QSGDistanceFieldGlyphConsumer)
  @overload(NoneType)
  def unregisterGlyphNode(
      self,
      node: Optional[QSGDistanceFieldGlyphConsumer],
  ) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::unregisterGlyphNode(
    QSGDistanceFieldGlyphConsumer *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html

    Parameters
    ----------

    node : Optional[QSGDistanceFieldGlyphConsumer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDistanceFieldGlyphCache::unregisterGlyphNode(
    #      QSGDistanceFieldGlyphConsumer *node)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache19unregisterGlyphNodeEP29QSGD'
        'istanceFieldGlyphConsumer',
        self._addressOf(node, 'QSGDistanceFieldGlyphConsumer'),
    )

  def processPendingGlyphs(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::processPendingGlyphs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html
    """
    #  void QSGDistanceFieldGlyphCache::processPendingGlyphs()
    ritual = 'ritual_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsE'
          'v')
    self.uglySide.call(ritual)

  @overload(QSet['quint32'])
  @abstract
  def requestGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Qt's 'void QSGDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
    &glyphs)', an abstract method: a class built on
    QSGDistanceFieldGlyphCache writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#requestGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """

  @overload(QList[QDistanceField])
  @abstract
  def storeGlyphs(self, glyphs: QList[QDistanceField]) -> None:
    """
    Qt's 'void QSGDistanceFieldGlyphCache::storeGlyphs(const
    QList<QDistanceField> &glyphs)', an abstract method: a class built on
    QSGDistanceFieldGlyphCache writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#storeGlyphs

    Parameters
    ----------

    glyphs : QList[QDistanceField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """

  @overload(QSet['quint32'])
  @abstract
  def referenceGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Qt's 'void QSGDistanceFieldGlyphCache::referenceGlyphs(const
    QSet<glyph_t> &glyphs)', an abstract method: a class built on
    QSGDistanceFieldGlyphCache writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#referenceGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """

  @overload(QSet['quint32'])
  @abstract
  def releaseGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Qt's 'void QSGDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
    &glyphs)', an abstract method: a class built on
    QSGDistanceFieldGlyphCache writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#releaseGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """

  @overload(QList['quint32'])
  def markGlyphsToRender(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::markGlyphsToRender(const
    QList<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#markGlyphsToRender

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphCache::markGlyphsToRender(const
    #      QList<glyph_t> &glyphs)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache18markGlyphsToRenderERK5QList'
        'IjE',
        self._valueOf(glyphs),
    )

  @overload(int)
  def removeGlyph(self, glyph: int) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::removeGlyph(glyph_t glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#removeGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.
    """
    #  void QSGDistanceFieldGlyphCache::removeGlyph(glyph_t glyph)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache11removeGlyphEj', glyph,
    )

  @overload(QRhiTexture, QRhiTexture, QSize)
  @overload(QRhiTexture, NoneType, QSize)
  @overload(NoneType, QRhiTexture, QSize)
  @overload(NoneType, NoneType, QSize)
  def updateRhiTexture(
      self,
      oldTex: Optional[QRhiTexture],
      newTex: Optional[QRhiTexture],
      newTexSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphCache::updateRhiTexture(QRhiTexture
    *oldTex, QRhiTexture *newTex, const QSize &newTexSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#updateRhiTexture

    Parameters
    ----------

    oldTex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newTex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newTexSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGDistanceFieldGlyphCache::updateRhiTexture(QRhiTexture *oldTex,
    #      QRhiTexture *newTex, const QSize &newTexSize)
    self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache16updateRhiTextureEP11QRhiTex'
        'tureS1_RK5QSize',
        self._addressOf(oldTex), self._addressOf(newTex),
        self._valueOf(newTexSize),
    )

  @overload(int)
  def containsGlyph(self, glyph: int) -> bool:
    """
    Calls Qt's 'bool QSGDistanceFieldGlyphCache::containsGlyph(glyph_t
    glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#containsGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.
    """
    #  bool QSGDistanceFieldGlyphCache::containsGlyph(glyph_t glyph)
    return self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache13containsGlyphEj', glyph,
    )

  @overload(int)
  def glyphData(self, glyph: int) -> Optional[GlyphData]:
    """
    Calls Qt's 'GlyphData &QSGDistanceFieldGlyphCache::glyphData(glyph_t
    glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#glyphData

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    Optional[GlyphData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  GlyphData &QSGDistanceFieldGlyphCache::glyphData(glyph_t glyph)
    address = self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache9glyphDataEj', glyph,
    )
    return QSGDistanceFieldGlyphCache.GlyphData._cuteAt(address)

  @overload(int)
  def emptyData(self, glyph: int) -> Optional[GlyphData]:
    """
    Calls Qt's 'GlyphData &QSGDistanceFieldGlyphCache::emptyData(glyph_t
    glyph)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphcache.html#emptyData

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    Optional[GlyphData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  GlyphData &QSGDistanceFieldGlyphCache::emptyData(glyph_t glyph)
    address = self.uglySide.call(
        'ritual_ZN26QSGDistanceFieldGlyphCache9emptyDataEj', glyph,
    )
    return QSGDistanceFieldGlyphCache.GlyphData._cuteAt(address)


#  Qt's 'QList<QSGDistanceFieldGlyphCache *>': the list of
#  QSGDistanceFieldGlyphCache, which 'QList[QSGDistanceFieldGlyphCache]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSGDistanceFieldGlyphCache.
QList.createSpecialization(
    QSGDistanceFieldGlyphCache, 'address',
    make='ritual_list_make_QSGDistanceFieldGlyphCache_ptr',
    add='ritual_list_add_QSGDistanceFieldGlyphCache_ptr',
    size='ritual_list_size_QSGDistanceFieldGlyphCache_ptr',
    at='ritual_list_at_QSGDistanceFieldGlyphCache_ptr',
    drop='ritual_list_drop_QSGDistanceFieldGlyphCache_ptr',
)
