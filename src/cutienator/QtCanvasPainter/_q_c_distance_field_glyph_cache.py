"""
QCDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCDistanceFieldGlyphCache to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QFont, QFontEngine
from . import QCanvasPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QFontMetricsF, QGlyphRun, QRawFont
  from ..QtGui import QRhiResourceUpdateBatch, QRhiTexture
  from . import QCState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCState = WAIT['QCState']
  QFontMetricsF = WAIT['QFontMetricsF']
  QRawFont = WAIT['QRawFont']
  QRectF = WAIT['QRectF']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCDistanceFieldGlyphCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCDistanceFieldGlyphCache: a plain Python object
  standing in front of one C++ QCDistanceFieldGlyphCache.

  What exists
  -----------

  Every function of Qt's QCDistanceFieldGlyphCache that has a ritual and that
  Python can call so far, 10 names in all: 'commitResourceUpdates',
  'getCurrentTextures', 'getOldTextures', 'setOldTexture',
  'optimizeCacheAfterRendering', 'colorGlyphTexture',
  'prevColorGlyphTexture', 'setPrevColorGlyphTexture', 'generateGlyphRuns',
  'fontKeyDataFor'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QCDistanceFieldGlyphCache that Python can read are attributes, 5 in all:
  'm_lastFontEngine', 'm_lastFontKeyData', 'm_rhi', 'm_colorCache',
  'm_prevColorGlyphTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCDistanceFieldGlyphCache::~QCDistanceFieldGlyphCache()': the
    destructor: Python never removes a C++ QCDistanceFieldGlyphCache.
  - Qt's 'const QCRhiDistanceFieldGlyphCache::VertexList
    &QCDistanceFieldGlyphCache::colorVertices() const': gives
    'QVarLengthArray<QCRhiDistanceFieldGlyphCache::TexturedPoint2D>', which
    has no cute class yet.
  - Qt's 'const QCRhiDistanceFieldGlyphCache::IndexList
    &QCDistanceFieldGlyphCache::colorIndices() const': gives
    'QVarLengthArray<unsigned int, 384>', which has no cute class yet.
  - Qt's 'bool operator==(const FontKey &f1, const FontKey &f2)': an operator
    between other classes, written inside this one.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 leans on
  'QCRhiDistanceFieldGlyphCache.

  What to expect
  --------------

  - The C++ QCDistanceFieldGlyphCache is created at the first use, not by
    'QCDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCDistanceFieldGlyphCache.
  - Each name of Qt's QCDistanceFieldGlyphCache that has no cute function
    yet, '__init__', 'colorIndices', 'colorVertices', 'generate',
    'generateFromShapedText', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QCDistanceFieldGlyphCache, each a class in
  #  here as in C++.

  class FontKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCDistanceFieldGlyphCache::FontKey: a plain Python
    object standing in front of one C++ QCDistanceFieldGlyphCache::FontKey.

    C++ hands a QCDistanceFieldGlyphCache::FontKey around as a copy, so every
    C++ QCDistanceFieldGlyphCache::FontKey behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QCDistanceFieldGlyphCache::FontKey yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCDistanceFieldGlyphCache::FontKey that Python can read are attributes, 5
    in all: 'faceId', 'style', 'weight', 'familyName', 'styleName'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCDistanceFieldGlyphCache::FontKey::~FontKey()': the destructor:
      Python removes its C++ QCDistanceFieldGlyphCache::FontKey by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QCDistanceFieldGlyphCache::FontKey is created at the first use,
      not by 'QCDistanceFieldGlyphCache::FontKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCDistanceFieldGlyphCache::FontKey back gives a
      copy the ritual made for Python, in a new cute
      QCDistanceFieldGlyphCache::FontKey.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRawFont = WAIT['QRawFont']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCDistanceFieldGlyphCache::FontKey'

    #  What C++ makes a QCDistanceFieldGlyphCache::FontKey of, unasked, where
    #  a QCDistanceFieldGlyphCache::FontKey is taken: the one argument of
    #  each constructor Qt does not declare 'explicit'. A call given one of
    #  these where a QCDistanceFieldGlyphCache::FontKey is taken makes one of
    #  it; see 'CuteSpace'.
    __implicit_from__ = ('QRawFont',)

    #  Qt's '~QCDistanceFieldGlyphCache::FontKey()'. Naming it makes this a
    #  value class: Python owns every C++ QCDistanceFieldGlyphCache::FontKey
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QCDistanceFieldGlyphCache7FontKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCDistanceFieldGlyphCache::FontKey, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    faceId = Field()
    style = Field()
    weight = Field()
    familyName = Field()
    styleName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @faceId.GET
    def _getFaceId(self) -> QFontEngine.FaceId:
      """
      Reads Qt's data member 'QFontEngine::FaceId
      QCDistanceFieldGlyphCache::FontKey::faceId' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCDistanceFieldGlyphCache::FontKey. It keeps this object alive while it
      is held.
      """
      #  reads the data member QFontEngine::FaceId
      #      QCDistanceFieldGlyphCache::FontKey::faceId
      address = self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache7FontKey6faceId',
      )
      return QFontEngine.FaceId._cuteInside(address, self)

    @style.GET
    def _getStyle(self) -> QFont.Style:
      """
      Reads Qt's data member 'QFont::Style
      QCDistanceFieldGlyphCache::FontKey::style'.
      """
      #  reads the data member QFont::Style
      #      QCDistanceFieldGlyphCache::FontKey::style
      return QFont.Style(self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache7FontKey5style',
      ))

    @weight.GET
    def _getWeight(self) -> int:
      """
      Reads Qt's data member 'int
      QCDistanceFieldGlyphCache::FontKey::weight'.
      """
      #  reads the data member int QCDistanceFieldGlyphCache::FontKey::weight
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache7FontKey6weight',
      )

    @familyName.GET
    def _getFamilyName(self) -> str:
      """
      Reads Qt's data member 'QString
      QCDistanceFieldGlyphCache::FontKey::familyName'.
      """
      #  reads the data member QString
      #      QCDistanceFieldGlyphCache::FontKey::familyName
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache7FontKey10familyName',
      )

    @styleName.GET
    def _getStyleName(self) -> str:
      """
      Reads Qt's data member 'QString
      QCDistanceFieldGlyphCache::FontKey::styleName'.
      """
      #  reads the data member QString
      #      QCDistanceFieldGlyphCache::FontKey::styleName
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache7FontKey9styleName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @faceId.SET
    def _setFaceId(self, value: QFontEngine.FaceId) -> None:
      """
      Writes Qt's data member 'QFontEngine::FaceId
      QCDistanceFieldGlyphCache::FontKey::faceId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QFontEngine.FaceId):
        raise TypeException('faceId', value, QFontEngine.FaceId)
      #  writes the data member QFontEngine::FaceId
      #      QCDistanceFieldGlyphCache::FontKey::faceId
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache7FontKey6faceId',
          self._valueOf(value),
      )

    @style.SET
    def _setStyle(self, value: QFont.Style) -> None:
      """
      Writes Qt's data member 'QFont::Style
      QCDistanceFieldGlyphCache::FontKey::style'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QFont.Style):
        raise TypeException('style', value, QFont.Style)
      #  writes the data member QFont::Style
      #      QCDistanceFieldGlyphCache::FontKey::style
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache7FontKey5style',
          value.value,
      )

    @weight.SET
    def _setWeight(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCDistanceFieldGlyphCache::FontKey::weight'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('weight', value, int)
      #  writes the data member int
      #      QCDistanceFieldGlyphCache::FontKey::weight
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache7FontKey6weight', value,
      )

    @familyName.SET
    def _setFamilyName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QCDistanceFieldGlyphCache::FontKey::familyName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('familyName', value, str)
      #  writes the data member QString
      #      QCDistanceFieldGlyphCache::FontKey::familyName
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache7FontKey10familyName',
          value,
      )

    @styleName.SET
    def _setStyleName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QCDistanceFieldGlyphCache::FontKey::styleName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('styleName', value, str)
      #  writes the data member QString
      #      QCDistanceFieldGlyphCache::FontKey::styleName
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache7FontKey9styleName', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FontKey:
      """
      Gives a new QCDistanceFieldGlyphCache::FontKey made by Qt's copy
      constructor: a C++ QCDistanceFieldGlyphCache::FontKey of its own, which
      Python owns, holding what this one holds.
      """
      return QCDistanceFieldGlyphCache.FontKey(self)

    def __deepcopy__(self, memo: dict) -> FontKey:
      """As '__copy__': C++ copies a QCDistanceFieldGlyphCache::FontKey whole."""
      return QCDistanceFieldGlyphCache.FontKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QRawFont)
    def __init__(self, font: QRawFont) -> None:
      """
      Notes what was given, for Qt's
      'QCDistanceFieldGlyphCache::FontKey::FontKey(const QRawFont &font)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcdistancefieldglyphcache-fontkey.html#FontKey

      Parameters
      ----------

      font : QRawFont
        Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
        own.
      """
      #  QCDistanceFieldGlyphCache::FontKey::FontKey(const QRawFont &font)
      self._noteCreation(
          QCDistanceFieldGlyphCache.FontKey, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCDistanceFieldGlyphCache7FontKeyC1ERK8QRawFont',
              self._valueOf(font),
          ))

    @overload(THIS)
    def __init__(self, other: QCDistanceFieldGlyphCache.FontKey) -> None:
      """
      Notes what was given, for Qt's
      'QCDistanceFieldGlyphCache::FontKey::FontKey(const
      QCDistanceFieldGlyphCache::FontKey &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcdistancefieldglyphcache-fontkey.html#FontKey

      Parameters
      ----------

      other : QCDistanceFieldGlyphCache.FontKey
        Passed on as a value: Qt reads the C++
        QCDistanceFieldGlyphCache::FontKey, which stays Python's own.
      """
      #  QCDistanceFieldGlyphCache::FontKey::FontKey(const
      #      QCDistanceFieldGlyphCache::FontKey &other)
      self._noteCreation(
          QCDistanceFieldGlyphCache.FontKey, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCDistanceFieldGlyphCache7FontKeyC1ERKS0_',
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

  class FontKeyData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCDistanceFieldGlyphCache::FontKeyData: a plain
    Python object standing in front of one C++
    QCDistanceFieldGlyphCache::FontKeyData.

    What exists
    -----------

    No function of Qt's QCDistanceFieldGlyphCache::FontKeyData yet. None can
    be made from Python: one comes out of a function of another class that
    gives one back. The data members of Qt's
    QCDistanceFieldGlyphCache::FontKeyData that Python can read are
    attributes, 1 in all: 'prevTextureState'; see the section 'NAMESPACE'.

    What has no ritual
    ------------------

    1 of the 1 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QCDistanceFieldGlyphCache::FontKeyData is created at the first
      use, not by 'QCDistanceFieldGlyphCache::FontKeyData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QCDistanceFieldGlyphCache::FontKeyData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCDistanceFieldGlyphCache::FontKeyData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCDistanceFieldGlyphCache::FontKeyData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    prevTextureState = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevTextureState.GET
    def _getPrevTextureState(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState'.
      """
      #  reads the data member QRhiTexture *
      #      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
      address = self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache11FontKeyData16prevTexture'
          'State',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevTextureState.SET
    def _setPrevTextureState(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('prevTextureState', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache11FontKeyData16prevTexture'
          'State',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  class GlyphCacheKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCDistanceFieldGlyphCache::GlyphCacheKey: a plain
    Python object standing in front of one C++
    QCDistanceFieldGlyphCache::GlyphCacheKey.

    C++ hands a QCDistanceFieldGlyphCache::GlyphCacheKey around as a copy, so
    every C++ QCDistanceFieldGlyphCache::GlyphCacheKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QCDistanceFieldGlyphCache::GlyphCacheKey yet. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QCDistanceFieldGlyphCache::GlyphCacheKey that Python can read are
    attributes, 9 in all: 'text', 'textAlign', 'wrapMode', 'textDirection',
    'pixelSize', 'lineWidth', 'lineHeight', 'letterSpacing', 'wordSpacing';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCDistanceFieldGlyphCache::GlyphCacheKey::~GlyphCacheKey()': the
      destructor: Python removes its C++
      QCDistanceFieldGlyphCache::GlyphCacheKey by it, and has no other use
      for it.
    - Qt's 'reads the data member FontKey
      QCDistanceFieldGlyphCache::GlyphCacheKey::fontKey': names
      'QCDistanceFieldGlyphCache::FontKey', which stands beside this class
      inside 'QCDistanceFieldGlyphCache' and cannot be named from here.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QCDistanceFieldGlyphCache::GlyphCacheKey is created at the
      first use, not by 'QCDistanceFieldGlyphCache::GlyphCacheKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCDistanceFieldGlyphCache::GlyphCacheKey back gives
      a copy the ritual made for Python, in a new cute
      QCDistanceFieldGlyphCache::GlyphCacheKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCDistanceFieldGlyphCache::GlyphCacheKey'

    #  Qt's '~QCDistanceFieldGlyphCache::GlyphCacheKey()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCDistanceFieldGlyphCache::GlyphCacheKey behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QCDistanceFieldGlyphCache13GlyphCacheKeyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCDistanceFieldGlyphCache::GlyphCacheKey,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    text = Field()
    textAlign = Field()
    wrapMode = Field()
    textDirection = Field()
    pixelSize = Field()
    lineWidth = Field()
    lineHeight = Field()
    letterSpacing = Field()
    wordSpacing = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.GET
    def _getText(self) -> str:
      """
      Reads Qt's data member 'QString
      QCDistanceFieldGlyphCache::GlyphCacheKey::text'.
      """
      #  reads the data member QString
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::text
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey4text',
      )

    @textAlign.GET
    def _getTextAlign(self) -> QCanvasPainter.TextAlign:
      """
      Reads Qt's data member 'QCanvasPainter::TextAlign
      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign'.
      """
      #  reads the data member QCanvasPainter::TextAlign
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign
      return QCanvasPainter.TextAlign(self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9textAlign',
      ))

    @wrapMode.GET
    def _getWrapMode(self) -> QCanvasPainter.WrapMode:
      """
      Reads Qt's data member 'QCanvasPainter::WrapMode
      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode'.
      """
      #  reads the data member QCanvasPainter::WrapMode
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode
      return QCanvasPainter.WrapMode(self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey8wrapMode',
      ))

    @textDirection.GET
    def _getTextDirection(self) -> QCanvasPainter.TextDirection:
      """
      Reads Qt's data member 'QCanvasPainter::TextDirection
      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection'.
      """
      #  reads the data member QCanvasPainter::TextDirection
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection
      return QCanvasPainter.TextDirection(self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey13textDirec'
          'tion',
      ))

    @pixelSize.GET
    def _getPixelSize(self) -> float:
      """
      Reads Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize'.
      """
      #  reads the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9pixelSize',
      )

    @lineWidth.GET
    def _getLineWidth(self) -> float:
      """
      Reads Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth'.
      """
      #  reads the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey9lineWidth',
      )

    @lineHeight.GET
    def _getLineHeight(self) -> float:
      """
      Reads Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight'.
      """
      #  reads the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey10lineHeigh'
          't',
      )

    @letterSpacing.GET
    def _getLetterSpacing(self) -> float:
      """
      Reads Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing'.
      """
      #  reads the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey13letterSpa'
          'cing',
      )

    @wordSpacing.GET
    def _getWordSpacing(self) -> float:
      """
      Reads Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing'.
      """
      #  reads the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache13GlyphCacheKey11wordSpaci'
          'ng',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.SET
    def _setText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QCDistanceFieldGlyphCache::GlyphCacheKey::text'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('text', value, str)
      #  writes the data member QString
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::text
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey4text',
          value,
      )

    @textAlign.SET
    def _setTextAlign(self, value: QCanvasPainter.TextAlign) -> None:
      """
      Writes Qt's data member 'QCanvasPainter::TextAlign
      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCanvasPainter.TextAlign):
        raise TypeException('textAlign', value, QCanvasPainter.TextAlign)
      #  writes the data member QCanvasPainter::TextAlign
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::textAlign
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9textAlign',
          value.value,
      )

    @wrapMode.SET
    def _setWrapMode(self, value: QCanvasPainter.WrapMode) -> None:
      """
      Writes Qt's data member 'QCanvasPainter::WrapMode
      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCanvasPainter.WrapMode):
        raise TypeException('wrapMode', value, QCanvasPainter.WrapMode)
      #  writes the data member QCanvasPainter::WrapMode
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::wrapMode
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey8wrapMode',
          value.value,
      )

    @textDirection.SET
    def _setTextDirection(self, value: QCanvasPainter.TextDirection) -> None:
      """
      Writes Qt's data member 'QCanvasPainter::TextDirection
      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCanvasPainter.TextDirection):
        raise TypeException(
            'textDirection', value, QCanvasPainter.TextDirection)
      #  writes the data member QCanvasPainter::TextDirection
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::textDirection
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey13textDirec'
          'tion',
          value.value,
      )

    @pixelSize.SET
    def _setPixelSize(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pixelSize', value, int, float)
      #  writes the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::pixelSize
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9pixelSize',
          value,
      )

    @lineWidth.SET
    def _setLineWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lineWidth', value, int, float)
      #  writes the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::lineWidth
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey9lineWidth',
          value,
      )

    @lineHeight.SET
    def _setLineHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lineHeight', value, int, float)
      #  writes the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::lineHeight
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey10lineHeigh'
          't',
          value,
      )

    @letterSpacing.SET
    def _setLetterSpacing(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('letterSpacing', value, int, float)
      #  writes the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::letterSpacing
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey13letterSpa'
          'cing',
          value,
      )

    @wordSpacing.SET
    def _setWordSpacing(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('wordSpacing', value, int, float)
      #  writes the data member float
      #      QCDistanceFieldGlyphCache::GlyphCacheKey::wordSpacing
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache13GlyphCacheKey11wordSpaci'
          'ng',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphCacheKey:
      """
      Gives a new QCDistanceFieldGlyphCache::GlyphCacheKey made by Qt's copy
      constructor: a C++ QCDistanceFieldGlyphCache::GlyphCacheKey of its own,
      which Python owns, holding what this one holds.
      """
      return QCDistanceFieldGlyphCache.GlyphCacheKey(self)

    def __deepcopy__(self, memo: dict) -> GlyphCacheKey:
      """As '__copy__': C++ copies a QCDistanceFieldGlyphCache::GlyphCacheKey whole."""
      return QCDistanceFieldGlyphCache.GlyphCacheKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QCDistanceFieldGlyphCache.GlyphCacheKey,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCDistanceFieldGlyphCache::GlyphCacheKey::GlyphCacheKey(const
      QCDistanceFieldGlyphCache::GlyphCacheKey &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcdistancefieldglyphcache-glyphcachekey.html

      Parameters
      ----------

      other : QCDistanceFieldGlyphCache.GlyphCacheKey
        Passed on as a value: Qt reads the C++
        QCDistanceFieldGlyphCache::GlyphCacheKey, which stays Python's own.
      """
      #  QCDistanceFieldGlyphCache::GlyphCacheKey::GlyphCacheKey(const
      #      QCDistanceFieldGlyphCache::GlyphCacheKey &other)
      self._noteCreation(
          QCDistanceFieldGlyphCache.GlyphCacheKey, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCDistanceFieldGlyphCache13GlyphCacheKeyC1ERKS0_',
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

  class GlyphCacheValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCDistanceFieldGlyphCache::GlyphCacheValue: a plain
    Python object standing in front of one C++
    QCDistanceFieldGlyphCache::GlyphCacheValue.

    C++ hands a QCDistanceFieldGlyphCache::GlyphCacheValue around as a copy,
    so every C++ QCDistanceFieldGlyphCache::GlyphCacheValue behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCDistanceFieldGlyphCache::GlyphCacheValue yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QCDistanceFieldGlyphCache::GlyphCacheValue that Python can read are
    attributes, 3 in all: 'runs', 'rect', 'usageCounter'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCDistanceFieldGlyphCache::GlyphCacheValue::~GlyphCacheValue()':
      the destructor: Python removes its C++
      QCDistanceFieldGlyphCache::GlyphCacheValue by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCDistanceFieldGlyphCache::GlyphCacheValue is created at the
      first use, not by 'QCDistanceFieldGlyphCache::GlyphCacheValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCDistanceFieldGlyphCache::GlyphCacheValue back
      gives a copy the ritual made for Python, in a new cute
      QCDistanceFieldGlyphCache::GlyphCacheValue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCDistanceFieldGlyphCache::GlyphCacheValue'

    #  Qt's '~QCDistanceFieldGlyphCache::GlyphCacheValue()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCDistanceFieldGlyphCache::GlyphCacheValue behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCDistanceFieldGlyphCache::GlyphCacheValue,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    runs = Field()
    rect = Field()
    usageCounter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @runs.GET
    def _getRuns(self) -> QList[QGlyphRun]:
      """
      Reads Qt's data member 'QList<QGlyphRun>
      QCDistanceFieldGlyphCache::GlyphCacheValue::runs' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QCDistanceFieldGlyphCache::GlyphCacheValue. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QGlyphRun>
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::runs
      address = self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue4runs',
      )
      from ..QtGui import QGlyphRun
      return QList[QGlyphRun]._cuteInside(address, self)

    @rect.GET
    def _getRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QCDistanceFieldGlyphCache::GlyphCacheValue::rect' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QCDistanceFieldGlyphCache::GlyphCacheValue. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::rect
      address = self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue4rect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @usageCounter.GET
    def _getUsageCounter(self) -> int:
      """
      Reads Qt's data member 'int
      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter'.
      """
      #  reads the data member int
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter
      return self.uglySide.call(
          'ritual_get_25QCDistanceFieldGlyphCache15GlyphCacheValue12usageCo'
          'unter',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @runs.SET
    def _setRuns(self, value: QList[QGlyphRun]) -> None:
      """
      Writes Qt's data member 'QList<QGlyphRun>
      QCDistanceFieldGlyphCache::GlyphCacheValue::runs'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QGlyphRun
      if isinstance(value, (list, tuple)):
        value = QList[QGlyphRun](value)
      if not isinstance(value, QList[QGlyphRun]):
        raise TypeException('runs', value, QList[QGlyphRun])
      #  writes the data member QList<QGlyphRun>
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::runs
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue4runs',
          self._valueOf(value),
      )

    @rect.SET
    def _setRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QCDistanceFieldGlyphCache::GlyphCacheValue::rect'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('rect', value, QRectF)
      #  writes the data member QRectF
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::rect
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue4rect',
          self._valueOf(value),
      )

    @usageCounter.SET
    def _setUsageCounter(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('usageCounter', value, int)
      #  writes the data member int
      #      QCDistanceFieldGlyphCache::GlyphCacheValue::usageCounter
      self.uglySide.call(
          'ritual_set_25QCDistanceFieldGlyphCache15GlyphCacheValue12usageCo'
          'unter',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphCacheValue:
      """
      Gives a new QCDistanceFieldGlyphCache::GlyphCacheValue made by Qt's
      copy constructor: a C++ QCDistanceFieldGlyphCache::GlyphCacheValue of
      its own, which Python owns, holding what this one holds.
      """
      return QCDistanceFieldGlyphCache.GlyphCacheValue(self)

    def __deepcopy__(self, memo: dict) -> GlyphCacheValue:
      """As '__copy__': C++ copies a QCDistanceFieldGlyphCache::GlyphCacheValue whole."""
      return QCDistanceFieldGlyphCache.GlyphCacheValue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcdistancefieldglyphcache-glyphcachevalue.html
      """
      #  QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue()
      self._noteCreation(
          QCDistanceFieldGlyphCache.GlyphCacheValue,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCDistanceFieldGlyphCache.GlyphCacheValue,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue(const
      QCDistanceFieldGlyphCache::GlyphCacheValue &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcdistancefieldglyphcache-glyphcachevalue.html

      Parameters
      ----------

      other : QCDistanceFieldGlyphCache.GlyphCacheValue
        Passed on as a value: Qt reads the C++
        QCDistanceFieldGlyphCache::GlyphCacheValue, which stays Python's own.
      """
      #  QCDistanceFieldGlyphCache::GlyphCacheValue::GlyphCacheValue(const
      #      QCDistanceFieldGlyphCache::GlyphCacheValue &other)
      self._noteCreation(
          QCDistanceFieldGlyphCache.GlyphCacheValue,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCDistanceFieldGlyphCache15GlyphCacheValueC1ERKS0'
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCDistanceFieldGlyphCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCDistanceFieldGlyphCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_lastFontEngine = Field()
  m_lastFontKeyData = Field()
  m_rhi = Field()
  m_colorCache = Field()
  m_prevColorGlyphTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lastFontEngine.GET
  def _getM_lastFontEngine(self) -> Optional[QFontEngine]:
    """
    Reads Qt's data member 'QFontEngine *
    QCDistanceFieldGlyphCache::m_lastFontEngine'.
    """
    #  reads the data member QFontEngine *
    #      QCDistanceFieldGlyphCache::m_lastFontEngine
    address = self.uglySide.call(
        'ritual_get_25QCDistanceFieldGlyphCache16m_lastFontEngine',
    )
    from ..QtGui import QFontEngine
    return QFontEngine._cuteAt(address)

  @m_lastFontKeyData.GET
  def _getM_lastFontKeyData(self) -> Optional[FontKeyData]:
    """
    Reads Qt's data member 'QCDistanceFieldGlyphCache::FontKeyData *
    QCDistanceFieldGlyphCache::m_lastFontKeyData'.
    """
    #  reads the data member FontKeyData *
    #      QCDistanceFieldGlyphCache::m_lastFontKeyData
    address = self.uglySide.call(
        'ritual_get_25QCDistanceFieldGlyphCache17m_lastFontKeyData',
    )
    return QCDistanceFieldGlyphCache.FontKeyData._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QCDistanceFieldGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QCDistanceFieldGlyphCache::m_rhi
    address = self.uglySide.call(
        'ritual_get_25QCDistanceFieldGlyphCache5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_colorCache.GET
  def _getM_colorCache(self) -> Optional[QCRhiColorGlyphCache]:
    """
    Reads Qt's data member 'QCRhiColorGlyphCache *
    QCDistanceFieldGlyphCache::m_colorCache'.
    """
    #  reads the data member QCRhiColorGlyphCache *
    #      QCDistanceFieldGlyphCache::m_colorCache
    address = self.uglySide.call(
        'ritual_get_25QCDistanceFieldGlyphCache12m_colorCache',
    )
    from . import QCRhiColorGlyphCache
    return QCRhiColorGlyphCache._cuteAt(address)

  @m_prevColorGlyphTexture.GET
  def _getM_prevColorGlyphTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QCDistanceFieldGlyphCache::m_prevColorGlyphTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QCDistanceFieldGlyphCache::m_prevColorGlyphTexture
    address = self.uglySide.call(
        'ritual_get_25QCDistanceFieldGlyphCache23m_prevColorGlyphTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(FontKeyData)
  @overload(NoneType)
  def getCurrentTextures(
      self,
      data: Optional[FontKeyData],
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QCDistanceFieldGlyphCache::getCurrentTextures(const FontKeyData *data)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#getCurrentTextures

    Parameters
    ----------

    data : Optional[FontKeyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QCDistanceFieldGlyphCache::getCurrentTextures(const
    #      FontKeyData *data) const
    address = self.uglySide.call(
        'ritual_ZNK25QCDistanceFieldGlyphCache18getCurrentTexturesEPKNS_11F'
        'ontKeyDataE',
        self._addressOf(data),
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(FontKeyData)
  @overload(NoneType)
  def getOldTextures(
      self,
      data: Optional[FontKeyData],
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QCDistanceFieldGlyphCache::getOldTextures(const
    FontKeyData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#getOldTextures

    Parameters
    ----------

    data : Optional[FontKeyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QCDistanceFieldGlyphCache::getOldTextures(const
    #      FontKeyData *data) const
    address = self.uglySide.call(
        'ritual_ZNK25QCDistanceFieldGlyphCache14getOldTexturesEPKNS_11FontK'
        'eyDataE',
        self._addressOf(data),
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def colorGlyphTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QCDistanceFieldGlyphCache::colorGlyphTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#colorGlyphTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QCDistanceFieldGlyphCache::colorGlyphTexture() const
    address = self.uglySide.call(
        'ritual_ZNK25QCDistanceFieldGlyphCache17colorGlyphTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def prevColorGlyphTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QCDistanceFieldGlyphCache::prevColorGlyphTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QCDistanceFieldGlyphCache::prevColorGlyphTexture() const
    address = self.uglySide.call(
        'ritual_ZNK25QCDistanceFieldGlyphCache21prevColorGlyphTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lastFontEngine.SET
  def _setM_lastFontEngine(self, value: QFontEngine) -> None:
    """
    Writes Qt's data member 'QFontEngine *
    QCDistanceFieldGlyphCache::m_lastFontEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFontEngine
    if not isinstance(value, (QFontEngine, NoneType)):
      raise TypeException('m_lastFontEngine', value, QFontEngine, NoneType)
    #  writes the data member QFontEngine *
    #      QCDistanceFieldGlyphCache::m_lastFontEngine
    self.uglySide.call(
        'ritual_set_25QCDistanceFieldGlyphCache16m_lastFontEngine',
        self._addressOf(value),
    )

  @m_lastFontKeyData.SET
  def _setM_lastFontKeyData(self, value: FontKeyData) -> None:
    """
    Writes Qt's data member 'QCDistanceFieldGlyphCache::FontKeyData *
    QCDistanceFieldGlyphCache::m_lastFontKeyData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QCDistanceFieldGlyphCache.FontKeyData, NoneType)):
      raise TypeException(
          'm_lastFontKeyData', value, QCDistanceFieldGlyphCache.FontKeyData, NoneType)
    #  writes the data member FontKeyData *
    #      QCDistanceFieldGlyphCache::m_lastFontKeyData
    self.uglySide.call(
        'ritual_set_25QCDistanceFieldGlyphCache17m_lastFontKeyData',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QCDistanceFieldGlyphCache::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QCDistanceFieldGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_25QCDistanceFieldGlyphCache5m_rhi',
        self._addressOf(value),
    )

  @m_colorCache.SET
  def _setM_colorCache(self, value: QCRhiColorGlyphCache) -> None:
    """
    Writes Qt's data member 'QCRhiColorGlyphCache *
    QCDistanceFieldGlyphCache::m_colorCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCRhiColorGlyphCache
    if not isinstance(value, (QCRhiColorGlyphCache, NoneType)):
      raise TypeException(
          'm_colorCache', value, QCRhiColorGlyphCache, NoneType)
    #  writes the data member QCRhiColorGlyphCache *
    #      QCDistanceFieldGlyphCache::m_colorCache
    self.uglySide.call(
        'ritual_set_25QCDistanceFieldGlyphCache12m_colorCache',
        self._addressOf(value),
    )

  @m_prevColorGlyphTexture.SET
  def _setM_prevColorGlyphTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QCDistanceFieldGlyphCache::m_prevColorGlyphTexture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_prevColorGlyphTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QCDistanceFieldGlyphCache::m_prevColorGlyphTexture
    self.uglySide.call(
        'ritual_set_25QCDistanceFieldGlyphCache23m_prevColorGlyphTexture',
        self._addressOf(value),
    )

  @overload(FontKeyData, QRhiTexture)
  @overload(FontKeyData, NoneType)
  @overload(NoneType, QRhiTexture)
  @overload(NoneType, NoneType)
  def setOldTexture(
      self,
      data: Optional[FontKeyData],
      tex: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QCDistanceFieldGlyphCache::setOldTexture(FontKeyData
    *data, QRhiTexture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#setOldTexture

    Parameters
    ----------

    data : Optional[FontKeyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCDistanceFieldGlyphCache::setOldTexture(FontKeyData *data,
    #      QRhiTexture *tex)
    self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache13setOldTextureEPNS_11FontKeyD'
        'ataEP11QRhiTexture',
        self._addressOf(data), self._addressOf(tex),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setPrevColorGlyphTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QCDistanceFieldGlyphCache::setPrevColorGlyphTexture(QRhiTexture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCDistanceFieldGlyphCache::setPrevColorGlyphTexture(QRhiTexture
    #      *tex)
    self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache24setPrevColorGlyphTextureEP11'
        'QRhiTexture',
        self._addressOf(tex),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QCDistanceFieldGlyphCache::QCDistanceFieldGlyphCache(QRhi *rhi)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QCDistanceFieldGlyphCache.__init__' has no cute function yet. "
        "Qt's 'QCDistanceFieldGlyphCache::QCDistanceFieldGlyphCache(QRhi "
        "*rhi)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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

  @overload(QRhiResourceUpdateBatch, FontKeyData)
  @overload(QRhiResourceUpdateBatch, NoneType)
  @overload(NoneType, FontKeyData)
  @overload(NoneType, NoneType)
  def commitResourceUpdates(
      self,
      batch: Optional[QRhiResourceUpdateBatch],
      data: Optional[FontKeyData],
  ) -> None:
    """
    Calls Qt's 'void
    QCDistanceFieldGlyphCache::commitResourceUpdates(QRhiResourceUpdateBatch
    *batch, FontKeyData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html

    Parameters
    ----------

    batch : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : Optional[FontKeyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCDistanceFieldGlyphCache::commitResourceUpdates(
    #      QRhiResourceUpdateBatch *batch, FontKeyData *data)
    self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache21commitResourceUpdatesEP23QRh'
        'iResourceUpdateBatchPNS_11FontKeyDataE',
        self._addressOf(batch), self._addressOf(data),
    )

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdates(
      self,
      batch: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void
    QCDistanceFieldGlyphCache::commitResourceUpdates(QRhiResourceUpdateBatch
    *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html

    Parameters
    ----------

    batch : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCDistanceFieldGlyphCache::commitResourceUpdates(
    #      QRhiResourceUpdateBatch *batch)
    self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache21commitResourceUpdatesEP23QRh'
        'iResourceUpdateBatch',
        self._addressOf(batch),
    )

  def optimizeCacheAfterRendering(self) -> None:
    """
    Calls Qt's 'void
    QCDistanceFieldGlyphCache::optimizeCacheAfterRendering()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html
    """
    #  void QCDistanceFieldGlyphCache::optimizeCacheAfterRendering()
    self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache27optimizeCacheAfterRenderingE'
        'v',
    )

  @overload(
      str, QRectF, QFont, QFontMetricsF, QCState, QCanvasPainter.TextAlign,
  )
  @overload(
      str, QRectF, QFont, QFontMetricsF, NoneType, QCanvasPainter.TextAlign,
  )
  def generateGlyphRuns(
      self,
      text: str,
      rect: QRectF,
      font: QFont,
      metrics: QFontMetricsF,
      state: Optional[QCState],
      alignment: QCanvasPainter.TextAlign,
  ) -> QList[QGlyphRun]:
    """
    Calls Qt's 'QList<QGlyphRun>
    QCDistanceFieldGlyphCache::generateGlyphRuns(const QString &text, const
    QRectF &rect, const QFont &font, const QFontMetricsF &metrics, QCState
    *state, QCanvasPainter::TextAlign alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#generateGlyphRuns

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    metrics : QFontMetricsF
      Passed on as a value: Qt reads the C++ QFontMetricsF, which stays
      Python's own.

    state : Optional[QCState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    alignment : QCanvasPainter.TextAlign
      Passed on as its number.

    Returns
    -------

    QList[QGlyphRun]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGlyphRun> QCDistanceFieldGlyphCache::generateGlyphRuns(const
    #      QString &text, const QRectF &rect, const QFont &font, const
    #      QFontMetricsF &metrics, QCState *state, QCanvasPainter::TextAlign
    #      alignment)
    address = self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache17generateGlyphRunsERK7QString'
        'RK6QRectFRK5QFontRK13QFontMetricsFP7QCStateN14QCanvasPainter9TextA'
        'lignE',
        text, self._valueOf(rect), self._valueOf(font),
        self._valueOf(metrics), self._addressOf(state), alignment.value,
    )
    from ..QtGui import QGlyphRun
    return QList[QGlyphRun]._cuteOwning(address)

  @overload(QRawFont)
  def fontKeyDataFor(self, rFont: QRawFont) -> Optional[FontKeyData]:
    """
    Calls Qt's 'FontKeyData *QCDistanceFieldGlyphCache::fontKeyDataFor(const
    QRawFont &rFont)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdistancefieldglyphcache.html#fontKeyDataFor

    Parameters
    ----------

    rFont : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    Returns
    -------

    Optional[FontKeyData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FontKeyData *QCDistanceFieldGlyphCache::fontKeyDataFor(const QRawFont
    #      &rFont)
    address = self.uglySide.call(
        'ritual_ZN25QCDistanceFieldGlyphCache14fontKeyDataForERK8QRawFont',
        self._valueOf(rFont),
    )
    return QCDistanceFieldGlyphCache.FontKeyData._cuteAt(address)

  @staticmethod
  def colorIndices(*__, **_) -> Never:
    """
    Qt's 'const QCRhiDistanceFieldGlyphCache::IndexList
    &QCDistanceFieldGlyphCache::colorIndices() const': gives
    'QVarLengthArray<unsigned int, 384>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QCDistanceFieldGlyphCache.colorIndices' has no cute function yet. "
        "Qt's 'const QCRhiDistanceFieldGlyphCache::IndexList "
        "&QCDistanceFieldGlyphCache::colorIndices() const': gives "
        "'QVarLengthArray<unsigned int, 384>', which has no cute class yet.")

  @staticmethod
  def colorVertices(*__, **_) -> Never:
    """
    Qt's 'const QCRhiDistanceFieldGlyphCache::VertexList
    &QCDistanceFieldGlyphCache::colorVertices() const': gives
    'QVarLengthArray<QCRhiDistanceFieldGlyphCache::TexturedPoint2D>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QCDistanceFieldGlyphCache.colorVertices' has no cute function "
        "yet. Qt's 'const QCRhiDistanceFieldGlyphCache::VertexList "
        "&QCDistanceFieldGlyphCache::colorVertices() const': gives "
        "'QVarLengthArray<QCRhiDistanceFieldGlyphCache::TexturedPoint2D>', "
        "which has no cute class yet.")

  @staticmethod
  def generate(*__, **_) -> Never:
    """
    Qt's 'FontKeyData *QCDistanceFieldGlyphCache::generate(const QString
    &text, const QRectF &rect, const QFont &font, QCState *state,
    QCanvasPainter::TextAlign alignment, float devicePixelRatio,
    QCRhiDistanceFieldGlyphCache::VertexList *verts,
    QCRhiDistanceFieldGlyphCache::IndexList *indices)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCDistanceFieldGlyphCache.generate' has no cute function yet. "
        "Qt's 'FontKeyData *QCDistanceFieldGlyphCache::generate(const "
        "QString &text, const QRectF &rect, const QFont &font, QCState "
        "*state, QCanvasPainter::TextAlign alignment, float "
        "devicePixelRatio, QCRhiDistanceFieldGlyphCache::VertexList *verts, "
        "QCRhiDistanceFieldGlyphCache::IndexList *indices)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def generateFromShapedText(*__, **_) -> Never:
    """
    - Qt's 'FontKeyData
      *QCDistanceFieldGlyphCache::generateFromShapedText(QFontEngine
      *fontEngine, const quint32 *glyphIndexes, const QList<QFixedPoint>
      &glyphPositions, const QCState &state, float devicePixelRatio,
      QCRhiDistanceFieldGlyphCache::VertexList *verts,
      QCRhiDistanceFieldGlyphCache::IndexList *indices)': cannot be called
      and cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    - Qt's 'FontKeyData
      *QCDistanceFieldGlyphCache::generateFromShapedText(QFontEngine
      *fontEngine, const quint32 *glyphIndexes, const QFixedPoint
      *glyphPositions, int glyphCount, const QCState &state, float
      devicePixelRatio, QCRhiDistanceFieldGlyphCache::VertexList *verts,
      QCRhiDistanceFieldGlyphCache::IndexList *indices)': leans on
      'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QCDistanceFieldGlyphCache.generateFromShapedText' has no cute "
        "function yet. Qt's 'FontKeyData "
        "*QCDistanceFieldGlyphCache::generateFromShapedText(QFontEngine "
        "*fontEngine, const quint32 *glyphIndexes, const QList<QFixedPoint> "
        "&glyphPositions, const QCState &state, float devicePixelRatio, "
        "QCRhiDistanceFieldGlyphCache::VertexList *verts, "
        "QCRhiDistanceFieldGlyphCache::IndexList *indices)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest. Qt's 'FontKeyData "
        "*QCDistanceFieldGlyphCache::generateFromShapedText(QFontEngine "
        "*fontEngine, const quint32 *glyphIndexes, const QFixedPoint "
        "*glyphPositions, int glyphCount, const QCState &state, float "
        "devicePixelRatio, QCRhiDistanceFieldGlyphCache::VertexList *verts, "
        "QCRhiDistanceFieldGlyphCache::IndexList *indices)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
