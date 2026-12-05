"""
QSSGRenderParticles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderParticles to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderParticles(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderParticles: a plain Python object standing
  in front of one C++ QSSGRenderParticles.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderParticles is
  built on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderParticles yet. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QSSGRenderParticles that
  Python can read are attributes, 15 in all: 'm_particleBuffer',
  'm_blendMode', 'm_sprite', 'm_spriteImageCount', 'm_depthBiasSq',
  'm_sizeModifier', 'm_alphaFade', 'm_texcoordScale', 'm_blendImages',
  'm_billboard', 'm_hasTransparency', 'm_depthSorting', 'm_colorTable',
  'm_featureLevel', 'm_castsReflections'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderParticles::~QSSGRenderParticles()': the destructor:
    Python never removes a C++ QSSGRenderParticles.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderParticles is created at the first use, not by
    'QSSGRenderParticles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderParticles.
  """

  #  The enums Qt writes inside QSSGRenderParticles, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BlendMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderParticles::BlendMode' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    SourceOver = Kee[int](0)
    Screen = Kee[int](1)
    Multiply = Kee[int](2)

  class FeatureLevel(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderParticles::FeatureLevel' of Qt, with the 12 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Simple = Kee[int](0)
    Mapped = Kee[int](1)
    Animated = Kee[int](2)
    SimpleVLight = Kee[int](3)
    MappedVLight = Kee[int](4)
    AnimatedVLight = Kee[int](5)
    Line = Kee[int](6)
    LineMapped = Kee[int](7)
    LineAnimated = Kee[int](8)
    LineVLight = Kee[int](9)
    LineMappedVLight = Kee[int](10)
    LineAnimatedVLight = Kee[int](11)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderParticles'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderParticles, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_particleBuffer = Field()
  m_blendMode = Field()
  m_sprite = Field()
  m_spriteImageCount = Field()
  m_depthBiasSq = Field()
  m_sizeModifier = Field()
  m_alphaFade = Field()
  m_texcoordScale = Field()
  m_blendImages = Field()
  m_billboard = Field()
  m_hasTransparency = Field()
  m_depthSorting = Field()
  m_colorTable = Field()
  m_featureLevel = Field()
  m_castsReflections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particleBuffer.GET
  def _getM_particleBuffer(self) -> QSSGParticleBuffer:
    """
    Reads Qt's data member 'QSSGParticleBuffer
    QSSGRenderParticles::m_particleBuffer' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderParticles. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGParticleBuffer
    #      QSSGRenderParticles::m_particleBuffer
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderParticles16m_particleBuffer',
    )
    from . import QSSGParticleBuffer
    return QSSGParticleBuffer._cuteInside(address, self)

  @m_blendMode.GET
  def _getM_blendMode(self) -> BlendMode:
    """
    Reads Qt's data member 'QSSGRenderParticles::BlendMode
    QSSGRenderParticles::m_blendMode'.
    """
    #  reads the data member QSSGRenderParticles::BlendMode
    #      QSSGRenderParticles::m_blendMode
    return QSSGRenderParticles.BlendMode(self.uglySide.call(
        'ritual_get_19QSSGRenderParticles11m_blendMode',
    ))

  @m_sprite.GET
  def _getM_sprite(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage * QSSGRenderParticles::m_sprite'.
    """
    #  reads the data member QSSGRenderImage * QSSGRenderParticles::m_sprite
    address = self.uglySide.call('ritual_get_19QSSGRenderParticles8m_sprite')
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @m_spriteImageCount.GET
  def _getM_spriteImageCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderParticles::m_spriteImageCount'.
    """
    #  reads the data member int QSSGRenderParticles::m_spriteImageCount
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles18m_spriteImageCount',
    )

  @m_depthBiasSq.GET
  def _getM_depthBiasSq(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderParticles::m_depthBiasSq'.
    """
    #  reads the data member float QSSGRenderParticles::m_depthBiasSq
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles13m_depthBiasSq',
    )

  @m_sizeModifier.GET
  def _getM_sizeModifier(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderParticles::m_sizeModifier'.
    """
    #  reads the data member float QSSGRenderParticles::m_sizeModifier
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles14m_sizeModifier',
    )

  @m_alphaFade.GET
  def _getM_alphaFade(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderParticles::m_alphaFade'.
    """
    #  reads the data member float QSSGRenderParticles::m_alphaFade
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles11m_alphaFade',
    )

  @m_texcoordScale.GET
  def _getM_texcoordScale(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderParticles::m_texcoordScale'.
    """
    #  reads the data member float QSSGRenderParticles::m_texcoordScale
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles15m_texcoordScale',
    )

  @m_blendImages.GET
  def _getM_blendImages(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderParticles::m_blendImages'.
    """
    #  reads the data member bool QSSGRenderParticles::m_blendImages
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles13m_blendImages',
    )

  @m_billboard.GET
  def _getM_billboard(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderParticles::m_billboard'.
    """
    #  reads the data member bool QSSGRenderParticles::m_billboard
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles11m_billboard',
    )

  @m_hasTransparency.GET
  def _getM_hasTransparency(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderParticles::m_hasTransparency'.
    """
    #  reads the data member bool QSSGRenderParticles::m_hasTransparency
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles17m_hasTransparency',
    )

  @m_depthSorting.GET
  def _getM_depthSorting(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderParticles::m_depthSorting'.
    """
    #  reads the data member bool QSSGRenderParticles::m_depthSorting
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles14m_depthSorting',
    )

  @m_colorTable.GET
  def _getM_colorTable(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderParticles::m_colorTable'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderParticles::m_colorTable
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderParticles12m_colorTable',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @m_featureLevel.GET
  def _getM_featureLevel(self) -> FeatureLevel:
    """
    Reads Qt's data member 'QSSGRenderParticles::FeatureLevel
    QSSGRenderParticles::m_featureLevel'.
    """
    #  reads the data member QSSGRenderParticles::FeatureLevel
    #      QSSGRenderParticles::m_featureLevel
    return QSSGRenderParticles.FeatureLevel(self.uglySide.call(
        'ritual_get_19QSSGRenderParticles14m_featureLevel',
    ))

  @m_castsReflections.GET
  def _getM_castsReflections(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderParticles::m_castsReflections'.
    """
    #  reads the data member bool QSSGRenderParticles::m_castsReflections
    return self.uglySide.call(
        'ritual_get_19QSSGRenderParticles18m_castsReflections',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particleBuffer.SET
  def _setM_particleBuffer(self, value: QSSGParticleBuffer) -> None:
    """
    Writes Qt's data member 'QSSGParticleBuffer
    QSSGRenderParticles::m_particleBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGParticleBuffer
    if not isinstance(value, QSSGParticleBuffer):
      raise TypeException('m_particleBuffer', value, QSSGParticleBuffer)
    #  writes the data member QSSGParticleBuffer
    #      QSSGRenderParticles::m_particleBuffer
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles16m_particleBuffer',
        self._valueOf(value),
    )

  @m_blendMode.SET
  def _setM_blendMode(self, value: BlendMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderParticles::BlendMode
    QSSGRenderParticles::m_blendMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderParticles.BlendMode):
      raise TypeException(
          'm_blendMode', value, QSSGRenderParticles.BlendMode)
    #  writes the data member QSSGRenderParticles::BlendMode
    #      QSSGRenderParticles::m_blendMode
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles11m_blendMode', value.value,
    )

  @m_sprite.SET
  def _setM_sprite(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderParticles::m_sprite'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('m_sprite', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage * QSSGRenderParticles::m_sprite
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles8m_sprite', self._addressOf(value),
    )

  @m_spriteImageCount.SET
  def _setM_spriteImageCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderParticles::m_spriteImageCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_spriteImageCount', value, int)
    #  writes the data member int QSSGRenderParticles::m_spriteImageCount
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles18m_spriteImageCount', value,
    )

  @m_depthBiasSq.SET
  def _setM_depthBiasSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderParticles::m_depthBiasSq'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depthBiasSq', value, int, float)
    #  writes the data member float QSSGRenderParticles::m_depthBiasSq
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles13m_depthBiasSq', value,
    )

  @m_sizeModifier.SET
  def _setM_sizeModifier(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderParticles::m_sizeModifier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sizeModifier', value, int, float)
    #  writes the data member float QSSGRenderParticles::m_sizeModifier
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles14m_sizeModifier', value,
    )

  @m_alphaFade.SET
  def _setM_alphaFade(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderParticles::m_alphaFade'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alphaFade', value, int, float)
    #  writes the data member float QSSGRenderParticles::m_alphaFade
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles11m_alphaFade', value,
    )

  @m_texcoordScale.SET
  def _setM_texcoordScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderParticles::m_texcoordScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_texcoordScale', value, int, float)
    #  writes the data member float QSSGRenderParticles::m_texcoordScale
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles15m_texcoordScale', value,
    )

  @m_blendImages.SET
  def _setM_blendImages(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderParticles::m_blendImages'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blendImages', value, bool)
    #  writes the data member bool QSSGRenderParticles::m_blendImages
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles13m_blendImages', value,
    )

  @m_billboard.SET
  def _setM_billboard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderParticles::m_billboard'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_billboard', value, bool)
    #  writes the data member bool QSSGRenderParticles::m_billboard
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles11m_billboard', value,
    )

  @m_hasTransparency.SET
  def _setM_hasTransparency(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderParticles::m_hasTransparency'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasTransparency', value, bool)
    #  writes the data member bool QSSGRenderParticles::m_hasTransparency
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles17m_hasTransparency', value,
    )

  @m_depthSorting.SET
  def _setM_depthSorting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderParticles::m_depthSorting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthSorting', value, bool)
    #  writes the data member bool QSSGRenderParticles::m_depthSorting
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles14m_depthSorting', value,
    )

  @m_colorTable.SET
  def _setM_colorTable(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderParticles::m_colorTable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('m_colorTable', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderParticles::m_colorTable
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles12m_colorTable',
        self._addressOf(value),
    )

  @m_featureLevel.SET
  def _setM_featureLevel(self, value: FeatureLevel) -> None:
    """
    Writes Qt's data member 'QSSGRenderParticles::FeatureLevel
    QSSGRenderParticles::m_featureLevel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderParticles.FeatureLevel):
      raise TypeException(
          'm_featureLevel', value, QSSGRenderParticles.FeatureLevel)
    #  writes the data member QSSGRenderParticles::FeatureLevel
    #      QSSGRenderParticles::m_featureLevel
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles14m_featureLevel', value.value,
    )

  @m_castsReflections.SET
  def _setM_castsReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderParticles::m_castsReflections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castsReflections', value, bool)
    #  writes the data member bool QSSGRenderParticles::m_castsReflections
    self.uglySide.call(
        'ritual_set_19QSSGRenderParticles18m_castsReflections', value,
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
    'QSSGRenderParticles::QSSGRenderParticles()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderparticles.html#QSSGRenderParticles
    """
    #  QSSGRenderParticles::QSSGRenderParticles()
    self._noteCreation(QSSGRenderParticles, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRenderParticlesC1Ev',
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
