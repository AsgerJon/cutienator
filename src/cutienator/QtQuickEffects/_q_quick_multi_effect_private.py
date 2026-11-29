"""
QQuickMultiEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickEffects/6.12.0/QtQuickEffects/private/qquickmultieffect_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickMultiEffectPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from ..QtQuick import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QColor, QVector2D, QVector4D
  from ..QtQuick import QQuickItem
  from . import QQuickMultiEffect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuickItem = WAIT['QQuickItem']
  QVector2D = WAIT['QVector2D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMultiEffectPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickMultiEffectPrivate: a plain Python object
  standing in front of one C++ QQuickMultiEffectPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickMultiEffectPrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has. Qt's QQuickMultiEffectPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickMultiEffectPrivate> as well, which is
  not reflected.

  What exists
  -----------

  Every function of Qt's QQuickMultiEffectPrivate that has a ritual and that
  Python can call so far, 61 names in all: 'q_func', 'source',
  'autoPaddingEnabled', 'paddingRect', 'brightness', 'setBrightness',
  'contrast', 'setContrast', 'saturation', 'setSaturation', 'colorization',
  'setColorization', 'colorizationColor', 'setColorizationColor',
  'blurEnabled', 'blur', 'setBlur', 'blurMax', 'blurMultiplier',
  'shadowEnabled', 'shadowOpacity', 'setShadowOpacity', 'shadowBlur',
  'setShadowBlur', 'shadowHorizontalOffset', 'setShadowHorizontalOffset',
  'shadowVerticalOffset', 'setShadowVerticalOffset', 'shadowColor',
  'setShadowColor', 'shadowScale', 'setShadowScale', 'maskEnabled',
  'maskSource', 'setMaskSource', 'maskThresholdMin', 'setMaskThresholdMin',
  'maskSpreadAtMin', 'setMaskSpreadAtMin', 'maskThresholdMax',
  'setMaskThresholdMax', 'maskSpreadAtMax', 'setMaskSpreadAtMax',
  'maskInverted', 'setMaskInverted', 'itemRect', 'fragmentShader',
  'vertexShader', 'hasProxySource', 'updateMaskThresholdSpread',
  'updateCenterOffset', 'updateShadowOffset', 'updateColorizationColor',
  'updateShadowColor', 'calculateLod', 'blurWeight', 'getBlurWeights',
  'updateBlurWeights', 'updateShadowBlurWeights', 'updateBlurItemsAmount',
  'updateProxyActiveCheck'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickMultiEffectPrivate that Python can read are attributes, 39 in all:
  'm_initialized', 'm_sourceItem', 'm_shaderSource', 'm_shaderEffect',
  'm_dummyShaderSource', 'm_blurEffects', 'm_autoPaddingEnabled',
  'm_paddingRect', 'm_brightness', 'm_contrast', 'm_saturation',
  'm_colorization', 'm_colorizationColor', 'm_blurEnabled', 'm_blur',
  'm_blurMax', 'm_blurMultiplier', 'm_shadowEnabled', 'm_shadowOpacity',
  'm_shadowBlur', 'm_shadowHorizontalOffset', 'm_shadowVerticalOffset',
  'm_shadowColor', 'm_shadowScale', 'm_maskEnabled', 'm_maskSourceItem',
  'm_maskThresholdMin', 'm_maskSpreadAtMin', 'm_maskThresholdMax',
  'm_maskSpreadAtMax', 'm_maskInverted', 'm_blurLevel', 'm_vertShader',
  'm_fragShader', 'm_firstBlurItemSize', 'm_blurWeight1', 'm_blurWeight2',
  'm_shadowBlurWeight1', 'm_shadowBlurWeight2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickMultiEffect *QQuickMultiEffectPrivate::q_func() const':
    takes in Python what 'QQuickMultiEffect
    *QQuickMultiEffectPrivate::q_func()' takes.
  - Qt's 'QQuickMultiEffectPrivate::~QQuickMultiEffectPrivate()': the
    destructor: Python never removes a C++ QQuickMultiEffectPrivate.

  What has no ritual
  ------------------

  18 of the 81 functions Qt declares: 14 leans on 'QGfxSourceProxyME; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 2 leans on 'QQuickMultiEffectPrivate.

  What to expect
  --------------

  - The C++ QQuickMultiEffectPrivate is created at the first use, not by
    'QQuickMultiEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMultiEffectPrivate.
  - Each name of Qt's QQuickMultiEffectPrivate that has no cute function yet,
    '__init__', 'handleGeometryChange', 'handleItemChange', 'initialize',
    'itemDestroyed', 'proxyOutputChanged', 'setAutoPaddingEnabled',
    'setBlurEnabled', 'setBlurMax', 'setBlurMultiplier', 'setMaskEnabled',
    'setPaddingRect', 'setShadowEnabled', 'setSource', 'updateBlurItemSizes',
    'updateBlurLevel', 'updateEffectShaders', 'updateSourcePadding', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMultiEffectPrivate'

  #  A C++ QQuickMultiEffectPrivate Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickMultiEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMultiEffectPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_initialized = Field()
  m_sourceItem = Field()
  m_shaderSource = Field()
  m_shaderEffect = Field()
  m_dummyShaderSource = Field()
  m_blurEffects = Field()
  m_autoPaddingEnabled = Field()
  m_paddingRect = Field()
  m_brightness = Field()
  m_contrast = Field()
  m_saturation = Field()
  m_colorization = Field()
  m_colorizationColor = Field()
  m_blurEnabled = Field()
  m_blur = Field()
  m_blurMax = Field()
  m_blurMultiplier = Field()
  m_shadowEnabled = Field()
  m_shadowOpacity = Field()
  m_shadowBlur = Field()
  m_shadowHorizontalOffset = Field()
  m_shadowVerticalOffset = Field()
  m_shadowColor = Field()
  m_shadowScale = Field()
  m_maskEnabled = Field()
  m_maskSourceItem = Field()
  m_maskThresholdMin = Field()
  m_maskSpreadAtMin = Field()
  m_maskThresholdMax = Field()
  m_maskSpreadAtMax = Field()
  m_maskInverted = Field()
  m_blurLevel = Field()
  m_vertShader = Field()
  m_fragShader = Field()
  m_firstBlurItemSize = Field()
  m_blurWeight1 = Field()
  m_blurWeight2 = Field()
  m_shadowBlurWeight1 = Field()
  m_shadowBlurWeight2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiEffectPrivate::m_initialized'.
    """
    #  reads the data member bool QQuickMultiEffectPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_initialized',
    )

  @m_sourceItem.GET
  def _getM_sourceItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickMultiEffectPrivate::m_sourceItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickMultiEffectPrivate::m_sourceItem
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_sourceItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_shaderSource.GET
  def _getM_shaderSource(self) -> Optional[QGfxSourceProxyME]:
    """
    Reads Qt's data member 'QGfxSourceProxyME *
    QQuickMultiEffectPrivate::m_shaderSource'.
    """
    #  reads the data member QGfxSourceProxyME *
    #      QQuickMultiEffectPrivate::m_shaderSource
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate14m_shaderSource',
    )
    from . import QGfxSourceProxyME
    return QGfxSourceProxyME._cuteAt(address)

  @m_shaderEffect.GET
  def _getM_shaderEffect(self) -> Optional[QQuickShaderEffect]:
    """
    Reads Qt's data member 'QQuickShaderEffect *
    QQuickMultiEffectPrivate::m_shaderEffect'.
    """
    #  reads the data member QQuickShaderEffect *
    #      QQuickMultiEffectPrivate::m_shaderEffect
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate14m_shaderEffect',
    )
    from ..QtQuick import QQuickShaderEffect
    return QQuickShaderEffect._cuteAt(address)

  @m_dummyShaderSource.GET
  def _getM_dummyShaderSource(self) -> Optional[QQuickShaderEffectSource]:
    """
    Reads Qt's data member 'QQuickShaderEffectSource *
    QQuickMultiEffectPrivate::m_dummyShaderSource'.
    """
    #  reads the data member QQuickShaderEffectSource *
    #      QQuickMultiEffectPrivate::m_dummyShaderSource
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate19m_dummyShaderSource',
    )
    from ..QtQuick import QQuickShaderEffectSource
    return QQuickShaderEffectSource._cuteAt(address)

  @m_blurEffects.GET
  def _getM_blurEffects(self) -> QList[QQuickShaderEffect]:
    """
    Reads Qt's data member 'QList<QQuickShaderEffect *>
    QQuickMultiEffectPrivate::m_blurEffects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickShaderEffect *>
    #      QQuickMultiEffectPrivate::m_blurEffects
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_blurEffects',
    )
    from ..QtQuick import QQuickShaderEffect
    return QList[QQuickShaderEffect]._cuteInside(address, self)

  @m_autoPaddingEnabled.GET
  def _getM_autoPaddingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickMultiEffectPrivate::m_autoPaddingEnabled'.
    """
    #  reads the data member bool
    #      QQuickMultiEffectPrivate::m_autoPaddingEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate20m_autoPaddingEnabled',
    )

  @m_paddingRect.GET
  def _getM_paddingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickMultiEffectPrivate::m_paddingRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMultiEffectPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QQuickMultiEffectPrivate::m_paddingRect
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_paddingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_brightness.GET
  def _getM_brightness(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_brightness'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_brightness
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_brightness',
    )

  @m_contrast.GET
  def _getM_contrast(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_contrast'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_contrast
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate10m_contrast',
    )

  @m_saturation.GET
  def _getM_saturation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_saturation'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_saturation
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_saturation',
    )

  @m_colorization.GET
  def _getM_colorization(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_colorization'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_colorization
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate14m_colorization',
    )

  @m_colorizationColor.GET
  def _getM_colorizationColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQuickMultiEffectPrivate::m_colorizationColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQuickMultiEffectPrivate::m_colorizationColor
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate19m_colorizationColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_blurEnabled.GET
  def _getM_blurEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiEffectPrivate::m_blurEnabled'.
    """
    #  reads the data member bool QQuickMultiEffectPrivate::m_blurEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_blurEnabled',
    )

  @m_blur.GET
  def _getM_blur(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_blur'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_blur
    return self.uglySide.call('ritual_get_24QQuickMultiEffectPrivate6m_blur')

  @m_blurMax.GET
  def _getM_blurMax(self) -> int:
    """
    Reads Qt's data member 'int QQuickMultiEffectPrivate::m_blurMax'.
    """
    #  reads the data member int QQuickMultiEffectPrivate::m_blurMax
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate9m_blurMax',
    )

  @m_blurMultiplier.GET
  def _getM_blurMultiplier(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_blurMultiplier'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_blurMultiplier
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate16m_blurMultiplier',
    )

  @m_shadowEnabled.GET
  def _getM_shadowEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiEffectPrivate::m_shadowEnabled'.
    """
    #  reads the data member bool QQuickMultiEffectPrivate::m_shadowEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate15m_shadowEnabled',
    )

  @m_shadowOpacity.GET
  def _getM_shadowOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_shadowOpacity'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_shadowOpacity
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate15m_shadowOpacity',
    )

  @m_shadowBlur.GET
  def _getM_shadowBlur(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_shadowBlur'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_shadowBlur
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_shadowBlur',
    )

  @m_shadowHorizontalOffset.GET
  def _getM_shadowHorizontalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_shadowHorizontalOffset'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_shadowHorizontalOffset
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate24m_shadowHorizontalOffset',
    )

  @m_shadowVerticalOffset.GET
  def _getM_shadowVerticalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_shadowVerticalOffset'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_shadowVerticalOffset
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate22m_shadowVerticalOffset',
    )

  @m_shadowColor.GET
  def _getM_shadowColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickMultiEffectPrivate::m_shadowColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMultiEffectPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickMultiEffectPrivate::m_shadowColor
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_shadowColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_shadowScale.GET
  def _getM_shadowScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMultiEffectPrivate::m_shadowScale'.
    """
    #  reads the data member qreal QQuickMultiEffectPrivate::m_shadowScale
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_shadowScale',
    )

  @m_maskEnabled.GET
  def _getM_maskEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiEffectPrivate::m_maskEnabled'.
    """
    #  reads the data member bool QQuickMultiEffectPrivate::m_maskEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_maskEnabled',
    )

  @m_maskSourceItem.GET
  def _getM_maskSourceItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickMultiEffectPrivate::m_maskSourceItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickMultiEffectPrivate::m_maskSourceItem
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate16m_maskSourceItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_maskThresholdMin.GET
  def _getM_maskThresholdMin(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskThresholdMin'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_maskThresholdMin
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate18m_maskThresholdMin',
    )

  @m_maskSpreadAtMin.GET
  def _getM_maskSpreadAtMin(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskSpreadAtMin'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_maskSpreadAtMin
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate17m_maskSpreadAtMin',
    )

  @m_maskThresholdMax.GET
  def _getM_maskThresholdMax(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskThresholdMax'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_maskThresholdMax
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate18m_maskThresholdMax',
    )

  @m_maskSpreadAtMax.GET
  def _getM_maskSpreadAtMax(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskSpreadAtMax'.
    """
    #  reads the data member qreal
    #      QQuickMultiEffectPrivate::m_maskSpreadAtMax
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate17m_maskSpreadAtMax',
    )

  @m_maskInverted.GET
  def _getM_maskInverted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiEffectPrivate::m_maskInverted'.
    """
    #  reads the data member bool QQuickMultiEffectPrivate::m_maskInverted
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate14m_maskInverted',
    )

  @m_blurLevel.GET
  def _getM_blurLevel(self) -> int:
    """
    Reads Qt's data member 'int QQuickMultiEffectPrivate::m_blurLevel'.
    """
    #  reads the data member int QQuickMultiEffectPrivate::m_blurLevel
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate11m_blurLevel',
    )

  @m_vertShader.GET
  def _getM_vertShader(self) -> str:
    """
    Reads Qt's data member 'QString QQuickMultiEffectPrivate::m_vertShader'.
    """
    #  reads the data member QString QQuickMultiEffectPrivate::m_vertShader
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_vertShader',
    )

  @m_fragShader.GET
  def _getM_fragShader(self) -> str:
    """
    Reads Qt's data member 'QString QQuickMultiEffectPrivate::m_fragShader'.
    """
    #  reads the data member QString QQuickMultiEffectPrivate::m_fragShader
    return self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate12m_fragShader',
    )

  @m_firstBlurItemSize.GET
  def _getM_firstBlurItemSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF
    QQuickMultiEffectPrivate::m_firstBlurItemSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF
    #      QQuickMultiEffectPrivate::m_firstBlurItemSize
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate19m_firstBlurItemSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_blurWeight1.GET
  def _getM_blurWeight1(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    QQuickMultiEffectPrivate::m_blurWeight1' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector4D
    #      QQuickMultiEffectPrivate::m_blurWeight1
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_blurWeight1',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_blurWeight2.GET
  def _getM_blurWeight2(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickMultiEffectPrivate::m_blurWeight2' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector2D
    #      QQuickMultiEffectPrivate::m_blurWeight2
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate13m_blurWeight2',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_shadowBlurWeight1.GET
  def _getM_shadowBlurWeight1(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    QQuickMultiEffectPrivate::m_shadowBlurWeight1' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector4D
    #      QQuickMultiEffectPrivate::m_shadowBlurWeight1
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate19m_shadowBlurWeight1',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_shadowBlurWeight2.GET
  def _getM_shadowBlurWeight2(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickMultiEffectPrivate::m_shadowBlurWeight2' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector2D
    #      QQuickMultiEffectPrivate::m_shadowBlurWeight2
    address = self.uglySide.call(
        'ritual_get_24QQuickMultiEffectPrivate19m_shadowBlurWeight2',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  def source(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickMultiEffectPrivate::source() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#source

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickMultiEffectPrivate::source() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate6sourceEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def autoPaddingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::autoPaddingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#autoPaddingEnabled
    """
    #  bool QQuickMultiEffectPrivate::autoPaddingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate18autoPaddingEnabledEv',
    )

  def paddingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickMultiEffectPrivate::paddingRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#paddingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickMultiEffectPrivate::paddingRect() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate11paddingRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def brightness(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::brightness() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#brightness
    """
    #  qreal QQuickMultiEffectPrivate::brightness() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate10brightnessEv',
    )

  def contrast(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::contrast() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#contrast
    """
    #  qreal QQuickMultiEffectPrivate::contrast() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate8contrastEv',
    )

  def saturation(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::saturation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#saturation
    """
    #  qreal QQuickMultiEffectPrivate::saturation() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate10saturationEv',
    )

  def colorization(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::colorization() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#colorization
    """
    #  qreal QQuickMultiEffectPrivate::colorization() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate12colorizationEv',
    )

  def colorizationColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickMultiEffectPrivate::colorizationColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#colorizationColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickMultiEffectPrivate::colorizationColor() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate17colorizationColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def blurEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::blurEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#blurEnabled
    """
    #  bool QQuickMultiEffectPrivate::blurEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate11blurEnabledEv',
    )

  def blur(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::blur() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmultieffectprivate.html#blur
    """
    #  qreal QQuickMultiEffectPrivate::blur() const
    return self.uglySide.call('ritual_ZNK24QQuickMultiEffectPrivate4blurEv')

  def blurMax(self) -> int:
    """
    Calls Qt's 'int QQuickMultiEffectPrivate::blurMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#blurMax
    """
    #  int QQuickMultiEffectPrivate::blurMax() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate7blurMaxEv',
    )

  def blurMultiplier(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::blurMultiplier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#blurMultiplier
    """
    #  qreal QQuickMultiEffectPrivate::blurMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate14blurMultiplierEv',
    )

  def shadowEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::shadowEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowEnabled
    """
    #  bool QQuickMultiEffectPrivate::shadowEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate13shadowEnabledEv',
    )

  def shadowOpacity(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::shadowOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowOpacity
    """
    #  qreal QQuickMultiEffectPrivate::shadowOpacity() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate13shadowOpacityEv',
    )

  def shadowBlur(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::shadowBlur() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowBlur
    """
    #  qreal QQuickMultiEffectPrivate::shadowBlur() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate10shadowBlurEv',
    )

  def shadowHorizontalOffset(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::shadowHorizontalOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html
    """
    #  qreal QQuickMultiEffectPrivate::shadowHorizontalOffset() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate22shadowHorizontalOffsetEv',
    )

  def shadowVerticalOffset(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::shadowVerticalOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowVerticalOffset
    """
    #  qreal QQuickMultiEffectPrivate::shadowVerticalOffset() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate20shadowVerticalOffsetEv',
    )

  def shadowColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickMultiEffectPrivate::shadowColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickMultiEffectPrivate::shadowColor() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate11shadowColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def shadowScale(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::shadowScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#shadowScale
    """
    #  qreal QQuickMultiEffectPrivate::shadowScale() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate11shadowScaleEv',
    )

  def maskEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::maskEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskEnabled
    """
    #  bool QQuickMultiEffectPrivate::maskEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate11maskEnabledEv',
    )

  def maskSource(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickMultiEffectPrivate::maskSource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskSource

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickMultiEffectPrivate::maskSource() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate10maskSourceEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def maskThresholdMin(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::maskThresholdMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskThresholdMin
    """
    #  qreal QQuickMultiEffectPrivate::maskThresholdMin() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate16maskThresholdMinEv',
    )

  def maskSpreadAtMin(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::maskSpreadAtMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskSpreadAtMin
    """
    #  qreal QQuickMultiEffectPrivate::maskSpreadAtMin() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate15maskSpreadAtMinEv',
    )

  def maskThresholdMax(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::maskThresholdMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskThresholdMax
    """
    #  qreal QQuickMultiEffectPrivate::maskThresholdMax() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate16maskThresholdMaxEv',
    )

  def maskSpreadAtMax(self) -> float:
    """
    Calls Qt's 'qreal QQuickMultiEffectPrivate::maskSpreadAtMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskSpreadAtMax
    """
    #  qreal QQuickMultiEffectPrivate::maskSpreadAtMax() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate15maskSpreadAtMaxEv',
    )

  def maskInverted(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::maskInverted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#maskInverted
    """
    #  bool QQuickMultiEffectPrivate::maskInverted() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate12maskInvertedEv',
    )

  def itemRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickMultiEffectPrivate::itemRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#itemRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickMultiEffectPrivate::itemRect() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate8itemRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def fragmentShader(self) -> str:
    """
    Calls Qt's 'QString QQuickMultiEffectPrivate::fragmentShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#fragmentShader

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickMultiEffectPrivate::fragmentShader() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate14fragmentShaderEv',
    )

  def vertexShader(self) -> str:
    """
    Calls Qt's 'QString QQuickMultiEffectPrivate::vertexShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#vertexShader

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickMultiEffectPrivate::vertexShader() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate12vertexShaderEv',
    )

  def hasProxySource(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiEffectPrivate::hasProxySource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#hasProxySource
    """
    #  bool QQuickMultiEffectPrivate::hasProxySource() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMultiEffectPrivate14hasProxySourceEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiEffectPrivate::m_initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool QQuickMultiEffectPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_initialized', value,
    )

  @m_sourceItem.SET
  def _setM_sourceItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickMultiEffectPrivate::m_sourceItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_sourceItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickMultiEffectPrivate::m_sourceItem
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_sourceItem',
        self._addressOf(value),
    )

  @m_shaderSource.SET
  def _setM_shaderSource(self, value: QGfxSourceProxyME) -> None:
    """
    Writes Qt's data member 'QGfxSourceProxyME *
    QQuickMultiEffectPrivate::m_shaderSource'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGfxSourceProxyME
    if not isinstance(value, (QGfxSourceProxyME, NoneType)):
      raise TypeException(
          'm_shaderSource', value, QGfxSourceProxyME, NoneType)
    #  writes the data member QGfxSourceProxyME *
    #      QQuickMultiEffectPrivate::m_shaderSource
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate14m_shaderSource',
        self._addressOf(value),
    )

  @m_shaderEffect.SET
  def _setM_shaderEffect(self, value: QQuickShaderEffect) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffect *
    QQuickMultiEffectPrivate::m_shaderEffect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickShaderEffect
    if not isinstance(value, (QQuickShaderEffect, NoneType)):
      raise TypeException(
          'm_shaderEffect', value, QQuickShaderEffect, NoneType)
    #  writes the data member QQuickShaderEffect *
    #      QQuickMultiEffectPrivate::m_shaderEffect
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate14m_shaderEffect',
        self._addressOf(value),
    )

  @m_dummyShaderSource.SET
  def _setM_dummyShaderSource(self, value: QQuickShaderEffectSource) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffectSource *
    QQuickMultiEffectPrivate::m_dummyShaderSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickShaderEffectSource
    if not isinstance(value, (QQuickShaderEffectSource, NoneType)):
      raise TypeException(
          'm_dummyShaderSource', value, QQuickShaderEffectSource, NoneType)
    #  writes the data member QQuickShaderEffectSource *
    #      QQuickMultiEffectPrivate::m_dummyShaderSource
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate19m_dummyShaderSource',
        self._addressOf(value),
    )

  @m_blurEffects.SET
  def _setM_blurEffects(self, value: QList[QQuickShaderEffect]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShaderEffect *>
    QQuickMultiEffectPrivate::m_blurEffects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickShaderEffect
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShaderEffect](value)
    if not isinstance(value, QList[QQuickShaderEffect]):
      raise TypeException('m_blurEffects', value, QList[QQuickShaderEffect])
    #  writes the data member QList<QQuickShaderEffect *>
    #      QQuickMultiEffectPrivate::m_blurEffects
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_blurEffects',
        self._valueOf(value),
    )

  @m_autoPaddingEnabled.SET
  def _setM_autoPaddingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickMultiEffectPrivate::m_autoPaddingEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoPaddingEnabled', value, bool)
    #  writes the data member bool
    #      QQuickMultiEffectPrivate::m_autoPaddingEnabled
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate20m_autoPaddingEnabled', value,
    )

  @m_paddingRect.SET
  def _setM_paddingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickMultiEffectPrivate::m_paddingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_paddingRect', value, QRectF)
    #  writes the data member QRectF QQuickMultiEffectPrivate::m_paddingRect
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_paddingRect',
        self._valueOf(value),
    )

  @m_brightness.SET
  def _setM_brightness(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_brightness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_brightness', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_brightness
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_brightness', value,
    )

  @m_contrast.SET
  def _setM_contrast(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_contrast'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_contrast', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_contrast
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate10m_contrast', value,
    )

  @m_saturation.SET
  def _setM_saturation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_saturation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_saturation', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_saturation
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_saturation', value,
    )

  @m_colorization.SET
  def _setM_colorization(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_colorization'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_colorization', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_colorization
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate14m_colorization', value,
    )

  @m_colorizationColor.SET
  def _setM_colorizationColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickMultiEffectPrivate::m_colorizationColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_colorizationColor', value, QColor)
    #  writes the data member QColor
    #      QQuickMultiEffectPrivate::m_colorizationColor
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate19m_colorizationColor',
        self._valueOf(value),
    )

  @m_blurEnabled.SET
  def _setM_blurEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiEffectPrivate::m_blurEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blurEnabled', value, bool)
    #  writes the data member bool QQuickMultiEffectPrivate::m_blurEnabled
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_blurEnabled', value,
    )

  @m_blur.SET
  def _setM_blur(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_blur'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_blur', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_blur
    self.uglySide.call('ritual_set_24QQuickMultiEffectPrivate6m_blur', value)

  @m_blurMax.SET
  def _setM_blurMax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickMultiEffectPrivate::m_blurMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blurMax', value, int)
    #  writes the data member int QQuickMultiEffectPrivate::m_blurMax
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate9m_blurMax', value,
    )

  @m_blurMultiplier.SET
  def _setM_blurMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_blurMultiplier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_blurMultiplier', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_blurMultiplier
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate16m_blurMultiplier', value,
    )

  @m_shadowEnabled.SET
  def _setM_shadowEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiEffectPrivate::m_shadowEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shadowEnabled', value, bool)
    #  writes the data member bool QQuickMultiEffectPrivate::m_shadowEnabled
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate15m_shadowEnabled', value,
    )

  @m_shadowOpacity.SET
  def _setM_shadowOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_shadowOpacity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowOpacity', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_shadowOpacity
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate15m_shadowOpacity', value,
    )

  @m_shadowBlur.SET
  def _setM_shadowBlur(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_shadowBlur'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowBlur', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_shadowBlur
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_shadowBlur', value,
    )

  @m_shadowHorizontalOffset.SET
  def _setM_shadowHorizontalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_shadowHorizontalOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowHorizontalOffset', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_shadowHorizontalOffset
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate24m_shadowHorizontalOffset',
        value,
    )

  @m_shadowVerticalOffset.SET
  def _setM_shadowVerticalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_shadowVerticalOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowVerticalOffset', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_shadowVerticalOffset
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate22m_shadowVerticalOffset',
        value,
    )

  @m_shadowColor.SET
  def _setM_shadowColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickMultiEffectPrivate::m_shadowColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_shadowColor', value, QColor)
    #  writes the data member QColor QQuickMultiEffectPrivate::m_shadowColor
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_shadowColor',
        self._valueOf(value),
    )

  @m_shadowScale.SET
  def _setM_shadowScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMultiEffectPrivate::m_shadowScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowScale', value, int, float)
    #  writes the data member qreal QQuickMultiEffectPrivate::m_shadowScale
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_shadowScale', value,
    )

  @m_maskEnabled.SET
  def _setM_maskEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiEffectPrivate::m_maskEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_maskEnabled', value, bool)
    #  writes the data member bool QQuickMultiEffectPrivate::m_maskEnabled
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_maskEnabled', value,
    )

  @m_maskSourceItem.SET
  def _setM_maskSourceItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickMultiEffectPrivate::m_maskSourceItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_maskSourceItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickMultiEffectPrivate::m_maskSourceItem
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate16m_maskSourceItem',
        self._addressOf(value),
    )

  @m_maskThresholdMin.SET
  def _setM_maskThresholdMin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskThresholdMin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maskThresholdMin', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_maskThresholdMin
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate18m_maskThresholdMin', value,
    )

  @m_maskSpreadAtMin.SET
  def _setM_maskSpreadAtMin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskSpreadAtMin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maskSpreadAtMin', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_maskSpreadAtMin
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate17m_maskSpreadAtMin', value,
    )

  @m_maskThresholdMax.SET
  def _setM_maskThresholdMax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskThresholdMax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maskThresholdMax', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_maskThresholdMax
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate18m_maskThresholdMax', value,
    )

  @m_maskSpreadAtMax.SET
  def _setM_maskSpreadAtMax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickMultiEffectPrivate::m_maskSpreadAtMax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maskSpreadAtMax', value, int, float)
    #  writes the data member qreal
    #      QQuickMultiEffectPrivate::m_maskSpreadAtMax
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate17m_maskSpreadAtMax', value,
    )

  @m_maskInverted.SET
  def _setM_maskInverted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiEffectPrivate::m_maskInverted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_maskInverted', value, bool)
    #  writes the data member bool QQuickMultiEffectPrivate::m_maskInverted
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate14m_maskInverted', value,
    )

  @m_blurLevel.SET
  def _setM_blurLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickMultiEffectPrivate::m_blurLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blurLevel', value, int)
    #  writes the data member int QQuickMultiEffectPrivate::m_blurLevel
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate11m_blurLevel', value,
    )

  @m_vertShader.SET
  def _setM_vertShader(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickMultiEffectPrivate::m_vertShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_vertShader', value, str)
    #  writes the data member QString QQuickMultiEffectPrivate::m_vertShader
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_vertShader', value,
    )

  @m_fragShader.SET
  def _setM_fragShader(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickMultiEffectPrivate::m_fragShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fragShader', value, str)
    #  writes the data member QString QQuickMultiEffectPrivate::m_fragShader
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate12m_fragShader', value,
    )

  @m_firstBlurItemSize.SET
  def _setM_firstBlurItemSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QQuickMultiEffectPrivate::m_firstBlurItemSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_firstBlurItemSize', value, QSizeF)
    #  writes the data member QSizeF
    #      QQuickMultiEffectPrivate::m_firstBlurItemSize
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate19m_firstBlurItemSize',
        self._valueOf(value),
    )

  @m_blurWeight1.SET
  def _setM_blurWeight1(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    QQuickMultiEffectPrivate::m_blurWeight1'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_blurWeight1', value, QVector4D)
    #  writes the data member QVector4D
    #      QQuickMultiEffectPrivate::m_blurWeight1
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_blurWeight1',
        self._valueOf(value),
    )

  @m_blurWeight2.SET
  def _setM_blurWeight2(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickMultiEffectPrivate::m_blurWeight2'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_blurWeight2', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickMultiEffectPrivate::m_blurWeight2
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate13m_blurWeight2',
        self._valueOf(value),
    )

  @m_shadowBlurWeight1.SET
  def _setM_shadowBlurWeight1(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    QQuickMultiEffectPrivate::m_shadowBlurWeight1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_shadowBlurWeight1', value, QVector4D)
    #  writes the data member QVector4D
    #      QQuickMultiEffectPrivate::m_shadowBlurWeight1
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate19m_shadowBlurWeight1',
        self._valueOf(value),
    )

  @m_shadowBlurWeight2.SET
  def _setM_shadowBlurWeight2(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickMultiEffectPrivate::m_shadowBlurWeight2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_shadowBlurWeight2', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickMultiEffectPrivate::m_shadowBlurWeight2
    self.uglySide.call(
        'ritual_set_24QQuickMultiEffectPrivate19m_shadowBlurWeight2',
        self._valueOf(value),
    )

  @overload(float)
  def setBrightness(self, brightness: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setBrightness(qreal
    brightness)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setBrightness

    Parameters
    ----------

    brightness : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setBrightness(qreal brightness)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate13setBrightnessEd', brightness,
    )

  @overload(float)
  def setContrast(self, contrast: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setContrast(qreal contrast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setContrast

    Parameters
    ----------

    contrast : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setContrast(qreal contrast)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate11setContrastEd', contrast,
    )

  @overload(float)
  def setSaturation(self, saturation: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setSaturation(qreal
    saturation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setSaturation

    Parameters
    ----------

    saturation : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setSaturation(qreal saturation)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate13setSaturationEd', saturation,
    )

  @overload(float)
  def setColorization(self, colorization: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setColorization(qreal
    colorization)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setColorization

    Parameters
    ----------

    colorization : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setColorization(qreal colorization)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate15setColorizationEd',
        colorization,
    )

  @overload(QColor)
  def setColorizationColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setColorizationColor(const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setColorizationColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickMultiEffectPrivate::setColorizationColor(const QColor
    #      &color)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate20setColorizationColorERK6QColo'
        'r',
        self._valueOf(color),
    )

  @overload(float)
  def setBlur(self, blur: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setBlur(qreal blur)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setBlur

    Parameters
    ----------

    blur : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setBlur(qreal blur)
    self.uglySide.call('ritual_ZN24QQuickMultiEffectPrivate7setBlurEd', blur)

  @overload(float)
  def setShadowOpacity(self, shadowOpacity: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setShadowOpacity(qreal
    shadowOpacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setShadowOpacity

    Parameters
    ----------

    shadowOpacity : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setShadowOpacity(qreal shadowOpacity)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate16setShadowOpacityEd',
        shadowOpacity,
    )

  @overload(float)
  def setShadowBlur(self, shadowBlur: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setShadowBlur(qreal
    shadowBlur)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setShadowBlur

    Parameters
    ----------

    shadowBlur : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setShadowBlur(qreal shadowBlur)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate13setShadowBlurEd', shadowBlur,
    )

  @overload(float)
  def setShadowHorizontalOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void
    QQuickMultiEffectPrivate::setShadowHorizontalOffset(qreal offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setShadowHorizontalOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate25setShadowHorizontalOffsetEd',
        offset,
    )

  @overload(float)
  def setShadowVerticalOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setShadowVerticalOffset(qreal
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setShadowVerticalOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate23setShadowVerticalOffsetEd',
        offset,
    )

  @overload(QColor)
  def setShadowColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setShadowColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setShadowColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickMultiEffectPrivate::setShadowColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate14setShadowColorERK6QColor',
        self._valueOf(color),
    )

  @overload(float)
  def setShadowScale(self, shadowScale: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setShadowScale(qreal
    shadowScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setShadowScale

    Parameters
    ----------

    shadowScale : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setShadowScale(qreal shadowScale)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate14setShadowScaleEd', shadowScale,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setMaskSource(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskSource(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskSource

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiEffectPrivate::setMaskSource(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate13setMaskSourceEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(float)
  def setMaskThresholdMin(self, threshold: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskThresholdMin(qreal
    threshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskThresholdMin

    Parameters
    ----------

    threshold : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setMaskThresholdMin(qreal threshold)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate19setMaskThresholdMinEd',
        threshold,
    )

  @overload(float)
  def setMaskSpreadAtMin(self, spread: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskSpreadAtMin(qreal
    spread)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskSpreadAtMin

    Parameters
    ----------

    spread : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setMaskSpreadAtMin(qreal spread)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate18setMaskSpreadAtMinEd', spread,
    )

  @overload(float)
  def setMaskThresholdMax(self, threshold: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskThresholdMax(qreal
    threshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskThresholdMax

    Parameters
    ----------

    threshold : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setMaskThresholdMax(qreal threshold)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate19setMaskThresholdMaxEd',
        threshold,
    )

  @overload(float)
  def setMaskSpreadAtMax(self, spread: float) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskSpreadAtMax(qreal
    spread)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskSpreadAtMax

    Parameters
    ----------

    spread : float
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setMaskSpreadAtMax(qreal spread)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate18setMaskSpreadAtMaxEd', spread,
    )

  @overload(bool)
  def setMaskInverted(self, inverted: bool) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::setMaskInverted(bool
    inverted)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#setMaskInverted

    Parameters
    ----------

    inverted : bool
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::setMaskInverted(bool inverted)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate15setMaskInvertedEb', inverted,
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
    Qt's 'QQuickMultiEffectPrivate::QQuickMultiEffectPrivate()': leans on
    'QGfxSourceProxyME::inputChanged()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickMultiEffectPrivate::QQuickMultiEffectPrivate()': leans on "
        "'QGfxSourceProxyME::inputChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def q_func(self) -> Optional[QQuickMultiEffect]:
    """
    Calls Qt's 'QQuickMultiEffect *QQuickMultiEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#q_func

    Returns
    -------

    Optional[QQuickMultiEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMultiEffect *QQuickMultiEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate6q_funcEv',
    )
    from . import QQuickMultiEffect
    return QQuickMultiEffect._cuteAt(address)

  def updateMaskThresholdSpread(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateMaskThresholdSpread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html
    """
    #  void QQuickMultiEffectPrivate::updateMaskThresholdSpread()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate25updateMaskThresholdSpreadEv',
    )

  def updateCenterOffset(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateCenterOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#updateCenterOffset
    """
    #  void QQuickMultiEffectPrivate::updateCenterOffset()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate18updateCenterOffsetEv',
    )

  def updateShadowOffset(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateShadowOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#updateShadowOffset
    """
    #  void QQuickMultiEffectPrivate::updateShadowOffset()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate18updateShadowOffsetEv',
    )

  def updateColorizationColor(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateColorizationColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html
    """
    #  void QQuickMultiEffectPrivate::updateColorizationColor()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate23updateColorizationColorEv',
    )

  def updateShadowColor(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateShadowColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#updateShadowColor
    """
    #  void QQuickMultiEffectPrivate::updateShadowColor()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate17updateShadowColorEv',
    )

  @overload(float)
  def calculateLod(self, blurAmount: float) -> float:
    """
    Calls Qt's 'float QQuickMultiEffectPrivate::calculateLod(float
    blurAmount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#calculateLod

    Parameters
    ----------

    blurAmount : float
      Passed on as it is.
    """
    #  float QQuickMultiEffectPrivate::calculateLod(float blurAmount)
    return self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate12calculateLodEf', blurAmount,
    )

  @overload(float)
  def blurWeight(self, v: float) -> float:
    """
    Calls Qt's 'float QQuickMultiEffectPrivate::blurWeight(float v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#blurWeight

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  float QQuickMultiEffectPrivate::blurWeight(float v)
    return self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate10blurWeightEf', v,
    )

  @overload(float, QVector4D, QVector2D)
  def getBlurWeights(
      self,
      blurLod: float,
      blurWeight1: QVector4D,
      blurWeight2: QVector2D,
  ) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::getBlurWeights(float blurLod,
    QVector4D &blurWeight1, QVector2D &blurWeight2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#getBlurWeights

    Parameters
    ----------

    blurLod : float
      Passed on as it is.

    blurWeight1 : QVector4D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    blurWeight2 : QVector2D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickMultiEffectPrivate::getBlurWeights(float blurLod, QVector4D
    #      &blurWeight1, QVector2D &blurWeight2)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate14getBlurWeightsEfR9QVector4DR9'
        'QVector2D',
        blurLod, self._addressOf(blurWeight1), self._addressOf(blurWeight2),
    )

  def updateBlurWeights(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateBlurWeights()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html#updateBlurWeights
    """
    #  void QQuickMultiEffectPrivate::updateBlurWeights()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate17updateBlurWeightsEv',
    )

  def updateShadowBlurWeights(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateShadowBlurWeights()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html
    """
    #  void QQuickMultiEffectPrivate::updateShadowBlurWeights()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate23updateShadowBlurWeightsEv',
    )

  @overload(int)
  def updateBlurItemsAmount(self, blurLevel: int) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateBlurItemsAmount(int
    blurLevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html

    Parameters
    ----------

    blurLevel : int
      Passed on as it is.
    """
    #  void QQuickMultiEffectPrivate::updateBlurItemsAmount(int blurLevel)
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate21updateBlurItemsAmountEi',
        blurLevel,
    )

  def updateProxyActiveCheck(self) -> None:
    """
    Calls Qt's 'void QQuickMultiEffectPrivate::updateProxyActiveCheck()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultieffectprivate.html
    """
    #  void QQuickMultiEffectPrivate::updateProxyActiveCheck()
    self.uglySide.call(
        'ritual_ZN24QQuickMultiEffectPrivate22updateProxyActiveCheckEv',
    )

  @staticmethod
  def handleGeometryChange(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::handleGeometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)': leans on
    'QGfxSourceProxyME::activeChanged()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.handleGeometryChange' has no cute "
        "function yet. Qt's 'void "
        "QQuickMultiEffectPrivate::handleGeometryChange(const QRectF "
        "&newGeometry, const QRectF &oldGeometry)': leans on "
        "'QGfxSourceProxyME::activeChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def handleItemChange(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickMultiEffectPrivate::handleItemChange(QQuickItem::ItemChange change,
    const QQuickItem::ItemChangeData &value)': leans on
    'QGfxSourceProxyME::activeChanged()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.handleItemChange' has no cute function "
        "yet. Qt's 'void "
        "QQuickMultiEffectPrivate::handleItemChange(QQuickItem::ItemChange "
        "change, const QQuickItem::ItemChangeData &value)': leans on "
        "'QGfxSourceProxyME::activeChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::initialize()': leans on
    'QGfxSourceProxyME::activeChanged()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.initialize' has no cute function yet. "
        "Qt's 'void QQuickMultiEffectPrivate::initialize()': leans on "
        "'QGfxSourceProxyME::activeChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def itemDestroyed(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::itemDestroyed(QQuickItem *item)':
    leans on 'QGfxSourceProxyME::inputChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.itemDestroyed' has no cute function yet. "
        "Qt's 'void QQuickMultiEffectPrivate::itemDestroyed(QQuickItem "
        "*item)': leans on 'QGfxSourceProxyME::inputChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def proxyOutputChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::proxyOutputChanged()': leans on
    'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.proxyOutputChanged' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::proxyOutputChanged()': "
        "leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setAutoPaddingEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setAutoPaddingEnabled(bool
    enabled)': leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setAutoPaddingEnabled' has no cute "
        "function yet. Qt's 'void "
        "QQuickMultiEffectPrivate::setAutoPaddingEnabled(bool enabled)': "
        "leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setBlurEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setBlurEnabled(bool enabled)': leans
    on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setBlurEnabled' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::setBlurEnabled(bool "
        "enabled)': leans on 'QGfxSourceProxyME::sourceRectChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setBlurMax(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setBlurMax(int blurMax)': leans on
    'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setBlurMax' has no cute function yet. "
        "Qt's 'void QQuickMultiEffectPrivate::setBlurMax(int blurMax)': "
        "leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setBlurMultiplier(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setBlurMultiplier(qreal
    blurMultiplier)': leans on 'QGfxSourceProxyME::sourceRectChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setBlurMultiplier' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::setBlurMultiplier(qreal "
        "blurMultiplier)': leans on "
        "'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setMaskEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setMaskEnabled(bool enabled)': leans
    on 'QQuickMultiEffectPrivate::updateEffectShaders()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setMaskEnabled' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::setMaskEnabled(bool "
        "enabled)': leans on "
        "'QQuickMultiEffectPrivate::updateEffectShaders()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setPaddingRect(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setPaddingRect(const QRectF &rect)':
    leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setPaddingRect' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::setPaddingRect(const "
        "QRectF &rect)': leans on 'QGfxSourceProxyME::sourceRectChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setShadowEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setShadowEnabled(bool enabled)':
    leans on 'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setShadowEnabled' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::setShadowEnabled(bool "
        "enabled)': leans on 'QGfxSourceProxyME::sourceRectChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setSource(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::setSource(QQuickItem *item)': leans
    on 'QGfxSourceProxyME::inputChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.setSource' has no cute function yet. "
        "Qt's 'void QQuickMultiEffectPrivate::setSource(QQuickItem *item)': "
        "leans on 'QGfxSourceProxyME::inputChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def updateBlurItemSizes(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::updateBlurItemSizes(bool
    forceUpdate)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'lcQuickEffect'.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.updateBlurItemSizes' has no cute "
        "function yet. Qt's 'void "
        "QQuickMultiEffectPrivate::updateBlurItemSizes(bool forceUpdate)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'lcQuickEffect'.")

  @staticmethod
  def updateBlurLevel(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::updateBlurLevel(bool forceUpdate)':
    leans on 'QQuickMultiEffectPrivate::updateBlurItemSizes(bool)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.updateBlurLevel' has no cute function "
        "yet. Qt's 'void QQuickMultiEffectPrivate::updateBlurLevel(bool "
        "forceUpdate)': leans on "
        "'QQuickMultiEffectPrivate::updateBlurItemSizes(bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateEffectShaders(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::updateEffectShaders()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcQuickEffect'.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.updateEffectShaders' has no cute "
        "function yet. Qt's 'void "
        "QQuickMultiEffectPrivate::updateEffectShaders()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'lcQuickEffect'.")

  @staticmethod
  def updateSourcePadding(*__, **_) -> Never:
    """
    Qt's 'void QQuickMultiEffectPrivate::updateSourcePadding()': leans on
    'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickMultiEffectPrivate.updateSourcePadding' has no cute "
        "function yet. Qt's 'void "
        "QQuickMultiEffectPrivate::updateSourcePadding()': leans on "
        "'QGfxSourceProxyME::sourceRectChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
