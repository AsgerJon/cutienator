"""
QSGRenderContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgcontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGRenderContext to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject, QSet
from ..QtGui import QFont, QFontEngine
from . import QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QImage, QRawFont, QRhi, QRhiCommandBuffer
  from . import QQuickGraphicsConfiguration, QQuickTextureFactory
  from . import QQuickWindow, QSGCompressedTextureFactory, QSGContext
  from . import QSGCurveGlyphAtlas, QSGDistanceFieldGlyphCache
  from . import QSGRenderTarget, QSGRenderer, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QQuickGraphicsConfiguration = WAIT['QQuickGraphicsConfiguration']
  QQuickTextureFactory = WAIT['QQuickTextureFactory']
  QQuickWindow = WAIT['QQuickWindow']
  QRawFont = WAIT['QRawFont']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QSGCompressedTextureFactory = WAIT['QSGCompressedTextureFactory']
  QSGContext = WAIT['QSGContext']
  QSGRenderTarget = WAIT['QSGRenderTarget']
  QSGRenderer = WAIT['QSGRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRenderContext(QObject):
  """
  The cute side of Qt's QSGRenderContext: a plain Python object standing in
  front of one C++ QSGRenderContext.

  It is built on the cute 'QObject', as Qt's QSGRenderContext is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRenderContext that has a ritual and that Python
  can call so far, 28 names in all: 'metaObject', 'tr', 'sceneGraphContext',
  'isValid', 'initialize', 'invalidate', 'prepareSync', 'beginNextFrame',
  'renderNextFrame', 'endNextFrame', 'endSync', 'preprocess',
  'invalidateGlyphCaches', 'flushGlyphCaches', 'distanceFieldGlyphCache',
  'curveGlyphAtlas', 'textureForFactory', 'createTexture', 'createRenderer',
  'compressedTextureForFactory', 'maxTextureSize',
  'unregisterFontengineForCleanup', 'registerFontengineForCleanup', 'rhi',
  'initialized', 'invalidated', 'releaseCachedResourcesRequested',
  'textureFactoryDestroyed'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSGRenderContext that Python can read
  are attributes, 5 in all: 'm_sg', 'm_textures', 'm_texturesToDelete',
  'm_staleGlyphCaches', 'm_fontEnginesToClean'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGRenderContext::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSGRenderContext::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGRenderContext::~QSGRenderContext()': the destructor: Python
    never removes a C++ QSGRenderContext.
  - Qt's 'bool operator==(const QSGRenderContext::FontKey &f1, const
    QSGRenderContext::FontKey &f2)': an operator between other classes,
    written inside this one.
  - Qt's 'writes the data member QPointer<QSGContext>
    QSGRenderContext::m_sg': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'reads the data member QHash<FontKey, QSGDistanceFieldGlyphCache *>
    QSGRenderContext::m_glyphCaches': a map of
    'QHash<QSGRenderContext::FontKey, QSGDistanceFieldGlyphCache *>', whose
    class has no rituals of that map, so its cute class makes no kind of map
    of it.

  What has no ritual
  ------------------

  2 of the 35 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGRenderContext is created at the first use, not by
    'QSGRenderContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRenderContext.
  - Qt tells when it has removed the C++ QSGRenderContext. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QSGRenderContext writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QSGRenderContext, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class CreateTextureFlags(CuteNum):
    """
    The enum 'QSGRenderContext::CreateTextureFlags' of Qt, with the 3 names
    Qt gives in it.
    """

    CreateTexture_Alpha = Kee[int](1)
    CreateTexture_Atlas = Kee[int](2)
    CreateTexture_Mipmap = Kee[int](4)

  #  The classes Qt writes inside QSGRenderContext, each a class in here as
  #  in C++.

  class FontKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGRenderContext::FontKey: a plain Python object
    standing in front of one C++ QSGRenderContext::FontKey.

    C++ hands a QSGRenderContext::FontKey around as a copy, so every C++
    QSGRenderContext::FontKey behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGRenderContext::FontKey yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGRenderContext::FontKey that Python can read are attributes, 6 in all:
    'faceId', 'style', 'weight', 'renderTypeQuality', 'familyName',
    'styleName'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGRenderContext::FontKey::~FontKey()': the destructor: Python
      removes its C++ QSGRenderContext::FontKey by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGRenderContext::FontKey is created at the first use, not by
      'QSGRenderContext::FontKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGRenderContext::FontKey back gives a copy the
      ritual made for Python, in a new cute QSGRenderContext::FontKey.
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
    __qt_class__ = 'QSGRenderContext::FontKey'

    #  Qt's '~QSGRenderContext::FontKey()'. Naming it makes this a value
    #  class: Python owns every C++ QSGRenderContext::FontKey behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGRenderContext7FontKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGRenderContext::FontKey, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    faceId = Field()
    style = Field()
    weight = Field()
    renderTypeQuality = Field()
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
      QSGRenderContext::FontKey::faceId' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QSGRenderContext::FontKey. It keeps this object alive while it is held.
      """
      #  reads the data member QFontEngine::FaceId
      #      QSGRenderContext::FontKey::faceId
      address = self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey6faceId',
      )
      return QFontEngine.FaceId._cuteInside(address, self)

    @style.GET
    def _getStyle(self) -> QFont.Style:
      """
      Reads Qt's data member 'QFont::Style QSGRenderContext::FontKey::style'.
      """
      #  reads the data member QFont::Style QSGRenderContext::FontKey::style
      return QFont.Style(self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey5style',
      ))

    @weight.GET
    def _getWeight(self) -> int:
      """
      Reads Qt's data member 'int QSGRenderContext::FontKey::weight'.
      """
      #  reads the data member int QSGRenderContext::FontKey::weight
      return self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey6weight',
      )

    @renderTypeQuality.GET
    def _getRenderTypeQuality(self) -> int:
      """
      Reads Qt's data member 'int
      QSGRenderContext::FontKey::renderTypeQuality'.
      """
      #  reads the data member int
      #      QSGRenderContext::FontKey::renderTypeQuality
      return self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey17renderTypeQuality',
      )

    @familyName.GET
    def _getFamilyName(self) -> str:
      """
      Reads Qt's data member 'QString QSGRenderContext::FontKey::familyName'.
      """
      #  reads the data member QString QSGRenderContext::FontKey::familyName
      return self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey10familyName',
      )

    @styleName.GET
    def _getStyleName(self) -> str:
      """
      Reads Qt's data member 'QString QSGRenderContext::FontKey::styleName'.
      """
      #  reads the data member QString QSGRenderContext::FontKey::styleName
      return self.uglySide.call(
          'ritual_get_16QSGRenderContext7FontKey9styleName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @faceId.SET
    def _setFaceId(self, value: QFontEngine.FaceId) -> None:
      """
      Writes Qt's data member 'QFontEngine::FaceId
      QSGRenderContext::FontKey::faceId'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QFontEngine.FaceId):
        raise TypeException('faceId', value, QFontEngine.FaceId)
      #  writes the data member QFontEngine::FaceId
      #      QSGRenderContext::FontKey::faceId
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey6faceId',
          self._valueOf(value),
      )

    @style.SET
    def _setStyle(self, value: QFont.Style) -> None:
      """
      Writes Qt's data member 'QFont::Style
      QSGRenderContext::FontKey::style'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QFont.Style):
        raise TypeException('style', value, QFont.Style)
      #  writes the data member QFont::Style QSGRenderContext::FontKey::style
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey5style', value.value,
      )

    @weight.SET
    def _setWeight(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGRenderContext::FontKey::weight'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('weight', value, int)
      #  writes the data member int QSGRenderContext::FontKey::weight
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey6weight', value,
      )

    @renderTypeQuality.SET
    def _setRenderTypeQuality(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGRenderContext::FontKey::renderTypeQuality'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('renderTypeQuality', value, int)
      #  writes the data member int
      #      QSGRenderContext::FontKey::renderTypeQuality
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey17renderTypeQuality', value,
      )

    @familyName.SET
    def _setFamilyName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QSGRenderContext::FontKey::familyName'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('familyName', value, str)
      #  writes the data member QString QSGRenderContext::FontKey::familyName
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey10familyName', value,
      )

    @styleName.SET
    def _setStyleName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QSGRenderContext::FontKey::styleName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('styleName', value, str)
      #  writes the data member QString QSGRenderContext::FontKey::styleName
      self.uglySide.call(
          'ritual_set_16QSGRenderContext7FontKey9styleName', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FontKey:
      """
      Gives a new QSGRenderContext::FontKey made by Qt's copy constructor: a
      C++ QSGRenderContext::FontKey of its own, which Python owns, holding
      what this one holds.
      """
      return QSGRenderContext.FontKey(self)

    def __deepcopy__(self, memo: dict) -> FontKey:
      """As '__copy__': C++ copies a QSGRenderContext::FontKey whole."""
      return QSGRenderContext.FontKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QRawFont, int)
    def __init__(self, font: QRawFont, renderTypeQuality: int) -> None:
      """
      Notes what was given, for Qt's
      'QSGRenderContext::FontKey::FontKey(const QRawFont &font, int
      renderTypeQuality)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendercontext-fontkey.html#FontKey

      Parameters
      ----------

      font : QRawFont
        Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
        own.

      renderTypeQuality : int
        Passed on as it is.
      """
      #  QSGRenderContext::FontKey::FontKey(const QRawFont &font, int
      #      renderTypeQuality)
      self._noteCreation(QSGRenderContext.FontKey, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN16QSGRenderContext7FontKeyC1ERK8QRawFonti',
          self._valueOf(font), renderTypeQuality,
      ))

    @overload(THIS)
    def __init__(self, other: QSGRenderContext.FontKey) -> None:
      """
      Notes what was given, for Qt's
      'QSGRenderContext::FontKey::FontKey(const QSGRenderContext::FontKey
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendercontext-fontkey.html#FontKey

      Parameters
      ----------

      other : QSGRenderContext.FontKey
        Passed on as a value: Qt reads the C++ QSGRenderContext::FontKey,
        which stays Python's own.
      """
      #  QSGRenderContext::FontKey::FontKey(const QSGRenderContext::FontKey
      #      &other)
      self._noteCreation(QSGRenderContext.FontKey, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN16QSGRenderContext7FontKeyC1ERKS0_',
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

  class InitParams(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGRenderContext::InitParams: a plain Python object
    standing in front of one C++ QSGRenderContext::InitParams.

    C++ hands a QSGRenderContext::InitParams around as a copy, so every C++
    QSGRenderContext::InitParams behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGRenderContext::InitParams yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGRenderContext::InitParams::~InitParams()': the destructor:
      Python removes its C++ QSGRenderContext::InitParams by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGRenderContext::InitParams is created at the first use, not
      by 'QSGRenderContext::InitParams(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGRenderContext::InitParams back gives a copy the
      ritual made for Python, in a new cute QSGRenderContext::InitParams.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGRenderContext::InitParams'

    #  Qt's '~QSGRenderContext::InitParams()'. Naming it makes this a value
    #  class: Python owns every C++ QSGRenderContext::InitParams behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGRenderContext10InitParamsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InitParams:
      """
      Gives a new QSGRenderContext::InitParams made by Qt's copy constructor:
      a C++ QSGRenderContext::InitParams of its own, which Python owns,
      holding what this one holds.
      """
      return QSGRenderContext.InitParams(self)

    def __deepcopy__(self, memo: dict) -> InitParams:
      """As '__copy__': C++ copies a QSGRenderContext::InitParams whole."""
      return QSGRenderContext.InitParams(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGRenderContext::InitParams::InitParams()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendercontext-initparams.html#InitParams
      """
      #  QSGRenderContext::InitParams::InitParams()
      self._noteCreation(
          QSGRenderContext.InitParams, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGRenderContext10InitParamsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGRenderContext.InitParams) -> None:
      """
      Notes what was given, for Qt's
      'QSGRenderContext::InitParams::InitParams(const
      QSGRenderContext::InitParams &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendercontext-initparams.html#InitParams

      Parameters
      ----------

      other : QSGRenderContext.InitParams
        Passed on as a value: Qt reads the C++ QSGRenderContext::InitParams,
        which stays Python's own.
      """
      #  QSGRenderContext::InitParams::InitParams(const
      #      QSGRenderContext::InitParams &other)
      self._noteCreation(
          QSGRenderContext.InitParams, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGRenderContext10InitParamsC1ERKS0_',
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

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSGRenderContext::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSGRenderContext::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGRenderContext2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRenderContext'
  #  The signals Qt declares in QSGRenderContext, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'initialized', 'invalidated', 'releaseCachedResourcesRequested',
  )

  #  What C++ makes a QSGRenderContext of, unasked, where a QSGRenderContext
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSGRenderContext is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGContext',)

  #  A C++ QSGRenderContext Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRenderContext'

  #  The functions Qt calls itself that QSGRenderContext is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'isValid': (
          ('_ZNK16QSGRenderContext7isValidEv',
           ('bool', 'number', ''),
           ()),
      ),
      'initialize': (
          ('_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGRenderContext.InitParams'),
           )),
      ),
      'invalidate': (
          ('_ZN16QSGRenderContext10invalidateEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'prepareSync': (
          ('_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQu'
           'ickGraphicsConfiguration',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('address', 'address', 'QtGui:QRhiCommandBuffer'),
               ('address', 'value', 'QtQuick:QQuickGraphicsConfiguration'),
           )),
      ),
      'beginNextFrame': (
          ('_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGRend'
           'erTargetPFvPvES7_S5_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGRenderer'),
               ('address', 'value', 'QtQuick:QSGRenderTarget'),
               ('address', 'memory', ''),
               ('address', 'memory', ''),
               ('address', 'memory', ''),
           )),
      ),
      'renderNextFrame': (
          ('_ZN16QSGRenderContext15renderNextFrameEP11QSGRenderer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGRenderer'),
           )),
      ),
      'endNextFrame': (
          ('_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGRenderer'),
           )),
      ),
      'endSync': (
          ('_ZN16QSGRenderContext7endSyncEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'preprocess': (
          ('_ZN16QSGRenderContext10preprocessEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'invalidateGlyphCaches': (
          ('_ZN16QSGRenderContext21invalidateGlyphCachesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'flushGlyphCaches': (
          ('_ZN16QSGRenderContext16flushGlyphCachesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'distanceFieldGlyphCache': (
          ('_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRawFonti',
           ('address', 'address', 'QtQuick:QSGDistanceFieldGlyphCache'),
           (
               ('address', 'value', 'QtGui:QRawFont'),
               ('int', 'number', ''),
           )),
      ),
      'curveGlyphAtlas': (
          ('_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont',
           ('address', 'address', 'QtQuick:QSGCurveGlyphAtlas'),
           (
               ('address', 'value', 'QtGui:QRawFont'),
           )),
      ),
      'createTexture': (
          ('_ZNK16QSGRenderContext13createTextureERK6QImagej',
           ('address', 'address', 'QtQuick:QSGTexture'),
           (
               ('address', 'value', 'QtGui:QImage'),
               ('unsigned int', 'number', ''),
           )),
      ),
      'createRenderer': (
          ('_ZN16QSGRenderContext14createRendererEN20QSGRendererInterface10'
           'RenderModeE',
           ('address', 'address', 'QtQuick:QSGRenderer'),
           (
               ('int', 'enum', 'QtQuick:QSGRendererInterface.RenderMode'),
           )),
      ),
      'compressedTextureForFactory': (
          ('_ZNK16QSGRenderContext27compressedTextureForFactoryEPK27QSGComp'
           'ressedTextureFactory',
           ('address', 'address', 'QtQuick:QSGTexture'),
           (
               ('address', 'address', 'QtQuick:QSGCompressedTextureFactory'),
           )),
      ),
      'maxTextureSize': (
          ('_ZNK16QSGRenderContext14maxTextureSizeEv',
           ('int', 'number', ''),
           ()),
      ),
      'rhi': (
          ('_ZNK16QSGRenderContext3rhiEv',
           ('address', 'address', 'QtGui:QRhi'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRenderContext, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sg = Field()
  m_textures = Field()
  m_texturesToDelete = Field()
  m_staleGlyphCaches = Field()
  m_fontEnginesToClean = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sg.GET
  def _getM_sg(self) -> Optional[QSGContext]:
    """
    Reads Qt's data member 'QPointer<QSGContext> QSGRenderContext::m_sg'.
    """
    #  reads the data member QPointer<QSGContext> QSGRenderContext::m_sg
    address = self.uglySide.call('ritual_get_16QSGRenderContext4m_sg')
    from . import QSGContext
    return QSGContext._cuteAt(address)

  @m_textures.GET
  def _getM_textures(self) -> QHash[QObject, QSGTexture]:
    """
    Reads Qt's data member 'QHash<QObject *, QSGTexture *>
    QSGRenderContext::m_textures' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGRenderContext. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QObject *, QSGTexture *>
    #      QSGRenderContext::m_textures
    address = self.uglySide.call('ritual_get_16QSGRenderContext10m_textures')
    from . import QSGTexture
    return QHash[QObject, QSGTexture]._cuteInside(address, self)

  @m_texturesToDelete.GET
  def _getM_texturesToDelete(self) -> QSet[QSGTexture]:
    """
    Reads Qt's data member 'QSet<QSGTexture *>
    QSGRenderContext::m_texturesToDelete' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGRenderContext. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSGTexture *>
    #      QSGRenderContext::m_texturesToDelete
    address = self.uglySide.call(
        'ritual_get_16QSGRenderContext18m_texturesToDelete',
    )
    from . import QSGTexture
    return QSet[QSGTexture]._cuteInside(address, self)

  @m_staleGlyphCaches.GET
  def _getM_staleGlyphCaches(self) -> QList[QSGDistanceFieldGlyphCache]:
    """
    Reads Qt's data member 'QList<QSGDistanceFieldGlyphCache *>
    QSGRenderContext::m_staleGlyphCaches' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGRenderContext. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSGDistanceFieldGlyphCache *>
    #      QSGRenderContext::m_staleGlyphCaches
    address = self.uglySide.call(
        'ritual_get_16QSGRenderContext18m_staleGlyphCaches',
    )
    from . import QSGDistanceFieldGlyphCache
    return QList[QSGDistanceFieldGlyphCache]._cuteInside(address, self)

  @m_fontEnginesToClean.GET
  def _getM_fontEnginesToClean(self) -> QHash[QFontEngine, int]:
    """
    Reads Qt's data member 'QHash<QFontEngine *, int>
    QSGRenderContext::m_fontEnginesToClean' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGRenderContext. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QFontEngine *, int>
    #      QSGRenderContext::m_fontEnginesToClean
    address = self.uglySide.call(
        'ritual_get_16QSGRenderContext20m_fontEnginesToClean',
    )
    from ..QtGui import QFontEngine
    return QHash[QFontEngine, int]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGRenderContext::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGRenderContext::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGRenderContext10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sceneGraphContext(self) -> Optional[QSGContext]:
    """
    Calls Qt's 'QSGContext *QSGRenderContext::sceneGraphContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#sceneGraphContext

    Returns
    -------

    Optional[QSGContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGContext *QSGRenderContext::sceneGraphContext() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGRenderContext17sceneGraphContextEv',
    )
    from . import QSGContext
    return QSGContext._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSGRenderContext::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#isValid
    """
    #  bool QSGRenderContext::isValid() const
    ritual = 'ritual_ZNK16QSGRenderContext7isValidEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGRenderContext7isValidEv'
    return self.uglySide.call(ritual)

  @overload(QImage, int)
  @abstract
  def createTexture(self, image: QImage, flags: int) -> Optional[QSGTexture]:
    """
    Qt's 'QSGTexture *QSGRenderContext::createTexture(const QImage &image,
    uint flags) const', an abstract method: a class built on QSGRenderContext
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#createTexture

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : int
      Passed on as it is.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QSGCompressedTextureFactory)
  @overload(NoneType)
  def compressedTextureForFactory(
      self,
      a0: Optional[QSGCompressedTextureFactory],
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QSGRenderContext::compressedTextureForFactory(const
    QSGCompressedTextureFactory *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#compressedTextureForFactory

    Parameters
    ----------

    a0 : Optional[QSGCompressedTextureFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGRenderContext::compressedTextureForFactory(const
    #      QSGCompressedTextureFactory *a0) const
    ritual = (
        'ritual_ZNK16QSGRenderContext27compressedTextureForFactoryEPK27QSGC'
        'ompressedTextureFactory')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QSGRenderContext27compressedTextureForFactoryEPK'
          '27QSGCompressedTextureFactory')
    address = self.uglySide.call(ritual, self._addressOf(a0))
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @abstract
  def maxTextureSize(self) -> int:
    """
    Qt's 'int QSGRenderContext::maxTextureSize() const', an abstract method:
    a class built on QSGRenderContext writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#maxTextureSize
    """

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QSGRenderContext::rhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QSGRenderContext::rhi() const
    ritual = 'ritual_ZNK16QSGRenderContext3rhiEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGRenderContext3rhiEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textures.SET
  def _setM_textures(self, value: QHash[QObject, QSGTexture]) -> None:
    """
    Writes Qt's data member 'QHash<QObject *, QSGTexture *>
    QSGRenderContext::m_textures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGTexture
    if isinstance(value, (list, tuple)):
      value = QHash[QObject, QSGTexture](value)
    if not isinstance(value, QHash[QObject, QSGTexture]):
      raise TypeException('m_textures', value, QHash[QObject, QSGTexture])
    #  writes the data member QHash<QObject *, QSGTexture *>
    #      QSGRenderContext::m_textures
    self.uglySide.call(
        'ritual_set_16QSGRenderContext10m_textures', self._valueOf(value),
    )

  @m_texturesToDelete.SET
  def _setM_texturesToDelete(self, value: QSet[QSGTexture]) -> None:
    """
    Writes Qt's data member 'QSet<QSGTexture *>
    QSGRenderContext::m_texturesToDelete'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGTexture
    if isinstance(value, (list, tuple)):
      value = QSet[QSGTexture](value)
    if not isinstance(value, QSet[QSGTexture]):
      raise TypeException('m_texturesToDelete', value, QSet[QSGTexture])
    #  writes the data member QSet<QSGTexture *>
    #      QSGRenderContext::m_texturesToDelete
    self.uglySide.call(
        'ritual_set_16QSGRenderContext18m_texturesToDelete',
        self._valueOf(value),
    )

  @m_staleGlyphCaches.SET
  def _setM_staleGlyphCaches(
      self,
      value: QList[QSGDistanceFieldGlyphCache],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSGDistanceFieldGlyphCache *>
    QSGRenderContext::m_staleGlyphCaches'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGDistanceFieldGlyphCache
    if isinstance(value, (list, tuple)):
      value = QList[QSGDistanceFieldGlyphCache](value)
    if not isinstance(value, QList[QSGDistanceFieldGlyphCache]):
      raise TypeException(
          'm_staleGlyphCaches', value, QList[QSGDistanceFieldGlyphCache])
    #  writes the data member QList<QSGDistanceFieldGlyphCache *>
    #      QSGRenderContext::m_staleGlyphCaches
    self.uglySide.call(
        'ritual_set_16QSGRenderContext18m_staleGlyphCaches',
        self._valueOf(value),
    )

  @m_fontEnginesToClean.SET
  def _setM_fontEnginesToClean(self, value: QHash[QFontEngine, int]) -> None:
    """
    Writes Qt's data member 'QHash<QFontEngine *, int>
    QSGRenderContext::m_fontEnginesToClean'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QFontEngine
    if isinstance(value, (list, tuple)):
      value = QHash[QFontEngine, int](value)
    if not isinstance(value, QHash[QFontEngine, int]):
      raise TypeException(
          'm_fontEnginesToClean', value, QHash[QFontEngine, int])
    #  writes the data member QHash<QFontEngine *, int>
    #      QSGRenderContext::m_fontEnginesToClean
    self.uglySide.call(
        'ritual_set_16QSGRenderContext20m_fontEnginesToClean',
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

  @overload(QSGContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QSGContext]) -> None:
    """
    Notes what was given, for Qt's
    'QSGRenderContext::QSGRenderContext(QSGContext *context)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#QSGRenderContext

    Parameters
    ----------

    context : Optional[QSGContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGRenderContext::QSGRenderContext(QSGContext *context)
    self._noteCreation(QSGRenderContext, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGRenderContextC1EP10QSGContext',
        self._addressOf(context),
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

  @overload(InitParams)
  @overload(NoneType)
  def initialize(self, params: Optional[InitParams]) -> None:
    """
    Calls Qt's 'void QSGRenderContext::initialize(const InitParams *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#initialize

    Parameters
    ----------

    params : Optional[InitParams]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderContext::initialize(const InitParams *params)
    ritual = 'ritual_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE')
    self.uglySide.call(ritual, self._addressOf(params))

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#invalidate
    """
    #  void QSGRenderContext::invalidate()
    ritual = 'ritual_ZN16QSGRenderContext10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext10invalidateEv'
    self.uglySide.call(ritual)

  @overload(float, QRhiCommandBuffer, QQuickGraphicsConfiguration)
  @overload(float, NoneType, QQuickGraphicsConfiguration)
  def prepareSync(
      self,
      devicePixelRatio: float,
      cb: Optional[QRhiCommandBuffer],
      config: QQuickGraphicsConfiguration,
  ) -> None:
    """
    Calls Qt's 'void QSGRenderContext::prepareSync(qreal devicePixelRatio,
    QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#prepareSync

    Parameters
    ----------

    devicePixelRatio : float
      Passed on as it is.

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    config : QQuickGraphicsConfiguration
      Passed on as a value: Qt reads the C++ QQuickGraphicsConfiguration,
      which stays Python's own.
    """
    #  void QSGRenderContext::prepareSync(qreal devicePixelRatio,
    #      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
    ritual = (
        'ritual_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27'
        'QQuickGraphicsConfiguration')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBuff'
          'erRK27QQuickGraphicsConfiguration')
    self.uglySide.call(
        ritual, devicePixelRatio, self._addressOf(cb), self._valueOf(config),
    )

  @overload(QSGRenderer, QSGRenderTarget, int, int, object)
  @overload(QSGRenderer, QSGRenderTarget, int, NoneType, object)
  @overload(QSGRenderer, QSGRenderTarget, NoneType, int, object)
  @overload(QSGRenderer, QSGRenderTarget, NoneType, NoneType, object)
  @overload(NoneType, QSGRenderTarget, int, int, object)
  @overload(NoneType, QSGRenderTarget, int, NoneType, object)
  @overload(NoneType, QSGRenderTarget, NoneType, int, object)
  @overload(NoneType, QSGRenderTarget, NoneType, NoneType, object)
  def beginNextFrame(
      self,
      renderer: Optional[QSGRenderer],
      renderTarget: QSGRenderTarget,
      mainPassRecordingStart: Optional[int],
      mainPassRecordingEnd: Optional[int],
      callbackUserData: object,
  ) -> None:
    """
    Calls Qt's 'void QSGRenderContext::beginNextFrame(QSGRenderer *renderer,
    const QSGRenderTarget &renderTarget, RenderPassCallback
    mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
    *callbackUserData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#beginNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderTarget : QSGRenderTarget
      Passed on as a value: Qt reads the C++ QSGRenderTarget, which stays
      Python's own.

    mainPassRecordingStart : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    mainPassRecordingEnd : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    callbackUserData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSGRenderContext::beginNextFrame(QSGRenderer *renderer, const
    #      QSGRenderTarget &renderTarget, RenderPassCallback
    #      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd,
    #      void *callbackUserData)
    callbackUserData = self._memoryOf(callbackUserData, None, True)
    ritual = (
        'ritual_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGR'
        'enderTargetPFvPvES7_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK'
          '15QSGRenderTargetPFvPvES7_S5_')
    self.uglySide.call(
        ritual,
        self._addressOf(renderer), self._valueOf(renderTarget),
        mainPassRecordingStart, mainPassRecordingEnd, callbackUserData[0],
    )

  @overload(QSGRenderer)
  @overload(NoneType)
  @abstract
  def renderNextFrame(self, renderer: Optional[QSGRenderer]) -> None:
    """
    Qt's 'void QSGRenderContext::renderNextFrame(QSGRenderer *renderer)', an
    abstract method: a class built on QSGRenderContext writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#renderNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QSGRenderer)
  @overload(NoneType)
  def endNextFrame(self, renderer: Optional[QSGRenderer]) -> None:
    """
    Calls Qt's 'void QSGRenderContext::endNextFrame(QSGRenderer *renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#endNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderContext::endNextFrame(QSGRenderer *renderer)
    ritual = 'ritual_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer'
    self.uglySide.call(ritual, self._addressOf(renderer))

  def endSync(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::endSync()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#endSync
    """
    #  void QSGRenderContext::endSync()
    ritual = 'ritual_ZN16QSGRenderContext7endSyncEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext7endSyncEv'
    self.uglySide.call(ritual)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::preprocess()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#preprocess
    """
    #  void QSGRenderContext::preprocess()
    ritual = 'ritual_ZN16QSGRenderContext10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext10preprocessEv'
    self.uglySide.call(ritual)

  def invalidateGlyphCaches(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::invalidateGlyphCaches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#invalidateGlyphCaches
    """
    #  void QSGRenderContext::invalidateGlyphCaches()
    ritual = 'ritual_ZN16QSGRenderContext21invalidateGlyphCachesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext21invalidateGlyphCachesEv'
    self.uglySide.call(ritual)

  def flushGlyphCaches(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::flushGlyphCaches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#flushGlyphCaches
    """
    #  void QSGRenderContext::flushGlyphCaches()
    ritual = 'ritual_ZN16QSGRenderContext16flushGlyphCachesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext16flushGlyphCachesEv'
    self.uglySide.call(ritual)

  @overload(QRawFont, int)
  def distanceFieldGlyphCache(
      self,
      font: QRawFont,
      renderTypeQuality: int,
  ) -> Optional[QSGDistanceFieldGlyphCache]:
    """
    Calls Qt's 'QSGDistanceFieldGlyphCache
    *QSGRenderContext::distanceFieldGlyphCache(const QRawFont &font, int
    renderTypeQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#distanceFieldGlyphCache

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    renderTypeQuality : int
      Passed on as it is.

    Returns
    -------

    Optional[QSGDistanceFieldGlyphCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGDistanceFieldGlyphCache
    #      *QSGRenderContext::distanceFieldGlyphCache(const QRawFont &font,
    #      int renderTypeQuality)
    ritual = (
        'ritual_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRawFonti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRaw'
          'Fonti')
    address = self.uglySide.call(
        ritual, self._valueOf(font), renderTypeQuality,
    )
    from . import QSGDistanceFieldGlyphCache
    return QSGDistanceFieldGlyphCache._cuteAt(address)

  @overload(QRawFont)
  def curveGlyphAtlas(self, font: QRawFont) -> Optional[QSGCurveGlyphAtlas]:
    """
    Calls Qt's 'QSGCurveGlyphAtlas *QSGRenderContext::curveGlyphAtlas(const
    QRawFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#curveGlyphAtlas

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    Returns
    -------

    Optional[QSGCurveGlyphAtlas]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGCurveGlyphAtlas *QSGRenderContext::curveGlyphAtlas(const QRawFont
    #      &font)
    ritual = 'ritual_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont'
    address = self.uglySide.call(ritual, self._valueOf(font))
    from . import QSGCurveGlyphAtlas
    return QSGCurveGlyphAtlas._cuteAt(address)

  @overload(QQuickTextureFactory, QQuickWindow)
  @overload(QQuickTextureFactory, NoneType)
  @overload(NoneType, QQuickWindow)
  @overload(NoneType, NoneType)
  def textureForFactory(
      self,
      factory: Optional[QQuickTextureFactory],
      window: Optional[QQuickWindow],
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QSGRenderContext::textureForFactory(QQuickTextureFactory *factory,
    QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#textureForFactory

    Parameters
    ----------

    factory : Optional[QQuickTextureFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGRenderContext::textureForFactory(QQuickTextureFactory
    #      *factory, QQuickWindow *window)
    address = self.uglySide.call(
        'ritual_ZN16QSGRenderContext17textureForFactoryEP20QQuickTextureFac'
        'toryP12QQuickWindow',
        self._addressOf(factory), self._addressOf(window),
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @overload(QSGRendererInterface.RenderMode)
  @abstract
  def createRenderer(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGRenderer]:
    """
    Qt's 'QSGRenderer
    *QSGRenderContext::createRenderer(QSGRendererInterface::RenderMode
    renderMode)', an abstract method: a class built on QSGRenderContext
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#createRenderer

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QFontEngine)
  @overload(NoneType)
  def unregisterFontengineForCleanup(
      self,
      engine: Optional[QFontEngine],
  ) -> None:
    """
    Calls Qt's 'void
    QSGRenderContext::unregisterFontengineForCleanup(QFontEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html

    Parameters
    ----------

    engine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderContext::unregisterFontengineForCleanup(QFontEngine
    #      *engine)
    self.uglySide.call(
        'ritual_ZN16QSGRenderContext30unregisterFontengineForCleanupEP11QFo'
        'ntEngine',
        self._addressOf(engine),
    )

  @overload(QFontEngine)
  @overload(NoneType)
  def registerFontengineForCleanup(
      self,
      engine: Optional[QFontEngine],
  ) -> None:
    """
    Calls Qt's 'void
    QSGRenderContext::registerFontengineForCleanup(QFontEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#registerFontengineForCleanup

    Parameters
    ----------

    engine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderContext::registerFontengineForCleanup(QFontEngine
    #      *engine)
    self.uglySide.call(
        'ritual_ZN16QSGRenderContext28registerFontengineForCleanupEP11QFont'
        'Engine',
        self._addressOf(engine),
    )

  def initialized(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::initialized()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#initialized
    """
    #  void QSGRenderContext::initialized()
    self.uglySide.call('ritual_ZN16QSGRenderContext11initializedEv')

  def invalidated(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::invalidated()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendercontext.html#invalidated
    """
    #  void QSGRenderContext::invalidated()
    self.uglySide.call('ritual_ZN16QSGRenderContext11invalidatedEv')

  def releaseCachedResourcesRequested(self) -> None:
    """
    Calls Qt's 'void QSGRenderContext::releaseCachedResourcesRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html
    """
    #  void QSGRenderContext::releaseCachedResourcesRequested()
    self.uglySide.call(
        'ritual_ZN16QSGRenderContext31releaseCachedResourcesRequestedEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def textureFactoryDestroyed(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QSGRenderContext::textureFactoryDestroyed(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendercontext.html#textureFactoryDestroyed

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderContext::textureFactoryDestroyed(QObject *o)
    self.uglySide.call(
        'ritual_ZN16QSGRenderContext23textureFactoryDestroyedEP7QObject',
        self._addressOf(o, 'QObject'),
    )


#  Qt's 'QSet<QSGRenderContext *>': the set of QSGRenderContext, which
#  'QSet[QSGRenderContext]' gives. It is made here, so that there is one as
#  soon as there can be a QSGRenderContext.
QSet.createSpecialization(
    QSGRenderContext, 'address',
    make='ritual_qset_make_QSGRenderContext_ptr',
    add='ritual_qset_add_QSGRenderContext_ptr',
    size='ritual_qset_size_QSGRenderContext_ptr',
    at='ritual_qset_at_QSGRenderContext_ptr',
    drop='ritual_qset_drop_QSGRenderContext_ptr',
)
