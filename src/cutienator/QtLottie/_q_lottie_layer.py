"""
QLottieLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottielayer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLottieLayer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QLottieBase
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLottieBasicTransform, QLottieRenderer
  from ..QtCore import QJsonArray, QJsonObject, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonArray = WAIT['QJsonArray']
  QJsonObject = WAIT['QJsonObject']
  QLottieRenderer = WAIT['QLottieRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieLayer(QLottieBase):
  """
  The cute side of Qt's QLottieLayer: a plain Python object standing in front
  of one C++ QLottieLayer.

  It is built on the cute 'QLottieBase', as Qt's QLottieLayer is built on
  Qt's QLottieBase, and has everything that class has.

  C++ hands a QLottieLayer around as a copy, so every C++ QLottieLayer behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieLayer that has a ritual and that Python can
  call so far, 28 names in all: 'clone', 'construct', 'constructMaskLayer',
  'constructLayers', 'active', 'parse', 'updateProperties', 'render',
  'findChild', 'isUsingMatteLayer', 'isMatteLayer', 'matteMode',
  'isAutoOrienting', 'layerId', 'transform', 'hasLinkedLayer',
  'linkedLayerId', 'applyLayerTransform', 'layerSize', 'startFrame',
  'endFrame', 'frameOffset', 'timeStretch', 'checkedCast', 'renderEffects',
  'resolveLinkedLayer', 'linkedLayer', 'parseEffects'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QLottieLayer
  that Python can read are attributes, 18 in all: 'm_layerIndex',
  'm_startFrame', 'm_endFrame', 'm_startTime', 'm_blendMode', 'm_autoOrient',
  'm_3dLayer', 'm_effects', 'm_stretch', 'm_layerTransform',
  'm_hasLinkedLayer', 'm_linkedLayerId', 'm_isMatte', 'm_matteMode',
  'm_isActive', 'm_size', 'm_applyingLayerTransform', 'm_linkedLayer'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieLayer::~QLottieLayer()': the destructor: Python removes its
    C++ QLottieLayer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieLayer is created at the first use, not by
    'QLottieLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieLayer back gives a copy the ritual made for
    Python, in a new cute QLottieLayer.
  """

  #  The enums Qt writes inside QLottieLayer, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class MatteClipMode(CuteNum):
    """
    The enum 'QLottieLayer::MatteClipMode' of Qt, with the 5 names Qt gives
    in it.
    """

    NoClip = Kee[int](0)
    Alpha = Kee[int](1)
    InvertedAlpha = Kee[int](2)
    Luminence = Kee[int](3)
    InvertedLuminence = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QJsonObject)
  def construct(definition: QJsonObject) -> Optional[QLottieLayer]:
    """
    Calls Qt's 'QLottieLayer *QLottieLayer::construct(QJsonObject
    definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#construct

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    Returns
    -------

    Optional[QLottieLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieLayer *QLottieLayer::construct(QJsonObject definition)
    address = Rituals.callFrom(
        'QtLottie', 'ritual_ZN12QLottieLayer9constructE11QJsonObject',
        CuteMixin._valueOf(definition),
    )
    return QLottieLayer._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def constructMaskLayer(
      layer: Optional[QLottieLayer],
  ) -> Optional[QLottieLayer]:
    """
    Calls Qt's 'QLottieLayer *QLottieLayer::constructMaskLayer(QLottieLayer
    *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottielayer.html#constructMaskLayer

    Parameters
    ----------

    layer : Optional[QLottieLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLottieLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieLayer *QLottieLayer::constructMaskLayer(QLottieLayer *layer)
    address = Rituals.callFrom(
        'QtLottie', 'ritual_ZN12QLottieLayer18constructMaskLayerEPS_',
        CuteMixin._addressOf(layer),
    )
    return QLottieLayer._cuteAt(address)

  @staticmethod
  @overload(QJsonArray, QLottieBase, QMap[str, QJsonObject])
  @overload(QJsonArray, NoneType, QMap[str, QJsonObject])
  def constructLayers(
      jsonLayers: QJsonArray,
      parent: Optional[QLottieBase],
      assets: QMap[str, QJsonObject],
  ) -> int:
    """
    Calls Qt's 'int QLottieLayer::constructLayers(QJsonArray jsonLayers,
    QLottieBase *parent, const QMap<QString, QJsonObject> &assets)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#constructLayers

    Parameters
    ----------

    jsonLayers : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    parent : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    assets : QMap[str, QJsonObject]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  int QLottieLayer::constructLayers(QJsonArray jsonLayers, QLottieBase
    #      *parent, const QMap<QString, QJsonObject> &assets)
    return Rituals.callFrom(
        'QtLottie',
        'ritual_ZN12QLottieLayer15constructLayersE10QJsonArrayP11QLottieBas'
        'eRK4QMapI7QString11QJsonObjectE',
        CuteMixin._valueOf(jsonLayers), CuteMixin._addressOf(parent),
        CuteMixin._valueOf(assets),
    )

  @staticmethod
  @overload(QLottieBase)
  @overload(NoneType)
  def checkedCast(node: Optional[QLottieBase]) -> Optional[QLottieLayer]:
    """
    Calls Qt's 'const QLottieLayer *QLottieLayer::checkedCast(const
    QLottieBase *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#checkedCast

    Parameters
    ----------

    node : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLottieLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QLottieLayer *QLottieLayer::checkedCast(const QLottieBase *node)
    address = Rituals.callFrom(
        'QtLottie', 'ritual_ZN12QLottieLayer11checkedCastEPK11QLottieBase',
        CuteMixin._addressOf(node),
    )
    return QLottieLayer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieLayer'

  #  A C++ QLottieLayer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLottieLayer'

  #  The functions Qt calls itself that QLottieLayer is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'resolveLinkedLayer': (
          ('_ZN12QLottieLayer18resolveLinkedLayerEv',
           ('address', 'address', 'QtLottie:QLottieLayer'),
           ()),
      ),
      'linkedLayer': (
          ('_ZNK12QLottieLayer11linkedLayerEv',
           ('address', 'address', 'QtLottie:QLottieLayer'),
           ()),
      ),
  }

  #  Qt's '~QLottieLayer()'. Naming it makes this a value class: Python owns
  #  every C++ QLottieLayer behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QLottieLayerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieLayer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_layerIndex = Field()
  m_startFrame = Field()
  m_endFrame = Field()
  m_startTime = Field()
  m_blendMode = Field()
  m_autoOrient = Field()
  m_3dLayer = Field()
  m_effects = Field()
  m_stretch = Field()
  m_layerTransform = Field()
  m_hasLinkedLayer = Field()
  m_linkedLayerId = Field()
  m_isMatte = Field()
  m_matteMode = Field()
  m_isActive = Field()
  m_size = Field()
  m_applyingLayerTransform = Field()
  m_linkedLayer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layerIndex.GET
  def _getM_layerIndex(self) -> int:
    """
    Reads Qt's data member 'int QLottieLayer::m_layerIndex'.
    """
    #  reads the data member int QLottieLayer::m_layerIndex
    return self.uglySide.call('ritual_get_12QLottieLayer12m_layerIndex')

  @m_startFrame.GET
  def _getM_startFrame(self) -> int:
    """
    Reads Qt's data member 'int QLottieLayer::m_startFrame'.
    """
    #  reads the data member int QLottieLayer::m_startFrame
    return self.uglySide.call('ritual_get_12QLottieLayer12m_startFrame')

  @m_endFrame.GET
  def _getM_endFrame(self) -> int:
    """
    Reads Qt's data member 'int QLottieLayer::m_endFrame'.
    """
    #  reads the data member int QLottieLayer::m_endFrame
    return self.uglySide.call('ritual_get_12QLottieLayer10m_endFrame')

  @m_startTime.GET
  def _getM_startTime(self) -> float:
    """
    Reads Qt's data member 'qreal QLottieLayer::m_startTime'.
    """
    #  reads the data member qreal QLottieLayer::m_startTime
    return self.uglySide.call('ritual_get_12QLottieLayer11m_startTime')

  @m_blendMode.GET
  def _getM_blendMode(self) -> int:
    """
    Reads Qt's data member 'int QLottieLayer::m_blendMode'.
    """
    #  reads the data member int QLottieLayer::m_blendMode
    return self.uglySide.call('ritual_get_12QLottieLayer11m_blendMode')

  @m_autoOrient.GET
  def _getM_autoOrient(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_autoOrient'.
    """
    #  reads the data member bool QLottieLayer::m_autoOrient
    return self.uglySide.call('ritual_get_12QLottieLayer12m_autoOrient')

  @m_3dLayer.GET
  def _getM_3dLayer(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_3dLayer'.
    """
    #  reads the data member bool QLottieLayer::m_3dLayer
    return self.uglySide.call('ritual_get_12QLottieLayer9m_3dLayer')

  @m_effects.GET
  def _getM_effects(self) -> Optional[QLottieBase]:
    """
    Reads Qt's data member 'QLottieBase * QLottieLayer::m_effects'.
    """
    #  reads the data member QLottieBase * QLottieLayer::m_effects
    address = self.uglySide.call('ritual_get_12QLottieLayer9m_effects')
    return QLottieBase._cuteAt(address)

  @m_stretch.GET
  def _getM_stretch(self) -> float:
    """
    Reads Qt's data member 'qreal QLottieLayer::m_stretch'.
    """
    #  reads the data member qreal QLottieLayer::m_stretch
    return self.uglySide.call('ritual_get_12QLottieLayer9m_stretch')

  @m_layerTransform.GET
  def _getM_layerTransform(self) -> Optional[QLottieBasicTransform]:
    """
    Reads Qt's data member 'QLottieBasicTransform *
    QLottieLayer::m_layerTransform'.
    """
    #  reads the data member QLottieBasicTransform *
    #      QLottieLayer::m_layerTransform
    address = self.uglySide.call(
        'ritual_get_12QLottieLayer16m_layerTransform',
    )
    from . import QLottieBasicTransform
    return QLottieBasicTransform._cuteAt(address)

  @m_hasLinkedLayer.GET
  def _getM_hasLinkedLayer(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_hasLinkedLayer'.
    """
    #  reads the data member bool QLottieLayer::m_hasLinkedLayer
    return self.uglySide.call('ritual_get_12QLottieLayer16m_hasLinkedLayer')

  @m_linkedLayerId.GET
  def _getM_linkedLayerId(self) -> int:
    """
    Reads Qt's data member 'int QLottieLayer::m_linkedLayerId'.
    """
    #  reads the data member int QLottieLayer::m_linkedLayerId
    return self.uglySide.call('ritual_get_12QLottieLayer15m_linkedLayerId')

  @m_isMatte.GET
  def _getM_isMatte(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_isMatte'.
    """
    #  reads the data member bool QLottieLayer::m_isMatte
    return self.uglySide.call('ritual_get_12QLottieLayer9m_isMatte')

  @m_matteMode.GET
  def _getM_matteMode(self) -> MatteClipMode:
    """
    Reads Qt's data member 'QLottieLayer::MatteClipMode
    QLottieLayer::m_matteMode'.
    """
    #  reads the data member MatteClipMode QLottieLayer::m_matteMode
    return QLottieLayer.MatteClipMode(self.uglySide.call(
        'ritual_get_12QLottieLayer11m_matteMode',
    ))

  @m_isActive.GET
  def _getM_isActive(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_isActive'.
    """
    #  reads the data member bool QLottieLayer::m_isActive
    return self.uglySide.call('ritual_get_12QLottieLayer10m_isActive')

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QLottieLayer::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLottieLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QLottieLayer::m_size
    address = self.uglySide.call('ritual_get_12QLottieLayer6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_applyingLayerTransform.GET
  def _getM_applyingLayerTransform(self) -> bool:
    """
    Reads Qt's data member 'bool QLottieLayer::m_applyingLayerTransform'.
    """
    #  reads the data member bool QLottieLayer::m_applyingLayerTransform
    return self.uglySide.call(
        'ritual_get_12QLottieLayer24m_applyingLayerTransform',
    )

  @m_linkedLayer.GET
  def _getM_linkedLayer(self) -> Optional[QLottieLayer]:
    """
    Reads Qt's data member 'QLottieLayer * QLottieLayer::m_linkedLayer'.
    """
    #  reads the data member QLottieLayer * QLottieLayer::m_linkedLayer
    address = self.uglySide.call('ritual_get_12QLottieLayer13m_linkedLayer')
    return QLottieLayer._cuteAt(address)

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieLayer::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieLayer::clone() const
    ritual = 'ritual_ZNK12QLottieLayer5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QLottieLayer5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  @overload(int)
  def active(self, frame: int) -> bool:
    """
    Calls Qt's 'bool QLottieLayer::active(int frame) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#active

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  bool QLottieLayer::active(int frame) const
    ritual = 'ritual_ZNK12QLottieLayer6activeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QLottieLayer6activeEi'
    return self.uglySide.call(ritual, frame)

  def isUsingMatteLayer(self) -> bool:
    """
    Calls Qt's 'bool QLottieLayer::isUsingMatteLayer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottielayer.html#isUsingMatteLayer
    """
    #  bool QLottieLayer::isUsingMatteLayer() const
    return self.uglySide.call(
        'ritual_ZNK12QLottieLayer17isUsingMatteLayerEv',
    )

  def isMatteLayer(self) -> bool:
    """
    Calls Qt's 'bool QLottieLayer::isMatteLayer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#isMatteLayer
    """
    #  bool QLottieLayer::isMatteLayer() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer12isMatteLayerEv')

  def matteMode(self) -> MatteClipMode:
    """
    Calls Qt's 'MatteClipMode QLottieLayer::matteMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#matteMode

    Returns
    -------

    MatteClipMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MatteClipMode(number)'
      gives.
    """
    #  MatteClipMode QLottieLayer::matteMode() const
    return QLottieLayer.MatteClipMode(self.uglySide.call(
        'ritual_ZNK12QLottieLayer9matteModeEv',
    ))

  def isAutoOrienting(self) -> bool:
    """
    Calls Qt's 'bool QLottieLayer::isAutoOrienting() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#isAutoOrienting
    """
    #  bool QLottieLayer::isAutoOrienting() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer15isAutoOrientingEv')

  def layerId(self) -> int:
    """
    Calls Qt's 'int QLottieLayer::layerId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#layerId
    """
    #  int QLottieLayer::layerId() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer7layerIdEv')

  def transform(self) -> Optional[QLottieBasicTransform]:
    """
    Calls Qt's 'QLottieBasicTransform *QLottieLayer::transform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#transform

    Returns
    -------

    Optional[QLottieBasicTransform]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBasicTransform *QLottieLayer::transform() const
    address = self.uglySide.call('ritual_ZNK12QLottieLayer9transformEv')
    from . import QLottieBasicTransform
    return QLottieBasicTransform._cuteAt(address)

  def hasLinkedLayer(self) -> bool:
    """
    Calls Qt's 'bool QLottieLayer::hasLinkedLayer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#hasLinkedLayer
    """
    #  bool QLottieLayer::hasLinkedLayer() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer14hasLinkedLayerEv')

  def linkedLayerId(self) -> int:
    """
    Calls Qt's 'int QLottieLayer::linkedLayerId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#linkedLayerId
    """
    #  int QLottieLayer::linkedLayerId() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer13linkedLayerIdEv')

  def layerSize(self) -> QSize:
    """
    Calls Qt's 'QSize QLottieLayer::layerSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#layerSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QLottieLayer::layerSize() const
    ritual = 'ritual_ZNK12QLottieLayer9layerSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QLottieLayer9layerSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def startFrame(self) -> int:
    """
    Calls Qt's 'int QLottieLayer::startFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#startFrame
    """
    #  int QLottieLayer::startFrame() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer10startFrameEv')

  def endFrame(self) -> int:
    """
    Calls Qt's 'int QLottieLayer::endFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#endFrame
    """
    #  int QLottieLayer::endFrame() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer8endFrameEv')

  def frameOffset(self) -> float:
    """
    Calls Qt's 'qreal QLottieLayer::frameOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#frameOffset
    """
    #  qreal QLottieLayer::frameOffset() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer11frameOffsetEv')

  def timeStretch(self) -> float:
    """
    Calls Qt's 'qreal QLottieLayer::timeStretch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#timeStretch
    """
    #  qreal QLottieLayer::timeStretch() const
    return self.uglySide.call('ritual_ZNK12QLottieLayer11timeStretchEv')

  def linkedLayer(self) -> Optional[QLottieLayer]:
    """
    Calls Qt's 'QLottieLayer *QLottieLayer::linkedLayer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#linkedLayer

    Returns
    -------

    Optional[QLottieLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieLayer *QLottieLayer::linkedLayer() const
    ritual = 'ritual_ZNK12QLottieLayer11linkedLayerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QLottieLayer11linkedLayerEv'
    address = self.uglySide.call(ritual)
    return QLottieLayer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layerIndex.SET
  def _setM_layerIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieLayer::m_layerIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layerIndex', value, int)
    #  writes the data member int QLottieLayer::m_layerIndex
    self.uglySide.call('ritual_set_12QLottieLayer12m_layerIndex', value)

  @m_startFrame.SET
  def _setM_startFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieLayer::m_startFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startFrame', value, int)
    #  writes the data member int QLottieLayer::m_startFrame
    self.uglySide.call('ritual_set_12QLottieLayer12m_startFrame', value)

  @m_endFrame.SET
  def _setM_endFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieLayer::m_endFrame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endFrame', value, int)
    #  writes the data member int QLottieLayer::m_endFrame
    self.uglySide.call('ritual_set_12QLottieLayer10m_endFrame', value)

  @m_startTime.SET
  def _setM_startTime(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLottieLayer::m_startTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_startTime', value, int, float)
    #  writes the data member qreal QLottieLayer::m_startTime
    self.uglySide.call('ritual_set_12QLottieLayer11m_startTime', value)

  @m_blendMode.SET
  def _setM_blendMode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieLayer::m_blendMode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blendMode', value, int)
    #  writes the data member int QLottieLayer::m_blendMode
    self.uglySide.call('ritual_set_12QLottieLayer11m_blendMode', value)

  @m_autoOrient.SET
  def _setM_autoOrient(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_autoOrient'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoOrient', value, bool)
    #  writes the data member bool QLottieLayer::m_autoOrient
    self.uglySide.call('ritual_set_12QLottieLayer12m_autoOrient', value)

  @m_3dLayer.SET
  def _setM_3dLayer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_3dLayer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_3dLayer', value, bool)
    #  writes the data member bool QLottieLayer::m_3dLayer
    self.uglySide.call('ritual_set_12QLottieLayer9m_3dLayer', value)

  @m_effects.SET
  def _setM_effects(self, value: QLottieBase) -> None:
    """
    Writes Qt's data member 'QLottieBase * QLottieLayer::m_effects'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLottieBase, NoneType)):
      raise TypeException('m_effects', value, QLottieBase, NoneType)
    #  writes the data member QLottieBase * QLottieLayer::m_effects
    self.uglySide.call(
        'ritual_set_12QLottieLayer9m_effects', self._addressOf(value),
    )

  @m_stretch.SET
  def _setM_stretch(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLottieLayer::m_stretch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_stretch', value, int, float)
    #  writes the data member qreal QLottieLayer::m_stretch
    self.uglySide.call('ritual_set_12QLottieLayer9m_stretch', value)

  @m_layerTransform.SET
  def _setM_layerTransform(self, value: QLottieBasicTransform) -> None:
    """
    Writes Qt's data member 'QLottieBasicTransform *
    QLottieLayer::m_layerTransform'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLottieBasicTransform
    if not isinstance(value, (QLottieBasicTransform, NoneType)):
      raise TypeException(
          'm_layerTransform', value, QLottieBasicTransform, NoneType)
    #  writes the data member QLottieBasicTransform *
    #      QLottieLayer::m_layerTransform
    self.uglySide.call(
        'ritual_set_12QLottieLayer16m_layerTransform',
        self._addressOf(value),
    )

  @m_hasLinkedLayer.SET
  def _setM_hasLinkedLayer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_hasLinkedLayer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasLinkedLayer', value, bool)
    #  writes the data member bool QLottieLayer::m_hasLinkedLayer
    self.uglySide.call('ritual_set_12QLottieLayer16m_hasLinkedLayer', value)

  @m_linkedLayerId.SET
  def _setM_linkedLayerId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieLayer::m_linkedLayerId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_linkedLayerId', value, int)
    #  writes the data member int QLottieLayer::m_linkedLayerId
    self.uglySide.call('ritual_set_12QLottieLayer15m_linkedLayerId', value)

  @m_isMatte.SET
  def _setM_isMatte(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_isMatte'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isMatte', value, bool)
    #  writes the data member bool QLottieLayer::m_isMatte
    self.uglySide.call('ritual_set_12QLottieLayer9m_isMatte', value)

  @m_matteMode.SET
  def _setM_matteMode(self, value: MatteClipMode) -> None:
    """
    Writes Qt's data member 'QLottieLayer::MatteClipMode
    QLottieLayer::m_matteMode'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QLottieLayer.MatteClipMode):
      raise TypeException('m_matteMode', value, QLottieLayer.MatteClipMode)
    #  writes the data member MatteClipMode QLottieLayer::m_matteMode
    self.uglySide.call('ritual_set_12QLottieLayer11m_matteMode', value.value)

  @m_isActive.SET
  def _setM_isActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_isActive'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isActive', value, bool)
    #  writes the data member bool QLottieLayer::m_isActive
    self.uglySide.call('ritual_set_12QLottieLayer10m_isActive', value)

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QLottieLayer::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QLottieLayer::m_size
    self.uglySide.call(
        'ritual_set_12QLottieLayer6m_size', self._valueOf(value),
    )

  @m_applyingLayerTransform.SET
  def _setM_applyingLayerTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLottieLayer::m_applyingLayerTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_applyingLayerTransform', value, bool)
    #  writes the data member bool QLottieLayer::m_applyingLayerTransform
    self.uglySide.call(
        'ritual_set_12QLottieLayer24m_applyingLayerTransform', value,
    )

  @m_linkedLayer.SET
  def _setM_linkedLayer(self, value: QLottieLayer) -> None:
    """
    Writes Qt's data member 'QLottieLayer * QLottieLayer::m_linkedLayer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLottieLayer, NoneType)):
      raise TypeException('m_linkedLayer', value, QLottieLayer, NoneType)
    #  writes the data member QLottieLayer * QLottieLayer::m_linkedLayer
    self.uglySide.call(
        'ritual_set_12QLottieLayer13m_linkedLayer', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieLayer:
    """
    Gives a new QLottieLayer made by Qt's copy constructor: a C++
    QLottieLayer of its own, which Python owns, holding what this one holds.
    """
    return QLottieLayer(self)

  def __deepcopy__(self, memo: dict) -> QLottieLayer:
    """As '__copy__': C++ copies a QLottieLayer whole."""
    return QLottieLayer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLottieLayer::QLottieLayer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#QLottieLayer
    """
    #  QLottieLayer::QLottieLayer()
    self._noteCreation(QLottieLayer, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN12QLottieLayerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLottieLayer) -> None:
    """
    Notes what was given, for Qt's 'QLottieLayer::QLottieLayer(const
    QLottieLayer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#QLottieLayer

    Parameters
    ----------

    other : QLottieLayer
      Passed on as a value: Qt reads the C++ QLottieLayer, which stays
      Python's own.
    """
    #  QLottieLayer::QLottieLayer(const QLottieLayer &other)
    self._noteCreation(QLottieLayer, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN12QLottieLayerC1ERKS_', self._valueOf(other),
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

  @overload(QJsonObject)
  def parse(self, definition: QJsonObject) -> int:
    """
    Calls Qt's 'int QLottieLayer::parse(const QJsonObject &definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#parse

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  int QLottieLayer::parse(const QJsonObject &definition)
    ritual = 'ritual_ZN12QLottieLayer5parseERK11QJsonObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QLottieLayer5parseERK11QJsonObject'
    return self.uglySide.call(ritual, self._valueOf(definition))

  @overload(int)
  def updateProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieLayer::updateProperties(int frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#updateProperties

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieLayer::updateProperties(int frame)
    ritual = 'ritual_ZN12QLottieLayer16updatePropertiesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QLottieLayer16updatePropertiesEi'
    self.uglySide.call(ritual, frame)

  @overload(QLottieRenderer)
  def render(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieLayer::render(QLottieRenderer &renderer) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#render

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieLayer::render(QLottieRenderer &renderer) const
    ritual = 'ritual_ZNK12QLottieLayer6renderER15QLottieRenderer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QLottieLayer6renderER15QLottieRenderer'
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(str)
  def findChild(self, childName: str) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieLayer::findChild(const QString
    &childName)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#findChild

    Parameters
    ----------

    childName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieLayer::findChild(const QString &childName)
    ritual = 'ritual_ZN12QLottieLayer9findChildERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QLottieLayer9findChildERK7QString'
    address = self.uglySide.call(ritual, childName)
    return QLottieBase._cuteAt(address)

  @overload(QLottieRenderer)
  def applyLayerTransform(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieLayer::applyLayerTransform(QLottieRenderer
    &renderer) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottielayer.html#applyLayerTransform

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieLayer::applyLayerTransform(QLottieRenderer &renderer)
    #      const
    self.uglySide.call(
        'ritual_ZNK12QLottieLayer19applyLayerTransformER15QLottieRenderer',
        self._addressOf(renderer),
    )

  @overload(QLottieRenderer)
  def renderEffects(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieLayer::renderEffects(QLottieRenderer &renderer)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#renderEffects

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieLayer::renderEffects(QLottieRenderer &renderer) const
    self.uglySide.call(
        'ritual_ZNK12QLottieLayer13renderEffectsER15QLottieRenderer',
        self._addressOf(renderer),
    )

  def resolveLinkedLayer(self) -> Optional[QLottieLayer]:
    """
    Calls Qt's 'QLottieLayer *QLottieLayer::resolveLinkedLayer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottielayer.html#resolveLinkedLayer

    Returns
    -------

    Optional[QLottieLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieLayer *QLottieLayer::resolveLinkedLayer()
    ritual = 'ritual_ZN12QLottieLayer18resolveLinkedLayerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QLottieLayer18resolveLinkedLayerEv'
    address = self.uglySide.call(ritual)
    return QLottieLayer._cuteAt(address)

  @overload(QJsonArray)
  @overload(QJsonArray, QLottieBase)
  @overload(QJsonArray, NoneType)
  def parseEffects(
      self,
      definition: QJsonArray,
      effectRoot: Optional[QLottieBase] = None,
  ) -> None:
    """
    Calls Qt's 'void QLottieLayer::parseEffects(const QJsonArray &definition,
    QLottieBase *effectRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottielayer.html#parseEffects

    Parameters
    ----------

    definition : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    effectRoot : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QLottieLayer::parseEffects(const QJsonArray &definition,
    #      QLottieBase *effectRoot)
    self.uglySide.call(
        'ritual_ZN12QLottieLayer12parseEffectsERK10QJsonArrayP11QLottieBase',
        self._valueOf(definition), self._addressOf(effectRoot),
    )
