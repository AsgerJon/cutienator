"""
QSGDefaultRenderContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultrendercontext_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDefaultRenderContext to be private: it declares the class in a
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
from ..QtCore import QSet
from ..QtGui import QShader
from . import QSGRenderContext, QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QSize
  from ..QtGui import QImage, QRawFont, QRhi, QRhiCommandBuffer
  from ..QtGui import QRhiRenderPassDescriptor, QRhiResourceUpdateBatch
  from ..QtGui import QRhiTexture
  from . import QQuickGraphicsConfiguration, QSGCompressedTextureFactory
  from . import QSGContext, QSGCurveGlyphAtlas, QSGDepthStencilBuffer
  from . import QSGDistanceFieldGlyphCache, QSGMaterialShader
  from . import QSGRenderTarget, QSGRenderer, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QQuickGraphicsConfiguration = WAIT['QQuickGraphicsConfiguration']
  QRawFont = WAIT['QRawFont']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiTexture = WAIT['QRhiTexture']
  QSGCompressedTextureFactory = WAIT['QSGCompressedTextureFactory']
  QSGContext = WAIT['QSGContext']
  QSGDepthStencilBuffer = WAIT['QSGDepthStencilBuffer']
  QSGMaterialShader = WAIT['QSGMaterialShader']
  QSGRenderTarget = WAIT['QSGRenderTarget']
  QSGRenderer = WAIT['QSGRenderer']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDefaultRenderContext(QSGRenderContext):
  """
  The cute side of Qt's QSGDefaultRenderContext: a plain Python object
  standing in front of one C++ QSGDefaultRenderContext.

  It is built on the cute 'QSGRenderContext', as Qt's QSGDefaultRenderContext
  is built on Qt's QSGRenderContext, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDefaultRenderContext that has a ritual and that
  Python can call so far, 31 names in all: 'metaObject', 'tr', 'rhi',
  'isValid', 'initialize', 'invalidate', 'prepareSync', 'beginNextFrame',
  'renderNextFrame', 'endNextFrame', 'preprocess', 'invalidateGlyphCaches',
  'flushGlyphCaches', 'distanceFieldGlyphCache', 'curveGlyphAtlas',
  'createTexture', 'createRenderer', 'compressedTextureForFactory',
  'initializeRhiShader', 'maxTextureSize', 'useDepthBufferFor2D',
  'msaaSampleCount', 'currentFrameCommandBuffer', 'currentFrameRenderPass',
  'currentDevicePixelRatio', 'maybeGlyphCacheResourceUpdates',
  'glyphCacheResourceUpdates', 'deferredReleaseGlyphCacheTexture',
  'resetGlyphCacheResources', 'getDepthStencilBuffer',
  'addDepthStencilBuffer'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSGDefaultRenderContext that Python
  can read are attributes, 10 in all: 'm_initParams', 'm_rhi',
  'm_maxTextureSize', 'm_rhiAtlasManager', 'm_currentFrameCommandBuffer',
  'm_currentFrameRenderPass', 'm_currentDevicePixelRatio',
  'm_useDepthBufferFor2D', 'm_glyphCacheResourceUpdates',
  'm_pendingGlyphCacheTextures'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGDefaultRenderContext::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSGDefaultRenderContext::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'reads the data member QHash<FontKey, QSGCurveGlyphAtlas *>
    QSGDefaultRenderContext::m_curveGlyphAtlases': a map of
    'QHash<QSGRenderContext::FontKey, QSGCurveGlyphAtlas *>', whose class has
    no rituals of that map, so its cute class makes no kind of map of it.

  What has no ritual
  ------------------

  2 of the 36 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGDefaultRenderContext is created at the first use, not by
    'QSGDefaultRenderContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDefaultRenderContext.
  - Qt tells when it has removed the C++ QSGDefaultRenderContext. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QSGDefaultRenderContext, each a class in
  #  here as in C++.

  class InitParams(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDefaultRenderContext::InitParams: a plain Python
    object standing in front of one C++ QSGDefaultRenderContext::InitParams.

    C++ hands a QSGDefaultRenderContext::InitParams around as a copy, so
    every C++ QSGDefaultRenderContext::InitParams behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGDefaultRenderContext::InitParams yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDefaultRenderContext::InitParams that Python can read are attributes,
    5 in all: 'sType', 'rhi', 'sampleCount', 'initialSurfacePixelSize',
    'maybeSurface'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDefaultRenderContext::InitParams::~InitParams()': the
      destructor: Python removes its C++ QSGDefaultRenderContext::InitParams
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGDefaultRenderContext::InitParams is created at the first
      use, not by 'QSGDefaultRenderContext::InitParams(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDefaultRenderContext::InitParams back gives a
      copy the ritual made for Python, in a new cute
      QSGDefaultRenderContext::InitParams.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDefaultRenderContext::InitParams'

    #  Qt's '~QSGDefaultRenderContext::InitParams()'. Naming it makes this a
    #  value class: Python owns every C++ QSGDefaultRenderContext::InitParams
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QSGDefaultRenderContext10InitParamsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDefaultRenderContext::InitParams, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    sType = Field()
    rhi = Field()
    sampleCount = Field()
    initialSurfacePixelSize = Field()
    maybeSurface = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sType.GET
    def _getSType(self) -> int:
      """
      Reads Qt's data member 'int
      QSGDefaultRenderContext::InitParams::sType'.
      """
      #  reads the data member int QSGDefaultRenderContext::InitParams::sType
      return self.uglySide.call(
          'ritual_get_23QSGDefaultRenderContext10InitParams5sType',
      )

    @rhi.GET
    def _getRhi(self) -> Optional[QRhi]:
      """
      Reads Qt's data member 'QRhi *
      QSGDefaultRenderContext::InitParams::rhi'.
      """
      #  reads the data member QRhi *
      #      QSGDefaultRenderContext::InitParams::rhi
      address = self.uglySide.call(
          'ritual_get_23QSGDefaultRenderContext10InitParams3rhi',
      )
      from ..QtGui import QRhi
      return QRhi._cuteAt(address)

    @sampleCount.GET
    def _getSampleCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSGDefaultRenderContext::InitParams::sampleCount'.
      """
      #  reads the data member int
      #      QSGDefaultRenderContext::InitParams::sampleCount
      return self.uglySide.call(
          'ritual_get_23QSGDefaultRenderContext10InitParams11sampleCount',
      )

    @initialSurfacePixelSize.GET
    def _getInitialSurfacePixelSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSGDefaultRenderContext::InitParams. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize
      address = self.uglySide.call(
          'ritual_get_23QSGDefaultRenderContext10InitParams23initialSurface'
          'PixelSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @maybeSurface.GET
    def _getMaybeSurface(self) -> Optional[QSurface]:
      """
      Reads Qt's data member 'QSurface *
      QSGDefaultRenderContext::InitParams::maybeSurface'.
      """
      #  reads the data member QSurface *
      #      QSGDefaultRenderContext::InitParams::maybeSurface
      address = self.uglySide.call(
          'ritual_get_23QSGDefaultRenderContext10InitParams12maybeSurface',
      )
      from ..QtGui import QSurface
      return QSurface._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sType.SET
    def _setSType(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGDefaultRenderContext::InitParams::sType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sType', value, int)
      #  writes the data member int
      #      QSGDefaultRenderContext::InitParams::sType
      self.uglySide.call(
          'ritual_set_23QSGDefaultRenderContext10InitParams5sType', value,
      )

    @rhi.SET
    def _setRhi(self, value: QRhi) -> None:
      """
      Writes Qt's data member 'QRhi *
      QSGDefaultRenderContext::InitParams::rhi'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhi
      if not isinstance(value, (QRhi, NoneType)):
        raise TypeException('rhi', value, QRhi, NoneType)
      #  writes the data member QRhi *
      #      QSGDefaultRenderContext::InitParams::rhi
      self.uglySide.call(
          'ritual_set_23QSGDefaultRenderContext10InitParams3rhi',
          self._addressOf(value),
      )

    @sampleCount.SET
    def _setSampleCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGDefaultRenderContext::InitParams::sampleCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sampleCount', value, int)
      #  writes the data member int
      #      QSGDefaultRenderContext::InitParams::sampleCount
      self.uglySide.call(
          'ritual_set_23QSGDefaultRenderContext10InitParams11sampleCount',
          value,
      )

    @initialSurfacePixelSize.SET
    def _setInitialSurfacePixelSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('initialSurfacePixelSize', value, QSize)
      #  writes the data member QSize
      #      QSGDefaultRenderContext::InitParams::initialSurfacePixelSize
      self.uglySide.call(
          'ritual_set_23QSGDefaultRenderContext10InitParams23initialSurface'
          'PixelSize',
          self._valueOf(value),
      )

    @maybeSurface.SET
    def _setMaybeSurface(self, value: QSurface) -> None:
      """
      Writes Qt's data member 'QSurface *
      QSGDefaultRenderContext::InitParams::maybeSurface'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QSurface
      if not isinstance(value, (QSurface, NoneType)):
        raise TypeException('maybeSurface', value, QSurface, NoneType)
      #  writes the data member QSurface *
      #      QSGDefaultRenderContext::InitParams::maybeSurface
      self.uglySide.call(
          'ritual_set_23QSGDefaultRenderContext10InitParams12maybeSurface',
          self._addressOf(value, 'QSurface'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InitParams:
      """
      Gives a new QSGDefaultRenderContext::InitParams made by Qt's copy
      constructor: a C++ QSGDefaultRenderContext::InitParams of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDefaultRenderContext.InitParams(self)

    def __deepcopy__(self, memo: dict) -> InitParams:
      """As '__copy__': C++ copies a QSGDefaultRenderContext::InitParams whole."""
      return QSGDefaultRenderContext.InitParams(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDefaultRenderContext::InitParams::InitParams()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdefaultrendercontext-initparams.html
      """
      #  QSGDefaultRenderContext::InitParams::InitParams()
      self._noteCreation(
          QSGDefaultRenderContext.InitParams, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN23QSGDefaultRenderContext10InitParamsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDefaultRenderContext.InitParams) -> None:
      """
      Notes what was given, for Qt's
      'QSGDefaultRenderContext::InitParams::InitParams(const
      QSGDefaultRenderContext::InitParams &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdefaultrendercontext-initparams.html

      Parameters
      ----------

      other : QSGDefaultRenderContext.InitParams
        Passed on as a value: Qt reads the C++
        QSGDefaultRenderContext::InitParams, which stays Python's own.
      """
      #  QSGDefaultRenderContext::InitParams::InitParams(const
      #      QSGDefaultRenderContext::InitParams &other)
      self._noteCreation(
          QSGDefaultRenderContext.InitParams, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN23QSGDefaultRenderContext10InitParamsC1ERKS0_',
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
    Calls Qt's 'QString QSGDefaultRenderContext::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#tr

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
    #  QString QSGDefaultRenderContext::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QSGDefaultRenderContext2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDefaultRenderContext'

  #  What C++ makes a QSGDefaultRenderContext of, unasked, where a
  #  QSGDefaultRenderContext is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSGDefaultRenderContext is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGContext',)

  #  A C++ QSGDefaultRenderContext Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDefaultRenderContext'

  #  The functions Qt calls itself that QSGDefaultRenderContext is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initializeRhiShader': (
          ('_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17QSGMateria'
           'lShaderN7QShader7VariantE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGMaterialShader'),
               ('int', 'enum', 'QtGui:QShader.Variant'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDefaultRenderContext, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_initParams = Field()
  m_rhi = Field()
  m_maxTextureSize = Field()
  m_rhiAtlasManager = Field()
  m_currentFrameCommandBuffer = Field()
  m_currentFrameRenderPass = Field()
  m_currentDevicePixelRatio = Field()
  m_useDepthBufferFor2D = Field()
  m_glyphCacheResourceUpdates = Field()
  m_pendingGlyphCacheTextures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initParams.GET
  def _getM_initParams(self) -> InitParams:
    """
    Reads Qt's data member 'QSGDefaultRenderContext::InitParams
    QSGDefaultRenderContext::m_initParams' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGDefaultRenderContext. It keeps this object alive while it is held.
    """
    #  reads the data member InitParams QSGDefaultRenderContext::m_initParams
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext12m_initParams',
    )
    return QSGDefaultRenderContext.InitParams._cuteInside(address, self)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGDefaultRenderContext::m_rhi'.
    """
    #  reads the data member QRhi * QSGDefaultRenderContext::m_rhi
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_maxTextureSize.GET
  def _getM_maxTextureSize(self) -> int:
    """
    Reads Qt's data member 'int QSGDefaultRenderContext::m_maxTextureSize'.
    """
    #  reads the data member int QSGDefaultRenderContext::m_maxTextureSize
    return self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext16m_maxTextureSize',
    )

  @m_rhiAtlasManager.GET
  def _getM_rhiAtlasManager(self) -> Optional[QSGRhiAtlasTexture.Manager]:
    """
    Reads Qt's data member 'QSGRhiAtlasTexture::Manager *
    QSGDefaultRenderContext::m_rhiAtlasManager'.
    """
    #  reads the data member QSGRhiAtlasTexture::Manager *
    #      QSGDefaultRenderContext::m_rhiAtlasManager
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext17m_rhiAtlasManager',
    )
    return QSGRhiAtlasTexture.Manager._cuteAt(address)

  @m_currentFrameCommandBuffer.GET
  def _getM_currentFrameCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Reads Qt's data member 'QRhiCommandBuffer *
    QSGDefaultRenderContext::m_currentFrameCommandBuffer'.
    """
    #  reads the data member QRhiCommandBuffer *
    #      QSGDefaultRenderContext::m_currentFrameCommandBuffer
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext27m_currentFrameCommandBuffer',
    )
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @m_currentFrameRenderPass.GET
  def _getM_currentFrameRenderPass(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSGDefaultRenderContext::m_currentFrameRenderPass'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSGDefaultRenderContext::m_currentFrameRenderPass
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext24m_currentFrameRenderPass',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_currentDevicePixelRatio.GET
  def _getM_currentDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGDefaultRenderContext::m_currentDevicePixelRatio'.
    """
    #  reads the data member qreal
    #      QSGDefaultRenderContext::m_currentDevicePixelRatio
    return self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext25m_currentDevicePixelRatio',
    )

  @m_useDepthBufferFor2D.GET
  def _getM_useDepthBufferFor2D(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGDefaultRenderContext::m_useDepthBufferFor2D'.
    """
    #  reads the data member bool
    #      QSGDefaultRenderContext::m_useDepthBufferFor2D
    return self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext21m_useDepthBufferFor2D',
    )

  @m_glyphCacheResourceUpdates.GET
  def _getM_glyphCacheResourceUpdates(
      self,
  ) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QSGDefaultRenderContext::m_glyphCacheResourceUpdates'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QSGDefaultRenderContext::m_glyphCacheResourceUpdates
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext27m_glyphCacheResourceUpdates',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @m_pendingGlyphCacheTextures.GET
  def _getM_pendingGlyphCacheTextures(self) -> QSet[QRhiTexture]:
    """
    Reads Qt's data member 'QSet<QRhiTexture *>
    QSGDefaultRenderContext::m_pendingGlyphCacheTextures' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGDefaultRenderContext. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<QRhiTexture *>
    #      QSGDefaultRenderContext::m_pendingGlyphCacheTextures
    address = self.uglySide.call(
        'ritual_get_23QSGDefaultRenderContext27m_pendingGlyphCacheTextures',
    )
    from ..QtGui import QRhiTexture
    return QSet[QRhiTexture]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGDefaultRenderContext::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGDefaultRenderContext::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QSGDefaultRenderContext::rhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QSGDefaultRenderContext::rhi() const
    ritual = 'ritual_ZNK23QSGDefaultRenderContext3rhiEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGDefaultRenderContext3rhiEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultRenderContext::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#isValid
    """
    #  bool QSGDefaultRenderContext::isValid() const
    ritual = 'ritual_ZNK23QSGDefaultRenderContext7isValidEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGDefaultRenderContext7isValidEv'
    return self.uglySide.call(ritual)

  @overload(QImage, int)
  def createTexture(self, image: QImage, flags: int) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGDefaultRenderContext::createTexture(const
    QImage &image, uint flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#createTexture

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
    #  QSGTexture *QSGDefaultRenderContext::createTexture(const QImage
    #      &image, uint flags) const
    ritual = 'ritual_ZNK23QSGDefaultRenderContext13createTextureERK6QImagej'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QSGDefaultRenderContext13createTextureERK6QImage'
          'j')
    address = self.uglySide.call(ritual, self._valueOf(image), flags)
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @overload(QSGCompressedTextureFactory)
  @overload(NoneType)
  def compressedTextureForFactory(
      self,
      factory: Optional[QSGCompressedTextureFactory],
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QSGDefaultRenderContext::compressedTextureForFactory(const
    QSGCompressedTextureFactory *factory) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Parameters
    ----------

    factory : Optional[QSGCompressedTextureFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGDefaultRenderContext::compressedTextureForFactory(const
    #      QSGCompressedTextureFactory *factory) const
    ritual = (
        'ritual_ZNK23QSGDefaultRenderContext27compressedTextureForFactoryEP'
        'K27QSGCompressedTextureFactory')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QSGDefaultRenderContext27compressedTextureForFac'
          'toryEPK27QSGCompressedTextureFactory')
    address = self.uglySide.call(ritual, self._addressOf(factory))
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QSGDefaultRenderContext::maxTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#maxTextureSize
    """
    #  int QSGDefaultRenderContext::maxTextureSize() const
    ritual = 'ritual_ZNK23QSGDefaultRenderContext14maxTextureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGDefaultRenderContext14maxTextureSizeEv'
    return self.uglySide.call(ritual)

  def useDepthBufferFor2D(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultRenderContext::useDepthBufferFor2D() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#useDepthBufferFor2D
    """
    #  bool QSGDefaultRenderContext::useDepthBufferFor2D() const
    return self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext19useDepthBufferFor2DEv',
    )

  def msaaSampleCount(self) -> int:
    """
    Calls Qt's 'int QSGDefaultRenderContext::msaaSampleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#msaaSampleCount
    """
    #  int QSGDefaultRenderContext::msaaSampleCount() const
    return self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext15msaaSampleCountEv',
    )

  def currentFrameCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer
    *QSGDefaultRenderContext::currentFrameCommandBuffer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiCommandBuffer
    #      *QSGDefaultRenderContext::currentFrameCommandBuffer() const
    address = self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext25currentFrameCommandBufferEv',
    )
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  def currentFrameRenderPass(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QSGDefaultRenderContext::currentFrameRenderPass() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QSGDefaultRenderContext::currentFrameRenderPass() const
    address = self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext22currentFrameRenderPassEv',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def currentDevicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QSGDefaultRenderContext::currentDevicePixelRatio()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html
    """
    #  qreal QSGDefaultRenderContext::currentDevicePixelRatio() const
    return self.uglySide.call(
        'ritual_ZNK23QSGDefaultRenderContext23currentDevicePixelRatioEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initParams.SET
  def _setM_initParams(self, value: InitParams) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext::InitParams
    QSGDefaultRenderContext::m_initParams'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGDefaultRenderContext.InitParams):
      raise TypeException(
          'm_initParams', value, QSGDefaultRenderContext.InitParams)
    #  writes the data member InitParams
    #      QSGDefaultRenderContext::m_initParams
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext12m_initParams',
        self._valueOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGDefaultRenderContext::m_rhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGDefaultRenderContext::m_rhi
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext5m_rhi', self._addressOf(value),
    )

  @m_maxTextureSize.SET
  def _setM_maxTextureSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGDefaultRenderContext::m_maxTextureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureSize', value, int)
    #  writes the data member int QSGDefaultRenderContext::m_maxTextureSize
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext16m_maxTextureSize', value,
    )

  @m_rhiAtlasManager.SET
  def _setM_rhiAtlasManager(self, value: QSGRhiAtlasTexture.Manager) -> None:
    """
    Writes Qt's data member 'QSGRhiAtlasTexture::Manager *
    QSGDefaultRenderContext::m_rhiAtlasManager'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGRhiAtlasTexture.Manager, NoneType)):
      raise TypeException(
          'm_rhiAtlasManager', value, QSGRhiAtlasTexture.Manager, NoneType)
    #  writes the data member QSGRhiAtlasTexture::Manager *
    #      QSGDefaultRenderContext::m_rhiAtlasManager
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext17m_rhiAtlasManager',
        self._addressOf(value),
    )

  @m_currentFrameCommandBuffer.SET
  def _setM_currentFrameCommandBuffer(
      self,
      value: QRhiCommandBuffer,
  ) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer *
    QSGDefaultRenderContext::m_currentFrameCommandBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiCommandBuffer
    if not isinstance(value, (QRhiCommandBuffer, NoneType)):
      raise TypeException(
          'm_currentFrameCommandBuffer', value, QRhiCommandBuffer, NoneType)
    #  writes the data member QRhiCommandBuffer *
    #      QSGDefaultRenderContext::m_currentFrameCommandBuffer
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext27m_currentFrameCommandBuffer',
        self._addressOf(value),
    )

  @m_currentFrameRenderPass.SET
  def _setM_currentFrameRenderPass(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSGDefaultRenderContext::m_currentFrameRenderPass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_currentFrameRenderPass', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSGDefaultRenderContext::m_currentFrameRenderPass
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext24m_currentFrameRenderPass',
        self._addressOf(value),
    )

  @m_currentDevicePixelRatio.SET
  def _setM_currentDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGDefaultRenderContext::m_currentDevicePixelRatio'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_currentDevicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      QSGDefaultRenderContext::m_currentDevicePixelRatio
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext25m_currentDevicePixelRatio',
        value,
    )

  @m_useDepthBufferFor2D.SET
  def _setM_useDepthBufferFor2D(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGDefaultRenderContext::m_useDepthBufferFor2D'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useDepthBufferFor2D', value, bool)
    #  writes the data member bool
    #      QSGDefaultRenderContext::m_useDepthBufferFor2D
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext21m_useDepthBufferFor2D', value,
    )

  @m_glyphCacheResourceUpdates.SET
  def _setM_glyphCacheResourceUpdates(
      self,
      value: QRhiResourceUpdateBatch,
  ) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QSGDefaultRenderContext::m_glyphCacheResourceUpdates'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'm_glyphCacheResourceUpdates', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QSGDefaultRenderContext::m_glyphCacheResourceUpdates
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext27m_glyphCacheResourceUpdates',
        self._addressOf(value),
    )

  @m_pendingGlyphCacheTextures.SET
  def _setM_pendingGlyphCacheTextures(
      self,
      value: QSet[QRhiTexture],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QRhiTexture *>
    QSGDefaultRenderContext::m_pendingGlyphCacheTextures'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiTexture](value)
    if not isinstance(value, QSet[QRhiTexture]):
      raise TypeException(
          'm_pendingGlyphCacheTextures', value, QSet[QRhiTexture])
    #  writes the data member QSet<QRhiTexture *>
    #      QSGDefaultRenderContext::m_pendingGlyphCacheTextures
    self.uglySide.call(
        'ritual_set_23QSGDefaultRenderContext27m_pendingGlyphCacheTextures',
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
    'QSGDefaultRenderContext::QSGDefaultRenderContext(QSGContext *context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Parameters
    ----------

    context : Optional[QSGContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGDefaultRenderContext::QSGDefaultRenderContext(QSGContext *context)
    self._noteCreation(QSGDefaultRenderContext, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QSGDefaultRenderContextC1EP10QSGContext',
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

  @overload(QSGRenderContext.InitParams)
  @overload(NoneType)
  def initialize(
      self,
      params: Optional[QSGRenderContext.InitParams],
  ) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::initialize(const
    QSGRenderContext::InitParams *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#initialize

    Parameters
    ----------

    params : Optional[QSGRenderContext.InitParams]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDefaultRenderContext::initialize(const
    #      QSGRenderContext::InitParams *params)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext10initializeEPKN16QSGRenderConte'
        'xt10InitParamsE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext10initializeEPKN16QSGRende'
          'rContext10InitParamsE')
    self.uglySide.call(ritual, self._addressOf(params))

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#invalidate
    """
    #  void QSGDefaultRenderContext::invalidate()
    ritual = 'ritual_ZN23QSGDefaultRenderContext10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGDefaultRenderContext10invalidateEv'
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
    Calls Qt's 'void QSGDefaultRenderContext::prepareSync(qreal
    devicePixelRatio, QRhiCommandBuffer *cb, const
    QQuickGraphicsConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#prepareSync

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
    #  void QSGDefaultRenderContext::prepareSync(qreal devicePixelRatio,
    #      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext11prepareSyncEdP17QRhiCommandBuf'
        'ferRK27QQuickGraphicsConfiguration')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext11prepareSyncEdP17QRhiComm'
          'andBufferRK27QQuickGraphicsConfiguration')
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
    Calls Qt's 'void QSGDefaultRenderContext::beginNextFrame(QSGRenderer
    *renderer, const QSGRenderTarget &renderTarget, RenderPassCallback
    mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
    *callbackUserData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#beginNextFrame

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
    #  void QSGDefaultRenderContext::beginNextFrame(QSGRenderer *renderer,
    #      const QSGRenderTarget &renderTarget, RenderPassCallback
    #      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd,
    #      void *callbackUserData)
    callbackUserData = self._memoryOf(callbackUserData, None, True)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext14beginNextFrameEP11QSGRendererR'
        'K15QSGRenderTargetPFvPvES7_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext14beginNextFrameEP11QSGRen'
          'dererRK15QSGRenderTargetPFvPvES7_S5_')
    self.uglySide.call(
        ritual,
        self._addressOf(renderer), self._valueOf(renderTarget),
        mainPassRecordingStart, mainPassRecordingEnd, callbackUserData[0],
    )

  @overload(QSGRenderer)
  @overload(NoneType)
  def renderNextFrame(self, renderer: Optional[QSGRenderer]) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::renderNextFrame(QSGRenderer
    *renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#renderNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDefaultRenderContext::renderNextFrame(QSGRenderer *renderer)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext15renderNextFrameEP11QSGRenderer')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext15renderNextFrameEP11QSGRe'
          'nderer')
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(QSGRenderer)
  @overload(NoneType)
  def endNextFrame(self, renderer: Optional[QSGRenderer]) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::endNextFrame(QSGRenderer
    *renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#endNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDefaultRenderContext::endNextFrame(QSGRenderer *renderer)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext12endNextFrameEP11QSGRenderer')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext12endNextFrameEP11QSGRende'
          'rer')
    self.uglySide.call(ritual, self._addressOf(renderer))

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::preprocess()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#preprocess
    """
    #  void QSGDefaultRenderContext::preprocess()
    ritual = 'ritual_ZN23QSGDefaultRenderContext10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGDefaultRenderContext10preprocessEv'
    self.uglySide.call(ritual)

  def invalidateGlyphCaches(self) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::invalidateGlyphCaches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#invalidateGlyphCaches
    """
    #  void QSGDefaultRenderContext::invalidateGlyphCaches()
    ritual = 'ritual_ZN23QSGDefaultRenderContext21invalidateGlyphCachesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext21invalidateGlyphCachesEv')
    self.uglySide.call(ritual)

  def flushGlyphCaches(self) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::flushGlyphCaches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#flushGlyphCaches
    """
    #  void QSGDefaultRenderContext::flushGlyphCaches()
    ritual = 'ritual_ZN23QSGDefaultRenderContext16flushGlyphCachesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGDefaultRenderContext16flushGlyphCachesEv'
    self.uglySide.call(ritual)

  @overload(QRawFont, int)
  def distanceFieldGlyphCache(
      self,
      font: QRawFont,
      renderTypeQuality: int,
  ) -> Optional[QSGDistanceFieldGlyphCache]:
    """
    Calls Qt's 'QSGDistanceFieldGlyphCache
    *QSGDefaultRenderContext::distanceFieldGlyphCache(const QRawFont &font,
    int renderTypeQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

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
    #      *QSGDefaultRenderContext::distanceFieldGlyphCache(const QRawFont
    #      &font, int renderTypeQuality)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext23distanceFieldGlyphCacheERK8QRa'
        'wFonti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext23distanceFieldGlyphCacheE'
          'RK8QRawFonti')
    address = self.uglySide.call(
        ritual, self._valueOf(font), renderTypeQuality,
    )
    from . import QSGDistanceFieldGlyphCache
    return QSGDistanceFieldGlyphCache._cuteAt(address)

  @overload(QRawFont)
  def curveGlyphAtlas(self, font: QRawFont) -> Optional[QSGCurveGlyphAtlas]:
    """
    Calls Qt's 'QSGCurveGlyphAtlas
    *QSGDefaultRenderContext::curveGlyphAtlas(const QRawFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#curveGlyphAtlas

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
    #  QSGCurveGlyphAtlas *QSGDefaultRenderContext::curveGlyphAtlas(const
    #      QRawFont &font)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext15curveGlyphAtlasERK8QRawFont')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext15curveGlyphAtlasERK8QRawF'
          'ont')
    address = self.uglySide.call(ritual, self._valueOf(font))
    from . import QSGCurveGlyphAtlas
    return QSGCurveGlyphAtlas._cuteAt(address)

  @overload()
  @overload(QSGRendererInterface.RenderMode)
  def createRenderer(
      self,
      renderMode: QSGRendererInterface.RenderMode = (
          QSGRendererInterface.RenderMode.RenderMode2D),
  ) -> Optional[QSGRenderer]:
    """
    Calls Qt's 'QSGRenderer
    *QSGDefaultRenderContext::createRenderer(QSGRendererInterface::RenderMode
    renderMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#createRenderer

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number. May be left out, as in Qt: it is then
      QSGRendererInterface.RenderMode.RenderMode2D.

    Returns
    -------

    Optional[QSGRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderer
    #      *QSGDefaultRenderContext::createRenderer(QSGRendererInterface::
    #      RenderMode renderMode)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext14createRendererEN20QSGRendererI'
        'nterface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext14createRendererEN20QSGRen'
          'dererInterface10RenderModeE')
    address = self.uglySide.call(ritual, renderMode.value)
    from . import QSGRenderer
    return QSGRenderer._cuteAt(address)

  @overload(QSGMaterialShader, QShader.Variant)
  @overload(NoneType, QShader.Variant)
  def initializeRhiShader(
      self,
      shader: Optional[QSGMaterialShader],
      shaderVariant: QShader.Variant,
  ) -> None:
    """
    Calls Qt's 'void
    QSGDefaultRenderContext::initializeRhiShader(QSGMaterialShader *shader,
    QShader::Variant shaderVariant)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#initializeRhiShader

    Parameters
    ----------

    shader : Optional[QSGMaterialShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    shaderVariant : QShader.Variant
      Passed on as its number.
    """
    #  void QSGDefaultRenderContext::initializeRhiShader(QSGMaterialShader
    #      *shader, QShader::Variant shaderVariant)
    ritual = (
        'ritual_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17QSGMate'
        'rialShaderN7QShader7VariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17Q'
          'SGMaterialShaderN7QShader7VariantE')
    self.uglySide.call(ritual, self._addressOf(shader), shaderVariant.value)

  def maybeGlyphCacheResourceUpdates(
      self,
  ) -> Optional[QRhiResourceUpdateBatch]:
    """
    Calls Qt's 'QRhiResourceUpdateBatch
    *QSGDefaultRenderContext::maybeGlyphCacheResourceUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Returns
    -------

    Optional[QRhiResourceUpdateBatch]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiResourceUpdateBatch
    #      *QSGDefaultRenderContext::maybeGlyphCacheResourceUpdates()
    address = self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext30maybeGlyphCacheResourceUpdates'
        'Ev',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  def glyphCacheResourceUpdates(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Calls Qt's 'QRhiResourceUpdateBatch
    *QSGDefaultRenderContext::glyphCacheResourceUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Returns
    -------

    Optional[QRhiResourceUpdateBatch]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiResourceUpdateBatch
    #      *QSGDefaultRenderContext::glyphCacheResourceUpdates()
    address = self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext25glyphCacheResourceUpdatesEv',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @overload(QRhiTexture)
  @overload(NoneType)
  def deferredReleaseGlyphCacheTexture(
      self,
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void
    QSGDefaultRenderContext::deferredReleaseGlyphCacheTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDefaultRenderContext::deferredReleaseGlyphCacheTexture(
    #      QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext32deferredReleaseGlyphCacheTextu'
        'reEP11QRhiTexture',
        self._addressOf(texture),
    )

  def resetGlyphCacheResources(self) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::resetGlyphCacheResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html
    """
    #  void QSGDefaultRenderContext::resetGlyphCacheResources()
    self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext24resetGlyphCacheResourcesEv',
    )

  @overload(QSize, int)
  def getDepthStencilBuffer(
      self,
      size: QSize,
      sampleCount: int,
  ) -> Optional[QSGDepthStencilBuffer]:
    """
    Calls Qt's 'QSharedPointer<QSGDepthStencilBuffer>
    QSGDefaultRenderContext::getDepthStencilBuffer(const QSize &size, int
    sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#getDepthStencilBuffer

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is.

    Returns
    -------

    Optional[QSGDepthStencilBuffer]
      The cute object the QSharedPointer<QSGDepthStencilBuffer> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSGDepthStencilBuffer>
    #      QSGDefaultRenderContext::getDepthStencilBuffer(const QSize &size,
    #      int sampleCount)
    address = self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext21getDepthStencilBufferERK5QSize'
        'i',
        self._valueOf(size), sampleCount,
    )
    from . import QSGDepthStencilBuffer
    return QSGDepthStencilBuffer._cuteShared(
        address,
        'QtQuick',
        'QSGDefaultRenderContext__qsp_QSGDepthStencilBuffer')

  @overload(QSGDepthStencilBuffer)
  @overload(NoneType)
  def addDepthStencilBuffer(
      self,
      ds: Optional[QSGDepthStencilBuffer],
  ) -> None:
    """
    Calls Qt's 'void QSGDefaultRenderContext::addDepthStencilBuffer(const
    QSharedPointer<QSGDepthStencilBuffer> &ds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultrendercontext.html#addDepthStencilBuffer

    Parameters
    ----------

    ds : Optional[QSGDepthStencilBuffer]
      Passed on as a QSharedPointer<QSGDepthStencilBuffer> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  void QSGDefaultRenderContext::addDepthStencilBuffer(const
    #      QSharedPointer<QSGDepthStencilBuffer> &ds)
    self.uglySide.call(
        'ritual_ZN23QSGDefaultRenderContext21addDepthStencilBufferERK14QSha'
        'redPointerI21QSGDepthStencilBufferE',
        self._sharedOf(ds, 'QtQuick',
        'QSGDefaultRenderContext__qsp_QSGDepthStencilBuffer'),
    )
