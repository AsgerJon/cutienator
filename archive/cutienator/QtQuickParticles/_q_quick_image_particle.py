"""
QQuickImageParticle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickImageParticle to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..QtQuick import QQuickItem
from . import QQuickParticlePainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUrl
  from ..QtGui import QColor
  from ..QtQuick import QQuickStochasticEngine, QSGMaterial, QSGNode
  from . import QQuickDirection, QQuickParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuickDirection = WAIT['QQuickDirection']
  QQuickParticleData = WAIT['QQuickParticleData']
  QSGMaterial = WAIT['QSGMaterial']
  QSGNode = WAIT['QSGNode']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickImageParticle(QQuickParticlePainter):
  """
  The cute side of Qt's QQuickImageParticle: a plain Python object standing
  in front of one C++ QQuickImageParticle.

  It is built on the cute 'QQuickParticlePainter', as Qt's
  QQuickImageParticle is built on Qt's QQuickParticlePainter, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickImageParticle that has a ritual and that
  Python can call so far, 89 names in all: 'metaObject', 'tr',
  'spriteEngine', 'image', 'setImage', 'colortable', 'setColortable',
  'sizetable', 'setSizetable', 'opacitytable', 'setOpacitytable', 'color',
  'setColor', 'colorVariation', 'setColorVariation', 'alphaVariation',
  'alpha', 'redVariation', 'greenVariation', 'blueVariation', 'rotation',
  'rotationVariation', 'rotationVelocity', 'rotationVelocityVariation',
  'autoRotation', 'xVector', 'yVector', 'spritesInterpolate',
  'bypassOptimizations', 'entryEffect', 'status', 'resetColor',
  'resetRotation', 'resetDeformation', 'imageChanged', 'colortableChanged',
  'sizetableChanged', 'opacitytableChanged', 'colorChanged',
  'colorVariationChanged', 'alphaVariationChanged', 'alphaChanged',
  'redVariationChanged', 'greenVariationChanged', 'blueVariationChanged',
  'rotationChanged', 'rotationVariationChanged', 'rotationVelocityChanged',
  'rotationVelocityVariationChanged', 'autoRotationChanged',
  'xVectorChanged', 'yVectorChanged', 'spritesInterpolateChanged',
  'bypassOptimizationsChanged', 'entryEffectChanged', 'statusChanged',
  'setAlphaVariation', 'setAlpha', 'setRedVariation', 'setGreenVariation',
  'setBlueVariation', 'setRotation', 'setRotationVariation',
  'setRotationVelocity', 'setRotationVelocityVariation', 'setAutoRotation',
  'setXVector', 'setYVector', 'setSpritesInterpolate',
  'setBypassOptimizations', 'setEntryEffect', 'reset', 'initialize',
  'commit', 'updatePaintNode', 'prepareNextFrame', 'buildParticleNodes',
  'sceneGraphInvalidated', 'createEngine', 'spriteAdvance', 'spritesUpdate',
  'mainThreadFetchImageData', 'invalidateSceneGraph', 'loadingSomething',
  'finishBuildParticleNodes', 'clearShadows', 'getShadowDatum',
  'checkPerfLevel', 'getState'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickImageParticle that Python can
  read are attributes, 37 in all: 'm_color', 'm_color_variation',
  'm_outgoingNode', 'm_nodes', 'm_idxStarts', 'm_lastIdxStart', 'm_material',
  'm_alphaVariation', 'm_alpha', 'm_redVariation', 'm_greenVariation',
  'm_blueVariation', 'm_rotation', 'm_rotationVariation',
  'm_rotationVelocity', 'm_rotationVelocityVariation', 'm_autoRotation',
  'm_xVector', 'm_yVector', 'm_sprites', 'm_spriteEngine',
  'm_spritesInterpolate', 'm_explicitColor', 'm_explicitRotation',
  'm_explicitDeformation', 'm_explicitAnimation', 'm_bypassOptimizations',
  'perfLevel', 'm_targetPerfLevel', 'm_debugMode', 'm_entryEffect',
  'm_status', 'm_startedImageLoading', 'm_rhi', 'm_apiChecked', 'm_dpr',
  'm_previousActive'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickImageParticle::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickImageParticle::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickImageParticle::~QQuickImageParticle()': the destructor:
    Python never removes a C++ QQuickImageParticle.
  - Qt's 'QQmlListProperty<QQuickSprite> QQuickImageParticle::sprites()':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  3 of the 97 functions Qt declares: 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QQuickImageParticle is created at the first use, not by
    'QQuickImageParticle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickImageParticle.
  - Qt tells when it has removed the C++ QQuickImageParticle. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickImageParticle that has no cute function yet,
    'initTexCoords', 'sprites', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickImageParticle, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class EntryEffect(CuteNum):
    """
    The enum 'QQuickImageParticle::EntryEffect' of Qt, with the 3 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Fade = Kee[int](1)
    Scale = Kee[int](2)

  class PerformanceLevel(CuteNum):
    """
    The enum 'QQuickImageParticle::PerformanceLevel' of Qt, with the 7 names
    Qt gives in it.
    """

    Unknown = Kee[int](0)
    SimplePoint = Kee[int](1)
    ColoredPoint = Kee[int](2)
    Colored = Kee[int](3)
    Deformable = Kee[int](4)
    Tabled = Kee[int](5)
    Sprites = Kee[int](6)

  class Status(CuteNum):
    """
    The enum 'QQuickImageParticle::Status' of Qt, with the 4 names Qt gives
    in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside QQuickImageParticle, each a class in here
  #  as in C++.

  class ImageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickImageParticle::ImageData: a plain Python
    object standing in front of one C++ QQuickImageParticle::ImageData.

    What exists
    -----------

    No function of Qt's QQuickImageParticle::ImageData yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QQuickImageParticle::ImageData that Python can read are attributes, 1 in
    all: 'source'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QQuickImageParticle::ImageData is created at the first use, not
      by 'QQuickImageParticle::ImageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQuickImageParticle::ImageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickImageParticle::ImageData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickImageParticle::ImageData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    source = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source.GET
    def _getSource(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl QQuickImageParticle::ImageData::source' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickImageParticle::ImageData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl QQuickImageParticle::ImageData::source
      address = self.uglySide.call(
          'ritual_get_19QQuickImageParticle9ImageData6source',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source.SET
    def _setSource(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl QQuickImageParticle::ImageData::source'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('source', value, QUrl)
      #  writes the data member QUrl QQuickImageParticle::ImageData::source
      self.uglySide.call(
          'ritual_set_19QQuickImageParticle9ImageData6source',
          self._valueOf(value),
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

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickImageParticle::ImageData::ImageData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickimageparticle-imagedata.html#ImageData
      """
      #  QQuickImageParticle::ImageData::ImageData()
      self._noteCreation(
          QQuickImageParticle.ImageData, lambda: Rituals.callFrom(
              'QtQuickParticles',
              'ritual_ZN19QQuickImageParticle9ImageDataC1Ev',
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
    Calls Qt's 'QString QQuickImageParticle::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#tr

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
    #  QString QQuickImageParticle::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN19QQuickImageParticle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickImageParticle'
  #  The signals Qt declares in QQuickImageParticle, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'imageChanged', 'colortableChanged', 'sizetableChanged',
      'opacitytableChanged', 'colorChanged', 'colorVariationChanged',
      'alphaVariationChanged', 'alphaChanged', 'redVariationChanged',
      'greenVariationChanged', 'blueVariationChanged', 'rotationChanged',
      'rotationVariationChanged', 'rotationVelocityChanged',
      'rotationVelocityVariationChanged', 'autoRotationChanged',
      'xVectorChanged', 'yVectorChanged', 'spritesInterpolateChanged',
      'bypassOptimizationsChanged', 'entryEffectChanged', 'statusChanged',
  )

  #  A C++ QQuickImageParticle Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickImageParticle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickImageParticle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_color = Field()
  m_color_variation = Field()
  m_outgoingNode = Field()
  m_nodes = Field()
  m_idxStarts = Field()
  m_lastIdxStart = Field()
  m_material = Field()
  m_alphaVariation = Field()
  m_alpha = Field()
  m_redVariation = Field()
  m_greenVariation = Field()
  m_blueVariation = Field()
  m_rotation = Field()
  m_rotationVariation = Field()
  m_rotationVelocity = Field()
  m_rotationVelocityVariation = Field()
  m_autoRotation = Field()
  m_xVector = Field()
  m_yVector = Field()
  m_sprites = Field()
  m_spriteEngine = Field()
  m_spritesInterpolate = Field()
  m_explicitColor = Field()
  m_explicitRotation = Field()
  m_explicitDeformation = Field()
  m_explicitAnimation = Field()
  m_bypassOptimizations = Field()
  perfLevel = Field()
  m_targetPerfLevel = Field()
  m_debugMode = Field()
  m_entryEffect = Field()
  m_status = Field()
  m_startedImageLoading = Field()
  m_rhi = Field()
  m_apiChecked = Field()
  m_dpr = Field()
  m_previousActive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickImageParticle::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickImageParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QQuickImageParticle::m_color
    address = self.uglySide.call('ritual_get_19QQuickImageParticle7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_color_variation.GET
  def _getM_color_variation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_color_variation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_color_variation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle17m_color_variation',
    )

  @m_outgoingNode.GET
  def _getM_outgoingNode(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QQuickImageParticle::m_outgoingNode'.
    """
    #  reads the data member QSGNode * QQuickImageParticle::m_outgoingNode
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle14m_outgoingNode',
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @m_nodes.GET
  def _getM_nodes(self) -> QHash[int, QSGGeometryNode]:
    """
    Reads Qt's data member 'QHash<int, QSGGeometryNode *>
    QQuickImageParticle::m_nodes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickImageParticle. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QSGGeometryNode *>
    #      QQuickImageParticle::m_nodes
    address = self.uglySide.call('ritual_get_19QQuickImageParticle7m_nodes')
    from ..QtQuick import QSGGeometryNode
    return QHash[int, QSGGeometryNode]._cuteInside(address, self)

  @m_idxStarts.GET
  def _getM_idxStarts(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int> QQuickImageParticle::m_idxStarts'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickImageParticle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<int, int> QQuickImageParticle::m_idxStarts
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle11m_idxStarts',
    )
    return QHash[int, int]._cuteInside(address, self)

  @m_lastIdxStart.GET
  def _getM_lastIdxStart(self) -> int:
    """
    Reads Qt's data member 'int QQuickImageParticle::m_lastIdxStart'.
    """
    #  reads the data member int QQuickImageParticle::m_lastIdxStart
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle14m_lastIdxStart',
    )

  @m_material.GET
  def _getM_material(self) -> Optional[QSGMaterial]:
    """
    Reads Qt's data member 'QSGMaterial * QQuickImageParticle::m_material'.
    """
    #  reads the data member QSGMaterial * QQuickImageParticle::m_material
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle10m_material',
    )
    from ..QtQuick import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @m_alphaVariation.GET
  def _getM_alphaVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_alphaVariation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_alphaVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle16m_alphaVariation',
    )

  @m_alpha.GET
  def _getM_alpha(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_alpha'.
    """
    #  reads the data member qreal QQuickImageParticle::m_alpha
    return self.uglySide.call('ritual_get_19QQuickImageParticle7m_alpha')

  @m_redVariation.GET
  def _getM_redVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_redVariation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_redVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle14m_redVariation',
    )

  @m_greenVariation.GET
  def _getM_greenVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_greenVariation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_greenVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle16m_greenVariation',
    )

  @m_blueVariation.GET
  def _getM_blueVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_blueVariation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_blueVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle15m_blueVariation',
    )

  @m_rotation.GET
  def _getM_rotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_rotation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_rotation
    return self.uglySide.call('ritual_get_19QQuickImageParticle10m_rotation')

  @m_rotationVariation.GET
  def _getM_rotationVariation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_rotationVariation'.
    """
    #  reads the data member qreal QQuickImageParticle::m_rotationVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle19m_rotationVariation',
    )

  @m_rotationVelocity.GET
  def _getM_rotationVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_rotationVelocity'.
    """
    #  reads the data member qreal QQuickImageParticle::m_rotationVelocity
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle18m_rotationVelocity',
    )

  @m_rotationVelocityVariation.GET
  def _getM_rotationVelocityVariation(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickImageParticle::m_rotationVelocityVariation'.
    """
    #  reads the data member qreal
    #      QQuickImageParticle::m_rotationVelocityVariation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle27m_rotationVelocityVariation',
    )

  @m_autoRotation.GET
  def _getM_autoRotation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_autoRotation'.
    """
    #  reads the data member bool QQuickImageParticle::m_autoRotation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle14m_autoRotation',
    )

  @m_xVector.GET
  def _getM_xVector(self) -> Optional[QQuickDirection]:
    """
    Reads Qt's data member 'QQuickDirection *
    QQuickImageParticle::m_xVector'.
    """
    #  reads the data member QQuickDirection * QQuickImageParticle::m_xVector
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle9m_xVector',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  @m_yVector.GET
  def _getM_yVector(self) -> Optional[QQuickDirection]:
    """
    Reads Qt's data member 'QQuickDirection *
    QQuickImageParticle::m_yVector'.
    """
    #  reads the data member QQuickDirection * QQuickImageParticle::m_yVector
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle9m_yVector',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  @m_sprites.GET
  def _getM_sprites(self) -> QList[QQuickSprite]:
    """
    Reads Qt's data member 'QList<QQuickSprite *>
    QQuickImageParticle::m_sprites' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickImageParticle. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickSprite *>
    #      QQuickImageParticle::m_sprites
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle9m_sprites',
    )
    from ..QtQuick import QQuickSprite
    return QList[QQuickSprite]._cuteInside(address, self)

  @m_spriteEngine.GET
  def _getM_spriteEngine(self) -> Optional[QQuickSpriteEngine]:
    """
    Reads Qt's data member 'QQuickSpriteEngine *
    QQuickImageParticle::m_spriteEngine'.
    """
    #  reads the data member QQuickSpriteEngine *
    #      QQuickImageParticle::m_spriteEngine
    address = self.uglySide.call(
        'ritual_get_19QQuickImageParticle14m_spriteEngine',
    )
    from ..QtQuick import QQuickSpriteEngine
    return QQuickSpriteEngine._cuteAt(address)

  @m_spritesInterpolate.GET
  def _getM_spritesInterpolate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_spritesInterpolate'.
    """
    #  reads the data member bool QQuickImageParticle::m_spritesInterpolate
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle20m_spritesInterpolate',
    )

  @m_explicitColor.GET
  def _getM_explicitColor(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_explicitColor'.
    """
    #  reads the data member bool QQuickImageParticle::m_explicitColor
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle15m_explicitColor',
    )

  @m_explicitRotation.GET
  def _getM_explicitRotation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_explicitRotation'.
    """
    #  reads the data member bool QQuickImageParticle::m_explicitRotation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle18m_explicitRotation',
    )

  @m_explicitDeformation.GET
  def _getM_explicitDeformation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_explicitDeformation'.
    """
    #  reads the data member bool QQuickImageParticle::m_explicitDeformation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle21m_explicitDeformation',
    )

  @m_explicitAnimation.GET
  def _getM_explicitAnimation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_explicitAnimation'.
    """
    #  reads the data member bool QQuickImageParticle::m_explicitAnimation
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle19m_explicitAnimation',
    )

  @m_bypassOptimizations.GET
  def _getM_bypassOptimizations(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_bypassOptimizations'.
    """
    #  reads the data member bool QQuickImageParticle::m_bypassOptimizations
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle21m_bypassOptimizations',
    )

  @perfLevel.GET
  def _getPerfLevel(self) -> PerformanceLevel:
    """
    Reads Qt's data member 'QQuickImageParticle::PerformanceLevel
    QQuickImageParticle::perfLevel'.
    """
    #  reads the data member PerformanceLevel QQuickImageParticle::perfLevel
    return QQuickImageParticle.PerformanceLevel(self.uglySide.call(
        'ritual_get_19QQuickImageParticle9perfLevel',
    ))

  @m_targetPerfLevel.GET
  def _getM_targetPerfLevel(self) -> PerformanceLevel:
    """
    Reads Qt's data member 'QQuickImageParticle::PerformanceLevel
    QQuickImageParticle::m_targetPerfLevel'.
    """
    #  reads the data member PerformanceLevel
    #      QQuickImageParticle::m_targetPerfLevel
    return QQuickImageParticle.PerformanceLevel(self.uglySide.call(
        'ritual_get_19QQuickImageParticle17m_targetPerfLevel',
    ))

  @m_debugMode.GET
  def _getM_debugMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_debugMode'.
    """
    #  reads the data member bool QQuickImageParticle::m_debugMode
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle11m_debugMode',
    )

  @m_entryEffect.GET
  def _getM_entryEffect(self) -> EntryEffect:
    """
    Reads Qt's data member 'QQuickImageParticle::EntryEffect
    QQuickImageParticle::m_entryEffect'.
    """
    #  reads the data member EntryEffect QQuickImageParticle::m_entryEffect
    return QQuickImageParticle.EntryEffect(self.uglySide.call(
        'ritual_get_19QQuickImageParticle13m_entryEffect',
    ))

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'QQuickImageParticle::Status
    QQuickImageParticle::m_status'.
    """
    #  reads the data member Status QQuickImageParticle::m_status
    return QQuickImageParticle.Status(self.uglySide.call(
        'ritual_get_19QQuickImageParticle8m_status',
    ))

  @m_startedImageLoading.GET
  def _getM_startedImageLoading(self) -> int:
    """
    Reads Qt's data member 'int QQuickImageParticle::m_startedImageLoading'.
    """
    #  reads the data member int QQuickImageParticle::m_startedImageLoading
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle21m_startedImageLoading',
    )

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QQuickImageParticle::m_rhi'.
    """
    #  reads the data member QRhi * QQuickImageParticle::m_rhi
    address = self.uglySide.call('ritual_get_19QQuickImageParticle5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_apiChecked.GET
  def _getM_apiChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_apiChecked'.
    """
    #  reads the data member bool QQuickImageParticle::m_apiChecked
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle12m_apiChecked',
    )

  @m_dpr.GET
  def _getM_dpr(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageParticle::m_dpr'.
    """
    #  reads the data member qreal QQuickImageParticle::m_dpr
    return self.uglySide.call('ritual_get_19QQuickImageParticle5m_dpr')

  @m_previousActive.GET
  def _getM_previousActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageParticle::m_previousActive'.
    """
    #  reads the data member bool QQuickImageParticle::m_previousActive
    return self.uglySide.call(
        'ritual_get_19QQuickImageParticle16m_previousActive',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickImageParticle::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickImageParticle::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def image(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickImageParticle::image() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#image

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickImageParticle::image() const
    address = self.uglySide.call('ritual_ZNK19QQuickImageParticle5imageEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def colortable(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickImageParticle::colortable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#colortable

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickImageParticle::colortable() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle10colortableEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def sizetable(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickImageParticle::sizetable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#sizetable

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickImageParticle::sizetable() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle9sizetableEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def opacitytable(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickImageParticle::opacitytable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#opacitytable

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickImageParticle::opacitytable() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle12opacitytableEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickImageParticle::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickImageParticle::color() const
    address = self.uglySide.call('ritual_ZNK19QQuickImageParticle5colorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def colorVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::colorVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#colorVariation
    """
    #  qreal QQuickImageParticle::colorVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle14colorVariationEv',
    )

  def alphaVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::alphaVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#alphaVariation
    """
    #  qreal QQuickImageParticle::alphaVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle14alphaVariationEv',
    )

  def alpha(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::alpha() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#alpha
    """
    #  qreal QQuickImageParticle::alpha() const
    return self.uglySide.call('ritual_ZNK19QQuickImageParticle5alphaEv')

  def redVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::redVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#redVariation
    """
    #  qreal QQuickImageParticle::redVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle12redVariationEv',
    )

  def greenVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::greenVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#greenVariation
    """
    #  qreal QQuickImageParticle::greenVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle14greenVariationEv',
    )

  def blueVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::blueVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#blueVariation
    """
    #  qreal QQuickImageParticle::blueVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle13blueVariationEv',
    )

  def rotation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#rotation
    """
    #  qreal QQuickImageParticle::rotation() const
    return self.uglySide.call('ritual_ZNK19QQuickImageParticle8rotationEv')

  def rotationVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::rotationVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationVariation
    """
    #  qreal QQuickImageParticle::rotationVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle17rotationVariationEv',
    )

  def rotationVelocity(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::rotationVelocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationVelocity
    """
    #  qreal QQuickImageParticle::rotationVelocity() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle16rotationVelocityEv',
    )

  def rotationVelocityVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickImageParticle::rotationVelocityVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationVelocityVariation
    """
    #  qreal QQuickImageParticle::rotationVelocityVariation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle25rotationVelocityVariationEv',
    )

  def autoRotation(self) -> bool:
    """
    Calls Qt's 'bool QQuickImageParticle::autoRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#autoRotation
    """
    #  bool QQuickImageParticle::autoRotation() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle12autoRotationEv',
    )

  def xVector(self) -> Optional[QQuickDirection]:
    """
    Calls Qt's 'QQuickDirection *QQuickImageParticle::xVector() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#xVector

    Returns
    -------

    Optional[QQuickDirection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDirection *QQuickImageParticle::xVector() const
    address = self.uglySide.call('ritual_ZNK19QQuickImageParticle7xVectorEv')
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  def yVector(self) -> Optional[QQuickDirection]:
    """
    Calls Qt's 'QQuickDirection *QQuickImageParticle::yVector() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#yVector

    Returns
    -------

    Optional[QQuickDirection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDirection *QQuickImageParticle::yVector() const
    address = self.uglySide.call('ritual_ZNK19QQuickImageParticle7yVectorEv')
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  def spritesInterpolate(self) -> bool:
    """
    Calls Qt's 'bool QQuickImageParticle::spritesInterpolate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#spritesInterpolate
    """
    #  bool QQuickImageParticle::spritesInterpolate() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle18spritesInterpolateEv',
    )

  def bypassOptimizations(self) -> bool:
    """
    Calls Qt's 'bool QQuickImageParticle::bypassOptimizations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#bypassOptimizations
    """
    #  bool QQuickImageParticle::bypassOptimizations() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle19bypassOptimizationsEv',
    )

  def entryEffect(self) -> EntryEffect:
    """
    Calls Qt's 'EntryEffect QQuickImageParticle::entryEffect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#entryEffect

    Returns
    -------

    EntryEffect
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'EntryEffect(number)'
      gives.
    """
    #  EntryEffect QQuickImageParticle::entryEffect() const
    return QQuickImageParticle.EntryEffect(self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle11entryEffectEv',
    ))

  def status(self) -> Status:
    """
    Calls Qt's 'Status QQuickImageParticle::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QQuickImageParticle::status() const
    return QQuickImageParticle.Status(self.uglySide.call(
        'ritual_ZNK19QQuickImageParticle6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickImageParticle::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QQuickImageParticle::m_color
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle7m_color', self._valueOf(value),
    )

  @m_color_variation.SET
  def _setM_color_variation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_color_variation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_color_variation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_color_variation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle17m_color_variation', value,
    )

  @m_outgoingNode.SET
  def _setM_outgoingNode(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QQuickImageParticle::m_outgoingNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_outgoingNode', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QQuickImageParticle::m_outgoingNode
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle14m_outgoingNode',
        self._addressOf(value, 'QSGNode'),
    )

  @m_nodes.SET
  def _setM_nodes(self, value: QHash[int, QSGGeometryNode]) -> None:
    """
    Writes Qt's data member 'QHash<int, QSGGeometryNode *>
    QQuickImageParticle::m_nodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QSGGeometryNode
    if isinstance(value, (list, tuple)):
      value = QHash[int, QSGGeometryNode](value)
    if not isinstance(value, QHash[int, QSGGeometryNode]):
      raise TypeException('m_nodes', value, QHash[int, QSGGeometryNode])
    #  writes the data member QHash<int, QSGGeometryNode *>
    #      QQuickImageParticle::m_nodes
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle7m_nodes', self._valueOf(value),
    )

  @m_idxStarts.SET
  def _setM_idxStarts(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QQuickImageParticle::m_idxStarts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('m_idxStarts', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QQuickImageParticle::m_idxStarts
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle11m_idxStarts',
        self._valueOf(value),
    )

  @m_lastIdxStart.SET
  def _setM_lastIdxStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickImageParticle::m_lastIdxStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastIdxStart', value, int)
    #  writes the data member int QQuickImageParticle::m_lastIdxStart
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle14m_lastIdxStart', value,
    )

  @m_material.SET
  def _setM_material(self, value: QSGMaterial) -> None:
    """
    Writes Qt's data member 'QSGMaterial * QQuickImageParticle::m_material'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGMaterial
    if not isinstance(value, (QSGMaterial, NoneType)):
      raise TypeException('m_material', value, QSGMaterial, NoneType)
    #  writes the data member QSGMaterial * QQuickImageParticle::m_material
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle10m_material',
        self._addressOf(value),
    )

  @m_alphaVariation.SET
  def _setM_alphaVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_alphaVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alphaVariation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_alphaVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle16m_alphaVariation', value,
    )

  @m_alpha.SET
  def _setM_alpha(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_alpha'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alpha', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_alpha
    self.uglySide.call('ritual_set_19QQuickImageParticle7m_alpha', value)

  @m_redVariation.SET
  def _setM_redVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_redVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_redVariation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_redVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle14m_redVariation', value,
    )

  @m_greenVariation.SET
  def _setM_greenVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_greenVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_greenVariation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_greenVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle16m_greenVariation', value,
    )

  @m_blueVariation.SET
  def _setM_blueVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_blueVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_blueVariation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_blueVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle15m_blueVariation', value,
    )

  @m_rotation.SET
  def _setM_rotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_rotation
    self.uglySide.call('ritual_set_19QQuickImageParticle10m_rotation', value)

  @m_rotationVariation.SET
  def _setM_rotationVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_rotationVariation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotationVariation', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_rotationVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle19m_rotationVariation', value,
    )

  @m_rotationVelocity.SET
  def _setM_rotationVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_rotationVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotationVelocity', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_rotationVelocity
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle18m_rotationVelocity', value,
    )

  @m_rotationVelocityVariation.SET
  def _setM_rotationVelocityVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickImageParticle::m_rotationVelocityVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotationVelocityVariation', value, int, float)
    #  writes the data member qreal
    #      QQuickImageParticle::m_rotationVelocityVariation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle27m_rotationVelocityVariation',
        value,
    )

  @m_autoRotation.SET
  def _setM_autoRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_autoRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoRotation', value, bool)
    #  writes the data member bool QQuickImageParticle::m_autoRotation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle14m_autoRotation', value,
    )

  @m_xVector.SET
  def _setM_xVector(self, value: QQuickDirection) -> None:
    """
    Writes Qt's data member 'QQuickDirection *
    QQuickImageParticle::m_xVector'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickDirection
    if not isinstance(value, (QQuickDirection, NoneType)):
      raise TypeException('m_xVector', value, QQuickDirection, NoneType)
    #  writes the data member QQuickDirection *
    #      QQuickImageParticle::m_xVector
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle9m_xVector', self._addressOf(value),
    )

  @m_yVector.SET
  def _setM_yVector(self, value: QQuickDirection) -> None:
    """
    Writes Qt's data member 'QQuickDirection *
    QQuickImageParticle::m_yVector'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickDirection
    if not isinstance(value, (QQuickDirection, NoneType)):
      raise TypeException('m_yVector', value, QQuickDirection, NoneType)
    #  writes the data member QQuickDirection *
    #      QQuickImageParticle::m_yVector
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle9m_yVector', self._addressOf(value),
    )

  @m_sprites.SET
  def _setM_sprites(self, value: QList[QQuickSprite]) -> None:
    """
    Writes Qt's data member 'QList<QQuickSprite *>
    QQuickImageParticle::m_sprites'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickSprite
    if isinstance(value, (list, tuple)):
      value = QList[QQuickSprite](value)
    if not isinstance(value, QList[QQuickSprite]):
      raise TypeException('m_sprites', value, QList[QQuickSprite])
    #  writes the data member QList<QQuickSprite *>
    #      QQuickImageParticle::m_sprites
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle9m_sprites', self._valueOf(value),
    )

  @m_spriteEngine.SET
  def _setM_spriteEngine(self, value: QQuickSpriteEngine) -> None:
    """
    Writes Qt's data member 'QQuickSpriteEngine *
    QQuickImageParticle::m_spriteEngine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickSpriteEngine
    if not isinstance(value, (QQuickSpriteEngine, NoneType)):
      raise TypeException(
          'm_spriteEngine', value, QQuickSpriteEngine, NoneType)
    #  writes the data member QQuickSpriteEngine *
    #      QQuickImageParticle::m_spriteEngine
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle14m_spriteEngine',
        self._addressOf(value),
    )

  @m_spritesInterpolate.SET
  def _setM_spritesInterpolate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_spritesInterpolate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_spritesInterpolate', value, bool)
    #  writes the data member bool QQuickImageParticle::m_spritesInterpolate
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle20m_spritesInterpolate', value,
    )

  @m_explicitColor.SET
  def _setM_explicitColor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_explicitColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_explicitColor', value, bool)
    #  writes the data member bool QQuickImageParticle::m_explicitColor
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle15m_explicitColor', value,
    )

  @m_explicitRotation.SET
  def _setM_explicitRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_explicitRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_explicitRotation', value, bool)
    #  writes the data member bool QQuickImageParticle::m_explicitRotation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle18m_explicitRotation', value,
    )

  @m_explicitDeformation.SET
  def _setM_explicitDeformation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickImageParticle::m_explicitDeformation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_explicitDeformation', value, bool)
    #  writes the data member bool QQuickImageParticle::m_explicitDeformation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle21m_explicitDeformation', value,
    )

  @m_explicitAnimation.SET
  def _setM_explicitAnimation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_explicitAnimation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_explicitAnimation', value, bool)
    #  writes the data member bool QQuickImageParticle::m_explicitAnimation
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle19m_explicitAnimation', value,
    )

  @m_bypassOptimizations.SET
  def _setM_bypassOptimizations(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickImageParticle::m_bypassOptimizations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bypassOptimizations', value, bool)
    #  writes the data member bool QQuickImageParticle::m_bypassOptimizations
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle21m_bypassOptimizations', value,
    )

  @perfLevel.SET
  def _setPerfLevel(self, value: PerformanceLevel) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle::PerformanceLevel
    QQuickImageParticle::perfLevel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImageParticle.PerformanceLevel):
      raise TypeException(
          'perfLevel', value, QQuickImageParticle.PerformanceLevel)
    #  writes the data member PerformanceLevel QQuickImageParticle::perfLevel
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle9perfLevel', value.value,
    )

  @m_targetPerfLevel.SET
  def _setM_targetPerfLevel(self, value: PerformanceLevel) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle::PerformanceLevel
    QQuickImageParticle::m_targetPerfLevel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImageParticle.PerformanceLevel):
      raise TypeException(
          'm_targetPerfLevel', value, QQuickImageParticle.PerformanceLevel)
    #  writes the data member PerformanceLevel
    #      QQuickImageParticle::m_targetPerfLevel
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle17m_targetPerfLevel', value.value,
    )

  @m_debugMode.SET
  def _setM_debugMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_debugMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_debugMode', value, bool)
    #  writes the data member bool QQuickImageParticle::m_debugMode
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle11m_debugMode', value,
    )

  @m_entryEffect.SET
  def _setM_entryEffect(self, value: EntryEffect) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle::EntryEffect
    QQuickImageParticle::m_entryEffect'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImageParticle.EntryEffect):
      raise TypeException(
          'm_entryEffect', value, QQuickImageParticle.EntryEffect)
    #  writes the data member EntryEffect QQuickImageParticle::m_entryEffect
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle13m_entryEffect', value.value,
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle::Status
    QQuickImageParticle::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImageParticle.Status):
      raise TypeException('m_status', value, QQuickImageParticle.Status)
    #  writes the data member Status QQuickImageParticle::m_status
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle8m_status', value.value,
    )

  @m_startedImageLoading.SET
  def _setM_startedImageLoading(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickImageParticle::m_startedImageLoading'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startedImageLoading', value, int)
    #  writes the data member int QQuickImageParticle::m_startedImageLoading
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle21m_startedImageLoading', value,
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QQuickImageParticle::m_rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QQuickImageParticle::m_rhi
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle5m_rhi', self._addressOf(value),
    )

  @m_apiChecked.SET
  def _setM_apiChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_apiChecked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_apiChecked', value, bool)
    #  writes the data member bool QQuickImageParticle::m_apiChecked
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle12m_apiChecked', value,
    )

  @m_dpr.SET
  def _setM_dpr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageParticle::m_dpr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dpr', value, int, float)
    #  writes the data member qreal QQuickImageParticle::m_dpr
    self.uglySide.call('ritual_set_19QQuickImageParticle5m_dpr', value)

  @m_previousActive.SET
  def _setM_previousActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageParticle::m_previousActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_previousActive', value, bool)
    #  writes the data member bool QQuickImageParticle::m_previousActive
    self.uglySide.call(
        'ritual_set_19QQuickImageParticle16m_previousActive', value,
    )

  @overload(QUrl)
  def setImage(self, image: QUrl) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setImage(const QUrl &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#setImage

    Parameters
    ----------

    image : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickImageParticle::setImage(const QUrl &image)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle8setImageERK4QUrl',
        self._valueOf(image),
    )

  @overload(QUrl)
  def setColortable(self, table: QUrl) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setColortable(const QUrl &table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setColortable

    Parameters
    ----------

    table : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickImageParticle::setColortable(const QUrl &table)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle13setColortableERK4QUrl',
        self._valueOf(table),
    )

  @overload(QUrl)
  def setSizetable(self, table: QUrl) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setSizetable(const QUrl &table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setSizetable

    Parameters
    ----------

    table : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickImageParticle::setSizetable(const QUrl &table)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle12setSizetableERK4QUrl',
        self._valueOf(table),
    )

  @overload(QUrl)
  def setOpacitytable(self, table: QUrl) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setOpacitytable(const QUrl
    &table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setOpacitytable

    Parameters
    ----------

    table : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickImageParticle::setOpacitytable(const QUrl &table)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle15setOpacitytableERK4QUrl',
        self._valueOf(table),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickImageParticle::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle8setColorERK6QColor',
        self._valueOf(color),
    )

  @overload(float)
  def setColorVariation(self, var: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setColorVariation(qreal var)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setColorVariation

    Parameters
    ----------

    var : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setColorVariation(qreal var)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle17setColorVariationEd', var,
    )

  @overload(float)
  def setAlphaVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setAlphaVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setAlphaVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setAlphaVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle17setAlphaVariationEd', arg,
    )

  @overload(float)
  def setAlpha(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setAlpha(qreal arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#setAlpha

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setAlpha(qreal arg)
    self.uglySide.call('ritual_ZN19QQuickImageParticle8setAlphaEd', arg)

  @overload(float)
  def setRedVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setRedVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setRedVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setRedVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle15setRedVariationEd', arg,
    )

  @overload(float)
  def setGreenVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setGreenVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setGreenVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setGreenVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle17setGreenVariationEd', arg,
    )

  @overload(float)
  def setBlueVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setBlueVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setBlueVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setBlueVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle16setBlueVariationEd', arg,
    )

  @overload(float)
  def setRotation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setRotation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setRotation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setRotation(qreal arg)
    self.uglySide.call('ritual_ZN19QQuickImageParticle11setRotationEd', arg)

  @overload(float)
  def setRotationVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setRotationVariation(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setRotationVariation

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setRotationVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle20setRotationVariationEd', arg,
    )

  @overload(float)
  def setRotationVelocity(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setRotationVelocity(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setRotationVelocity

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setRotationVelocity(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle19setRotationVelocityEd', arg,
    )

  @overload(float)
  def setRotationVelocityVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setRotationVelocityVariation(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::setRotationVelocityVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle28setRotationVelocityVariationEd',
        arg,
    )

  @overload(bool)
  def setAutoRotation(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setAutoRotation(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setAutoRotation

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::setAutoRotation(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle15setAutoRotationEb', arg,
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def setXVector(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setXVector(QQuickDirection *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setXVector

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickImageParticle::setXVector(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle10setXVectorEP15QQuickDirection',
        self._addressOf(arg),
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def setYVector(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setYVector(QQuickDirection *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setYVector

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickImageParticle::setYVector(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle10setYVectorEP15QQuickDirection',
        self._addressOf(arg),
    )

  @overload(bool)
  def setSpritesInterpolate(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setSpritesInterpolate(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setSpritesInterpolate

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::setSpritesInterpolate(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle21setSpritesInterpolateEb', arg,
    )

  @overload(bool)
  def setBypassOptimizations(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setBypassOptimizations(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setBypassOptimizations

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::setBypassOptimizations(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle22setBypassOptimizationsEb', arg,
    )

  @overload(EntryEffect)
  def setEntryEffect(self, arg: EntryEffect) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::setEntryEffect(EntryEffect arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#setEntryEffect

    Parameters
    ----------

    arg : EntryEffect
      Passed on as its number.
    """
    #  void QQuickImageParticle::setEntryEffect(EntryEffect arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle14setEntryEffectENS_11EntryEffectE',
        arg.value,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickImageParticle::QQuickImageParticle(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#QQuickImageParticle

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickImageParticle::QQuickImageParticle(QQuickItem *parent)
    self._noteCreation(QQuickImageParticle, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN19QQuickImageParticleC1EP10QQuickItem',
        self._addressOf(parent),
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

  def spriteEngine(self) -> Optional[QQuickStochasticEngine]:
    """
    Calls Qt's 'QQuickStochasticEngine *QQuickImageParticle::spriteEngine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#spriteEngine

    Returns
    -------

    Optional[QQuickStochasticEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStochasticEngine *QQuickImageParticle::spriteEngine()
    address = self.uglySide.call(
        'ritual_ZN19QQuickImageParticle12spriteEngineEv',
    )
    from ..QtQuick import QQuickStochasticEngine
    return QQuickStochasticEngine._cuteAt(address)

  def resetColor(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::resetColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#resetColor
    """
    #  void QQuickImageParticle::resetColor()
    self.uglySide.call('ritual_ZN19QQuickImageParticle10resetColorEv')

  def resetRotation(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::resetRotation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#resetRotation
    """
    #  void QQuickImageParticle::resetRotation()
    self.uglySide.call('ritual_ZN19QQuickImageParticle13resetRotationEv')

  def resetDeformation(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::resetDeformation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#resetDeformation
    """
    #  void QQuickImageParticle::resetDeformation()
    self.uglySide.call('ritual_ZN19QQuickImageParticle16resetDeformationEv')

  def imageChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::imageChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#imageChanged
    """
    #  void QQuickImageParticle::imageChanged()
    self.uglySide.call('ritual_ZN19QQuickImageParticle12imageChangedEv')

  def colortableChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::colortableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#colortableChanged
    """
    #  void QQuickImageParticle::colortableChanged()
    self.uglySide.call('ritual_ZN19QQuickImageParticle17colortableChangedEv')

  def sizetableChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::sizetableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#sizetableChanged
    """
    #  void QQuickImageParticle::sizetableChanged()
    self.uglySide.call('ritual_ZN19QQuickImageParticle16sizetableChangedEv')

  def opacitytableChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::opacitytableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#opacitytableChanged
    """
    #  void QQuickImageParticle::opacitytableChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle19opacitytableChangedEv',
    )

  def colorChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::colorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#colorChanged
    """
    #  void QQuickImageParticle::colorChanged()
    self.uglySide.call('ritual_ZN19QQuickImageParticle12colorChangedEv')

  def colorVariationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::colorVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#colorVariationChanged
    """
    #  void QQuickImageParticle::colorVariationChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle21colorVariationChangedEv',
    )

  @overload(float)
  def alphaVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::alphaVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#alphaVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::alphaVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle21alphaVariationChangedEd', arg,
    )

  @overload(float)
  def alphaChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::alphaChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#alphaChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::alphaChanged(qreal arg)
    self.uglySide.call('ritual_ZN19QQuickImageParticle12alphaChangedEd', arg)

  @overload(float)
  def redVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::redVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#redVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::redVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle19redVariationChangedEd', arg,
    )

  @overload(float)
  def greenVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::greenVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#greenVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::greenVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle21greenVariationChangedEd', arg,
    )

  @overload(float)
  def blueVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::blueVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#blueVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::blueVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle20blueVariationChangedEd', arg,
    )

  @overload(float)
  def rotationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::rotationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::rotationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle15rotationChangedEd', arg,
    )

  @overload(float)
  def rotationVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::rotationVariationChanged(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationVariationChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::rotationVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle24rotationVariationChangedEd', arg,
    )

  @overload(float)
  def rotationVelocityChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::rotationVelocityChanged(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#rotationVelocityChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::rotationVelocityChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle23rotationVelocityChangedEd', arg,
    )

  @overload(float)
  def rotationVelocityVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void
    QQuickImageParticle::rotationVelocityVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickImageParticle::rotationVelocityVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle32rotationVelocityVariationChangedEd',
        arg,
    )

  @overload(bool)
  def autoRotationChanged(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::autoRotationChanged(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#autoRotationChanged

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::autoRotationChanged(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle19autoRotationChangedEb', arg,
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def xVectorChanged(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::xVectorChanged(QQuickDirection
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#xVectorChanged

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickImageParticle::xVectorChanged(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle14xVectorChangedEP15QQuickDirection',
        self._addressOf(arg),
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def yVectorChanged(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::yVectorChanged(QQuickDirection
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#yVectorChanged

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickImageParticle::yVectorChanged(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle14yVectorChangedEP15QQuickDirection',
        self._addressOf(arg),
    )

  @overload(bool)
  def spritesInterpolateChanged(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::spritesInterpolateChanged(bool
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#spritesInterpolateChanged

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::spritesInterpolateChanged(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle25spritesInterpolateChangedEb', arg,
    )

  @overload(bool)
  def bypassOptimizationsChanged(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::bypassOptimizationsChanged(bool
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickImageParticle::bypassOptimizationsChanged(bool arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle26bypassOptimizationsChangedEb', arg,
    )

  @overload(EntryEffect)
  def entryEffectChanged(self, arg: EntryEffect) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::entryEffectChanged(EntryEffect
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#entryEffectChanged

    Parameters
    ----------

    arg : EntryEffect
      Passed on as its number.
    """
    #  void QQuickImageParticle::entryEffectChanged(EntryEffect arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle18entryEffectChangedENS_11EntryEffec'
        'tE',
        arg.value,
    )

  @overload(Status)
  def statusChanged(self, arg: Status) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::statusChanged(Status arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#statusChanged

    Parameters
    ----------

    arg : Status
      Passed on as its number.
    """
    #  void QQuickImageParticle::statusChanged(Status arg)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle13statusChangedENS_6StatusE',
        arg.value,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#reset
    """
    #  void QQuickImageParticle::reset()
    ritual = 'ritual_ZN19QQuickImageParticle5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickImageParticle5resetEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def initialize(self, gIdx: int, pIdx: int) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::initialize(int gIdx, int pIdx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#initialize

    Parameters
    ----------

    gIdx : int
      Passed on as it is.

    pIdx : int
      Passed on as it is.
    """
    #  void QQuickImageParticle::initialize(int gIdx, int pIdx)
    ritual = 'ritual_ZN19QQuickImageParticle10initializeEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickImageParticle10initializeEii'
    self.uglySide.call(ritual, gIdx, pIdx)

  @overload(int, int)
  def commit(self, gIdx: int, pIdx: int) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::commit(int gIdx, int pIdx)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#commit

    Parameters
    ----------

    gIdx : int
      Passed on as it is.

    pIdx : int
      Passed on as it is.
    """
    #  void QQuickImageParticle::commit(int gIdx, int pIdx)
    ritual = 'ritual_ZN19QQuickImageParticle6commitEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickImageParticle6commitEii'
    self.uglySide.call(ritual, gIdx, pIdx)

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      node: Optional[QSGNode],
      a1: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickImageParticle::updatePaintNode(QSGNode *a0,
    UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#updatePaintNode

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickImageParticle::updatePaintNode(QSGNode *a0,
    #      UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN19QQuickImageParticle15updatePaintNodeEP7QSGNodePN10QQuic'
        'kItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickImageParticle15updatePaintNodeEP7QSGNodePN1'
          '0QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(node, 'QSGNode'), self._addressOf(a1),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(object)
  def prepareNextFrame(self, node: object) -> bool:
    """
    Calls Qt's 'bool QQuickImageParticle::prepareNextFrame(QSGNode **a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#prepareNextFrame

    Parameters
    ----------

    node : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQuickImageParticle::prepareNextFrame(QSGNode **a0)
    node = self._memoryOf(node, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN19QQuickImageParticle16prepareNextFrameEPP7QSGNode',
        node[0],
    )

  @overload(object)
  def buildParticleNodes(self, passThrough: object) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::buildParticleNodes(QSGNode **a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#buildParticleNodes

    Parameters
    ----------

    passThrough : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickImageParticle::buildParticleNodes(QSGNode **a0)
    passThrough = self._memoryOf(passThrough, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle18buildParticleNodesEPP7QSGNode',
        passThrough[0],
    )

  def sceneGraphInvalidated(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::sceneGraphInvalidated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#sceneGraphInvalidated
    """
    #  void QQuickImageParticle::sceneGraphInvalidated()
    ritual = 'ritual_ZN19QQuickImageParticle21sceneGraphInvalidatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickImageParticle21sceneGraphInvalidatedEv'
    self.uglySide.call(ritual)

  def createEngine(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::createEngine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#createEngine
    """
    #  void QQuickImageParticle::createEngine()
    self.uglySide.call('ritual_ZN19QQuickImageParticle12createEngineEv')

  @overload(int)
  def spriteAdvance(self, spriteIndex: int) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::spriteAdvance(int spriteIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#spriteAdvance

    Parameters
    ----------

    spriteIndex : int
      Passed on as it is.
    """
    #  void QQuickImageParticle::spriteAdvance(int spriteIndex)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle13spriteAdvanceEi', spriteIndex,
    )

  @overload()
  @overload(float)
  def spritesUpdate(self, time: float = 0.0) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::spritesUpdate(qreal time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#spritesUpdate

    Parameters
    ----------

    time : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  void QQuickImageParticle::spritesUpdate(qreal time)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle13spritesUpdateEd', time,
    )

  def mainThreadFetchImageData(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::mainThreadFetchImageData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#mainThreadFetchImageData
    """
    #  void QQuickImageParticle::mainThreadFetchImageData()
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle24mainThreadFetchImageDataEv',
    )

  def invalidateSceneGraph(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::invalidateSceneGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#invalidateSceneGraph
    """
    #  void QQuickImageParticle::invalidateSceneGraph()
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle20invalidateSceneGraphEv',
    )

  def loadingSomething(self) -> bool:
    """
    Calls Qt's 'bool QQuickImageParticle::loadingSomething()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#loadingSomething
    """
    #  bool QQuickImageParticle::loadingSomething()
    return self.uglySide.call(
        'ritual_ZN19QQuickImageParticle16loadingSomethingEv',
    )

  @overload(object)
  def finishBuildParticleNodes(self, n: object) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::finishBuildParticleNodes(QSGNode
    **n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#finishBuildParticleNodes

    Parameters
    ----------

    n : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickImageParticle::finishBuildParticleNodes(QSGNode **n)
    n = self._memoryOf(n, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle24finishBuildParticleNodesEPP7QSGNod'
        'e',
        n[0],
    )

  def clearShadows(self) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::clearShadows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#clearShadows
    """
    #  void QQuickImageParticle::clearShadows()
    self.uglySide.call('ritual_ZN19QQuickImageParticle12clearShadowsEv')

  @overload(QQuickParticleData)
  @overload(NoneType)
  def getShadowDatum(
      self,
      datum: Optional[QQuickParticleData],
  ) -> Optional[QQuickParticleData]:
    """
    Calls Qt's 'QQuickParticleData
    *QQuickImageParticle::getShadowDatum(QQuickParticleData *datum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#getShadowDatum

    Parameters
    ----------

    datum : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickParticleData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleData
    #      *QQuickImageParticle::getShadowDatum(QQuickParticleData *datum)
    address = self.uglySide.call(
        'ritual_ZN19QQuickImageParticle14getShadowDatumEP18QQuickParticleDa'
        'ta',
        self._addressOf(datum),
    )
    from . import QQuickParticleData
    return QQuickParticleData._cuteAt(address)

  @overload(PerformanceLevel)
  def checkPerfLevel(self, level: PerformanceLevel) -> None:
    """
    Calls Qt's 'void QQuickImageParticle::checkPerfLevel(PerformanceLevel
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageparticle.html#checkPerfLevel

    Parameters
    ----------

    level : PerformanceLevel
      Passed on as its number.
    """
    #  void QQuickImageParticle::checkPerfLevel(PerformanceLevel level)
    self.uglySide.call(
        'ritual_ZN19QQuickImageParticle14checkPerfLevelENS_16PerformanceLev'
        'elE',
        level.value,
    )

  @overload(QSGMaterial)
  @overload(NoneType)
  def getState(self, m: Optional[QSGMaterial]) -> Optional[int]:
    """
    Calls Qt's 'ImageMaterialData *QQuickImageParticle::getState(QSGMaterial
    *m)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageparticle.html#getState

    Parameters
    ----------

    m : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'ImageMaterialData *', as a number; None
      when Qt gave back no address.
    """
    #  ImageMaterialData *QQuickImageParticle::getState(QSGMaterial *m)
    return self.uglySide.call(
        'ritual_ZN19QQuickImageParticle8getStateEP11QSGMaterial',
        self._addressOf(m),
    )

  @staticmethod
  def initTexCoords(*__, **_) -> Never:
    """
    Qt's 'QQuickImageParticle::initTexCoords': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQuickImageParticle.initTexCoords' has no cute function yet. Qt's "
        "'QQuickImageParticle::initTexCoords': a template: a pattern and no "
        "single function.")

  @staticmethod
  def sprites(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickSprite> QQuickImageParticle::sprites()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickImageParticle.sprites' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickSprite> QQuickImageParticle::sprites()': "
        "gives a type Python has no way to take yet.")
