"""
QQuick3DAbstractLight binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dabstractlight_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DAbstractLight to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from . import QQuick3DNodePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuick3DNodePrivate = WAIT['QQuick3DNodePrivate']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DAbstractLight(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DAbstractLight: a plain Python object standing
  in front of one C++ QQuick3DAbstractLight.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DAbstractLight is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DAbstractLight that has a ritual and that
  Python can call so far, 47 names in all: 'metaObject', 'tr', 'color',
  'ambientColor', 'brightness', 'scope', 'castsShadow', 'shadowBias',
  'shadowFactor', 'shadowMapQuality', 'shadowMapFar', 'shadowFilter',
  'bakeMode', 'softShadowQuality', 'pcfFactor', 'use32BitShadowmap',
  'setColor', 'setAmbientColor', 'setBrightness', 'setScope',
  'setCastsShadow', 'setShadowBias', 'setShadowFactor',
  'setShadowMapQuality', 'setShadowMapFar', 'setShadowFilter', 'setBakeMode',
  'setSoftShadowQuality', 'setPcfFactor', 'setUse32BitShadowmap',
  'colorChanged', 'ambientColorChanged', 'brightnessChanged', 'scopeChanged',
  'castsShadowChanged', 'shadowBiasChanged', 'shadowFactorChanged',
  'shadowMapQualityChanged', 'shadowMapFarChanged', 'shadowFilterChanged',
  'bakeModeChanged', 'softShadowQualityChanged', 'pcfFactorChanged',
  'use32BitShadowmapChanged', 'updateSpatialNode', 'markAllDirty',
  'mapToShadowResolution'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuick3DAbstractLight that Python can
  read are attributes, 15 in all: 'm_dirtyFlags', 'm_color',
  'm_ambientColor', 'm_brightness', 'm_scope', 'm_castsShadow',
  'm_shadowBias', 'm_shadowFactor', 'm_shadowMapQuality',
  'm_softShadowQuality', 'm_shadowMapFar', 'm_shadowFilter', 'm_pcfFactor',
  'm_bakeMode', 'm_use32BitShadowmap'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DAbstractLight::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DAbstractLight::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuick3DAbstractLight::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QQuick3DAbstractLight::~QQuick3DAbstractLight()': the destructor:
    Python never removes a C++ QQuick3DAbstractLight.

  What has no ritual
  ------------------

  2 of the 54 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DAbstractLight is created at the first use, not by
    'QQuick3DAbstractLight(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DAbstractLight.
  - Qt tells when it has removed the C++ QQuick3DAbstractLight. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DAbstractLight, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QQuick3DAbstractLight::DirtyFlag' of Qt, with the 6 names
    Qt gives in it. Qt names the type of its combinations
    'QQuick3DAbstractLight::DirtyFlags'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    ShadowDirty = 0x1
    ColorDirty = 0x2
    BrightnessDirty = 0x4
    FadeDirty = 0x8
    AreaDirty = 0x10
    BakeModeDirty = 0x20

  DirtyFlags = DirtyFlag

  class QSSGBakeMode(CuteNum, scoped=True):
    """
    The enum 'QQuick3DAbstractLight::QSSGBakeMode' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    BakeModeDisabled = Kee[int](0)
    BakeModeIndirect = Kee[int](1)
    BakeModeAll = Kee[int](2)

  class QSSGShadowMapQuality(CuteNum, scoped=True):
    """
    The enum 'QQuick3DAbstractLight::QSSGShadowMapQuality' of Qt, with the 5
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    ShadowMapQualityLow = Kee[int](0)
    ShadowMapQualityMedium = Kee[int](1)
    ShadowMapQualityHigh = Kee[int](2)
    ShadowMapQualityVeryHigh = Kee[int](3)
    ShadowMapQualityUltra = Kee[int](4)

  class QSSGSoftShadowQuality(CuteNum, scoped=True):
    """
    The enum 'QQuick3DAbstractLight::QSSGSoftShadowQuality' of Qt, with the 6
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Hard = Kee[int](0)
    PCF4 = Kee[int](1)
    PCF8 = Kee[int](2)
    PCF16 = Kee[int](3)
    PCF32 = Kee[int](4)
    PCF64 = Kee[int](5)

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuick3DAbstractLight::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQuick3DAbstractLight::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dabstractlight.html#tr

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
    #  QString QQuick3DAbstractLight::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN21QQuick3DAbstractLight2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DAbstractLight'
  #  The signals Qt declares in QQuick3DAbstractLight, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'colorChanged', 'ambientColorChanged', 'brightnessChanged',
      'scopeChanged', 'castsShadowChanged', 'shadowBiasChanged',
      'shadowFactorChanged', 'shadowMapQualityChanged',
      'shadowMapFarChanged', 'shadowFilterChanged', 'bakeModeChanged',
      'softShadowQualityChanged', 'pcfFactorChanged',
      'use32BitShadowmapChanged',
  )

  #  A C++ QQuick3DAbstractLight Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DAbstractLight'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DAbstractLight, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirtyFlags = Field()
  m_color = Field()
  m_ambientColor = Field()
  m_brightness = Field()
  m_scope = Field()
  m_castsShadow = Field()
  m_shadowBias = Field()
  m_shadowFactor = Field()
  m_shadowMapQuality = Field()
  m_softShadowQuality = Field()
  m_shadowMapFar = Field()
  m_shadowFilter = Field()
  m_pcfFactor = Field()
  m_bakeMode = Field()
  m_use32BitShadowmap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyFlags.GET
  def _getM_dirtyFlags(self) -> DirtyFlags:
    """
    Reads Qt's data member 'QQuick3DAbstractLight::DirtyFlags
    QQuick3DAbstractLight::m_dirtyFlags'.
    """
    #  reads the data member DirtyFlags QQuick3DAbstractLight::m_dirtyFlags
    return QQuick3DAbstractLight.DirtyFlags(self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight12m_dirtyFlags',
    ))

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuick3DAbstractLight::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DAbstractLight. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuick3DAbstractLight::m_color
    address = self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_ambientColor.GET
  def _getM_ambientColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuick3DAbstractLight::m_ambientColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DAbstractLight. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuick3DAbstractLight::m_ambientColor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight14m_ambientColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_brightness.GET
  def _getM_brightness(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_brightness'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_brightness
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight12m_brightness',
    )

  @m_scope.GET
  def _getM_scope(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuick3DAbstractLight::m_scope'.
    """
    #  reads the data member QQuick3DNode * QQuick3DAbstractLight::m_scope
    address = self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight7m_scope',
    )
    return QQuick3DNode._cuteAt(address)

  @m_castsShadow.GET
  def _getM_castsShadow(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DAbstractLight::m_castsShadow'.
    """
    #  reads the data member bool QQuick3DAbstractLight::m_castsShadow
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight13m_castsShadow',
    )

  @m_shadowBias.GET
  def _getM_shadowBias(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_shadowBias'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_shadowBias
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight12m_shadowBias',
    )

  @m_shadowFactor.GET
  def _getM_shadowFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_shadowFactor'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_shadowFactor
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight14m_shadowFactor',
    )

  @m_shadowMapQuality.GET
  def _getM_shadowMapQuality(self) -> QSSGShadowMapQuality:
    """
    Reads Qt's data member 'QQuick3DAbstractLight::QSSGShadowMapQuality
    QQuick3DAbstractLight::m_shadowMapQuality'.
    """
    #  reads the data member QSSGShadowMapQuality
    #      QQuick3DAbstractLight::m_shadowMapQuality
    return QQuick3DAbstractLight.QSSGShadowMapQuality(self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight18m_shadowMapQuality',
    ))

  @m_softShadowQuality.GET
  def _getM_softShadowQuality(self) -> QSSGSoftShadowQuality:
    """
    Reads Qt's data member 'QQuick3DAbstractLight::QSSGSoftShadowQuality
    QQuick3DAbstractLight::m_softShadowQuality'.
    """
    #  reads the data member QSSGSoftShadowQuality
    #      QQuick3DAbstractLight::m_softShadowQuality
    return QQuick3DAbstractLight.QSSGSoftShadowQuality(self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight19m_softShadowQuality',
    ))

  @m_shadowMapFar.GET
  def _getM_shadowMapFar(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_shadowMapFar'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_shadowMapFar
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight14m_shadowMapFar',
    )

  @m_shadowFilter.GET
  def _getM_shadowFilter(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_shadowFilter'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_shadowFilter
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight14m_shadowFilter',
    )

  @m_pcfFactor.GET
  def _getM_pcfFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DAbstractLight::m_pcfFactor'.
    """
    #  reads the data member float QQuick3DAbstractLight::m_pcfFactor
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight11m_pcfFactor',
    )

  @m_bakeMode.GET
  def _getM_bakeMode(self) -> QSSGBakeMode:
    """
    Reads Qt's data member 'QQuick3DAbstractLight::QSSGBakeMode
    QQuick3DAbstractLight::m_bakeMode'.
    """
    #  reads the data member QSSGBakeMode QQuick3DAbstractLight::m_bakeMode
    return QQuick3DAbstractLight.QSSGBakeMode(self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight10m_bakeMode',
    ))

  @m_use32BitShadowmap.GET
  def _getM_use32BitShadowmap(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DAbstractLight::m_use32BitShadowmap'.
    """
    #  reads the data member bool QQuick3DAbstractLight::m_use32BitShadowmap
    return self.uglySide.call(
        'ritual_get_21QQuick3DAbstractLight19m_use32BitShadowmap',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DAbstractLight::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DAbstractLight::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuick3DAbstractLight::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dabstractlight.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuick3DAbstractLight::color() const
    address = self.uglySide.call('ritual_ZNK21QQuick3DAbstractLight5colorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def ambientColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuick3DAbstractLight::ambientColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#ambientColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuick3DAbstractLight::ambientColor() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight12ambientColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def brightness(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::brightness() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#brightness
    """
    #  float QQuick3DAbstractLight::brightness() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight10brightnessEv',
    )

  def scope(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DAbstractLight::scope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dabstractlight.html#scope

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DAbstractLight::scope() const
    address = self.uglySide.call('ritual_ZNK21QQuick3DAbstractLight5scopeEv')
    return QQuick3DNode._cuteAt(address)

  def castsShadow(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DAbstractLight::castsShadow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#castsShadow
    """
    #  bool QQuick3DAbstractLight::castsShadow() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight11castsShadowEv',
    )

  def shadowBias(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::shadowBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowBias
    """
    #  float QQuick3DAbstractLight::shadowBias() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight10shadowBiasEv',
    )

  def shadowFactor(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::shadowFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowFactor
    """
    #  float QQuick3DAbstractLight::shadowFactor() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight12shadowFactorEv',
    )

  def shadowMapQuality(self) -> QSSGShadowMapQuality:
    """
    Calls Qt's 'QSSGShadowMapQuality
    QQuick3DAbstractLight::shadowMapQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowMapQuality

    Returns
    -------

    QSSGShadowMapQuality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGShadowMapQuality(number)' gives.
    """
    #  QSSGShadowMapQuality QQuick3DAbstractLight::shadowMapQuality() const
    return QQuick3DAbstractLight.QSSGShadowMapQuality(self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight16shadowMapQualityEv',
    ))

  def shadowMapFar(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::shadowMapFar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowMapFar
    """
    #  float QQuick3DAbstractLight::shadowMapFar() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight12shadowMapFarEv',
    )

  def shadowFilter(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::shadowFilter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowFilter
    """
    #  float QQuick3DAbstractLight::shadowFilter() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight12shadowFilterEv',
    )

  def bakeMode(self) -> QSSGBakeMode:
    """
    Calls Qt's 'QSSGBakeMode QQuick3DAbstractLight::bakeMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#bakeMode

    Returns
    -------

    QSSGBakeMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGBakeMode(number)'
      gives.
    """
    #  QSSGBakeMode QQuick3DAbstractLight::bakeMode() const
    return QQuick3DAbstractLight.QSSGBakeMode(self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight8bakeModeEv',
    ))

  def softShadowQuality(self) -> QSSGSoftShadowQuality:
    """
    Calls Qt's 'QSSGSoftShadowQuality
    QQuick3DAbstractLight::softShadowQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#softShadowQuality

    Returns
    -------

    QSSGSoftShadowQuality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGSoftShadowQuality(number)' gives.
    """
    #  QSSGSoftShadowQuality QQuick3DAbstractLight::softShadowQuality() const
    return QQuick3DAbstractLight.QSSGSoftShadowQuality(self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight17softShadowQualityEv',
    ))

  def pcfFactor(self) -> float:
    """
    Calls Qt's 'float QQuick3DAbstractLight::pcfFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#pcfFactor
    """
    #  float QQuick3DAbstractLight::pcfFactor() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight9pcfFactorEv',
    )

  def use32BitShadowmap(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DAbstractLight::use32BitShadowmap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#use32BitShadowmap
    """
    #  bool QQuick3DAbstractLight::use32BitShadowmap() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DAbstractLight17use32BitShadowmapEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyFlags.SET
  def _setM_dirtyFlags(self, value: DirtyFlags) -> None:
    """
    Writes Qt's data member 'QQuick3DAbstractLight::DirtyFlags
    QQuick3DAbstractLight::m_dirtyFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DAbstractLight.DirtyFlags):
      raise TypeException(
          'm_dirtyFlags', value, QQuick3DAbstractLight.DirtyFlags)
    #  writes the data member DirtyFlags QQuick3DAbstractLight::m_dirtyFlags
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight12m_dirtyFlags', value.value,
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuick3DAbstractLight::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QQuick3DAbstractLight::m_color
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight7m_color', self._valueOf(value),
    )

  @m_ambientColor.SET
  def _setM_ambientColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuick3DAbstractLight::m_ambientColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_ambientColor', value, QColor)
    #  writes the data member QColor QQuick3DAbstractLight::m_ambientColor
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight14m_ambientColor',
        self._valueOf(value),
    )

  @m_brightness.SET
  def _setM_brightness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_brightness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_brightness', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_brightness
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight12m_brightness', value,
    )

  @m_scope.SET
  def _setM_scope(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuick3DAbstractLight::m_scope'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_scope', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuick3DAbstractLight::m_scope
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight7m_scope', self._addressOf(value),
    )

  @m_castsShadow.SET
  def _setM_castsShadow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DAbstractLight::m_castsShadow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castsShadow', value, bool)
    #  writes the data member bool QQuick3DAbstractLight::m_castsShadow
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight13m_castsShadow', value,
    )

  @m_shadowBias.SET
  def _setM_shadowBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_shadowBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowBias', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_shadowBias
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight12m_shadowBias', value,
    )

  @m_shadowFactor.SET
  def _setM_shadowFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_shadowFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowFactor', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_shadowFactor
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight14m_shadowFactor', value,
    )

  @m_shadowMapQuality.SET
  def _setM_shadowMapQuality(self, value: QSSGShadowMapQuality) -> None:
    """
    Writes Qt's data member 'QQuick3DAbstractLight::QSSGShadowMapQuality
    QQuick3DAbstractLight::m_shadowMapQuality'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DAbstractLight.QSSGShadowMapQuality):
      raise TypeException(
          'm_shadowMapQuality', value, QQuick3DAbstractLight.QSSGShadowMapQuality)
    #  writes the data member QSSGShadowMapQuality
    #      QQuick3DAbstractLight::m_shadowMapQuality
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight18m_shadowMapQuality',
        value.value,
    )

  @m_softShadowQuality.SET
  def _setM_softShadowQuality(self, value: QSSGSoftShadowQuality) -> None:
    """
    Writes Qt's data member 'QQuick3DAbstractLight::QSSGSoftShadowQuality
    QQuick3DAbstractLight::m_softShadowQuality'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DAbstractLight.QSSGSoftShadowQuality):
      raise TypeException(
          'm_softShadowQuality', value, QQuick3DAbstractLight.QSSGSoftShadowQuality)
    #  writes the data member QSSGSoftShadowQuality
    #      QQuick3DAbstractLight::m_softShadowQuality
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight19m_softShadowQuality',
        value.value,
    )

  @m_shadowMapFar.SET
  def _setM_shadowMapFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_shadowMapFar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowMapFar', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_shadowMapFar
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight14m_shadowMapFar', value,
    )

  @m_shadowFilter.SET
  def _setM_shadowFilter(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_shadowFilter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowFilter', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_shadowFilter
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight14m_shadowFilter', value,
    )

  @m_pcfFactor.SET
  def _setM_pcfFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DAbstractLight::m_pcfFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pcfFactor', value, int, float)
    #  writes the data member float QQuick3DAbstractLight::m_pcfFactor
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight11m_pcfFactor', value,
    )

  @m_bakeMode.SET
  def _setM_bakeMode(self, value: QSSGBakeMode) -> None:
    """
    Writes Qt's data member 'QQuick3DAbstractLight::QSSGBakeMode
    QQuick3DAbstractLight::m_bakeMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DAbstractLight.QSSGBakeMode):
      raise TypeException(
          'm_bakeMode', value, QQuick3DAbstractLight.QSSGBakeMode)
    #  writes the data member QSSGBakeMode QQuick3DAbstractLight::m_bakeMode
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight10m_bakeMode', value.value,
    )

  @m_use32BitShadowmap.SET
  def _setM_use32BitShadowmap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DAbstractLight::m_use32BitShadowmap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_use32BitShadowmap', value, bool)
    #  writes the data member bool QQuick3DAbstractLight::m_use32BitShadowmap
    self.uglySide.call(
        'ritual_set_21QQuick3DAbstractLight19m_use32BitShadowmap', value,
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setColor(const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuick3DAbstractLight::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight8setColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QColor)
  def setAmbientColor(self, ambientColor: QColor) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setAmbientColor(const QColor
    &ambientColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setAmbientColor

    Parameters
    ----------

    ambientColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuick3DAbstractLight::setAmbientColor(const QColor
    #      &ambientColor)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight15setAmbientColorERK6QColor',
        self._valueOf(ambientColor),
    )

  @overload(float)
  def setBrightness(self, brightness: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setBrightness(float brightness)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setBrightness

    Parameters
    ----------

    brightness : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setBrightness(float brightness)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight13setBrightnessEf', brightness,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setScope(self, scope: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setScope(QQuick3DNode *scope)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setScope

    Parameters
    ----------

    scope : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DAbstractLight::setScope(QQuick3DNode *scope)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight8setScopeEP12QQuick3DNode',
        self._addressOf(scope),
    )

  @overload(bool)
  def setCastsShadow(self, castsShadow: bool) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setCastsShadow(bool
    castsShadow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setCastsShadow

    Parameters
    ----------

    castsShadow : bool
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setCastsShadow(bool castsShadow)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight14setCastsShadowEb', castsShadow,
    )

  @overload(float)
  def setShadowBias(self, shadowBias: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setShadowBias(float shadowBias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setShadowBias

    Parameters
    ----------

    shadowBias : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setShadowBias(float shadowBias)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight13setShadowBiasEf', shadowBias,
    )

  @overload(float)
  def setShadowFactor(self, shadowFactor: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setShadowFactor(float
    shadowFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setShadowFactor

    Parameters
    ----------

    shadowFactor : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setShadowFactor(float shadowFactor)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight15setShadowFactorEf', shadowFactor,
    )

  @overload(QSSGShadowMapQuality)
  def setShadowMapQuality(
      self,
      shadowMapQuality: QSSGShadowMapQuality,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DAbstractLight::setShadowMapQuality(QQuick3DAbstractLight::
    QSSGShadowMapQuality shadowMapQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setShadowMapQuality

    Parameters
    ----------

    shadowMapQuality : QSSGShadowMapQuality
      Passed on as its number.
    """
    #  void QQuick3DAbstractLight::setShadowMapQuality(
    #      QQuick3DAbstractLight::QSSGShadowMapQuality shadowMapQuality)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight19setShadowMapQualityENS_20QSSGSha'
        'dowMapQualityE',
        shadowMapQuality.value,
    )

  @overload(float)
  def setShadowMapFar(self, shadowMapFar: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setShadowMapFar(float
    shadowMapFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setShadowMapFar

    Parameters
    ----------

    shadowMapFar : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setShadowMapFar(float shadowMapFar)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight15setShadowMapFarEf', shadowMapFar,
    )

  @overload(float)
  def setShadowFilter(self, shadowFilter: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setShadowFilter(float
    shadowFilter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setShadowFilter

    Parameters
    ----------

    shadowFilter : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setShadowFilter(float shadowFilter)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight15setShadowFilterEf', shadowFilter,
    )

  @overload(QSSGBakeMode)
  def setBakeMode(self, bakeMode: QSSGBakeMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DAbstractLight::setBakeMode(QQuick3DAbstractLight::QSSGBakeMode
    bakeMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setBakeMode

    Parameters
    ----------

    bakeMode : QSSGBakeMode
      Passed on as its number.
    """
    #  void QQuick3DAbstractLight::setBakeMode(QQuick3DAbstractLight::
    #      QSSGBakeMode bakeMode)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight11setBakeModeENS_12QSSGBakeModeE',
        bakeMode.value,
    )

  @overload(QSSGSoftShadowQuality)
  def setSoftShadowQuality(
      self,
      softShadowQuality: QSSGSoftShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DAbstractLight::setSoftShadowQuality(QQuick3DAbstractLight::
    QSSGSoftShadowQuality softShadowQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setSoftShadowQuality

    Parameters
    ----------

    softShadowQuality : QSSGSoftShadowQuality
      Passed on as its number.
    """
    #  void QQuick3DAbstractLight::setSoftShadowQuality(
    #      QQuick3DAbstractLight::QSSGSoftShadowQuality softShadowQuality)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight20setSoftShadowQualityENS_21QSSGSo'
        'ftShadowQualityE',
        softShadowQuality.value,
    )

  @overload(float)
  def setPcfFactor(self, pcfFactor: float) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setPcfFactor(float pcfFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setPcfFactor

    Parameters
    ----------

    pcfFactor : float
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setPcfFactor(float pcfFactor)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight12setPcfFactorEf', pcfFactor,
    )

  @overload(bool)
  def setUse32BitShadowmap(self, use32BitShadowmap: bool) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::setUse32BitShadowmap(bool
    use32BitShadowmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#setUse32BitShadowmap

    Parameters
    ----------

    use32BitShadowmap : bool
      Passed on as it is.
    """
    #  void QQuick3DAbstractLight::setUse32BitShadowmap(bool
    #      use32BitShadowmap)
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight20setUse32BitShadowmapEb',
        use32BitShadowmap,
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

  @overload(QQuick3DNodePrivate)
  @overload(QQuick3DNodePrivate, QQuick3DNode)
  @overload(QQuick3DNodePrivate, NoneType)
  def __init__(
      self,
      dd: QQuick3DNodePrivate,
      parent: Optional[QQuick3DNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DAbstractLight::QQuick3DAbstractLight(QQuick3DNodePrivate &dd,
    QQuick3DNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#QQuick3DAbstractLight

    Parameters
    ----------

    dd : QQuick3DNodePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DAbstractLight::QQuick3DAbstractLight(QQuick3DNodePrivate &dd,
    #      QQuick3DNode *parent)
    self._noteCreation(QQuick3DAbstractLight, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DAbstractLightC1ER19QQuick3DNodePrivateP12QQuick'
        '3DNode',
        self._addressOf(dd), self._addressOf(parent),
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

  def colorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::colorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#colorChanged
    """
    #  void QQuick3DAbstractLight::colorChanged()
    self.uglySide.call('ritual_ZN21QQuick3DAbstractLight12colorChangedEv')

  def ambientColorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::ambientColorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#ambientColorChanged
    """
    #  void QQuick3DAbstractLight::ambientColorChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight19ambientColorChangedEv',
    )

  def brightnessChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::brightnessChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#brightnessChanged
    """
    #  void QQuick3DAbstractLight::brightnessChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight17brightnessChangedEv',
    )

  def scopeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::scopeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#scopeChanged
    """
    #  void QQuick3DAbstractLight::scopeChanged()
    self.uglySide.call('ritual_ZN21QQuick3DAbstractLight12scopeChangedEv')

  def castsShadowChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::castsShadowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#castsShadowChanged
    """
    #  void QQuick3DAbstractLight::castsShadowChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight18castsShadowChangedEv',
    )

  def shadowBiasChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::shadowBiasChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowBiasChanged
    """
    #  void QQuick3DAbstractLight::shadowBiasChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight17shadowBiasChangedEv',
    )

  def shadowFactorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::shadowFactorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowFactorChanged
    """
    #  void QQuick3DAbstractLight::shadowFactorChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight19shadowFactorChangedEv',
    )

  def shadowMapQualityChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::shadowMapQualityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowMapQualityChanged
    """
    #  void QQuick3DAbstractLight::shadowMapQualityChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight23shadowMapQualityChangedEv',
    )

  def shadowMapFarChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::shadowMapFarChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowMapFarChanged
    """
    #  void QQuick3DAbstractLight::shadowMapFarChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight19shadowMapFarChangedEv',
    )

  def shadowFilterChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::shadowFilterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#shadowFilterChanged
    """
    #  void QQuick3DAbstractLight::shadowFilterChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight19shadowFilterChangedEv',
    )

  def bakeModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::bakeModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#bakeModeChanged
    """
    #  void QQuick3DAbstractLight::bakeModeChanged()
    self.uglySide.call('ritual_ZN21QQuick3DAbstractLight15bakeModeChangedEv')

  def softShadowQualityChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::softShadowQualityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html
    """
    #  void QQuick3DAbstractLight::softShadowQualityChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight24softShadowQualityChangedEv',
    )

  def pcfFactorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::pcfFactorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#pcfFactorChanged
    """
    #  void QQuick3DAbstractLight::pcfFactorChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight16pcfFactorChangedEv',
    )

  def use32BitShadowmapChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::use32BitShadowmapChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html
    """
    #  void QQuick3DAbstractLight::use32BitShadowmapChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight24use32BitShadowmapChangedEv',
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DAbstractLight::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DAbstractLight::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    ritual = (
        'ritual_ZN21QQuick3DAbstractLight17updateSpatialNodeEP21QSSGRenderG'
        'raphObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuick3DAbstractLight17updateSpatialNodeEP21QSSGR'
          'enderGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DAbstractLight::markAllDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#markAllDirty
    """
    #  void QQuick3DAbstractLight::markAllDirty()
    ritual = 'ritual_ZN21QQuick3DAbstractLight12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuick3DAbstractLight12markAllDirtyEv'
    self.uglySide.call(ritual)

  @overload(QSSGShadowMapQuality)
  def mapToShadowResolution(self, resolution: QSSGShadowMapQuality) -> int:
    """
    Calls Qt's 'quint32
    QQuick3DAbstractLight::mapToShadowResolution(QSSGShadowMapQuality
    resolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dabstractlight.html#mapToShadowResolution

    Parameters
    ----------

    resolution : QSSGShadowMapQuality
      Passed on as its number.
    """
    #  quint32
    #      QQuick3DAbstractLight::mapToShadowResolution(QSSGShadowMapQuality
    #      resolution)
    return self.uglySide.call(
        'ritual_ZN21QQuick3DAbstractLight21mapToShadowResolutionENS_20QSSGS'
        'hadowMapQualityE',
        resolution.value,
    )


#  Qt's 'QList<QQuick3DAbstractLight *>': the list of QQuick3DAbstractLight,
#  which 'QList[QQuick3DAbstractLight]' gives. It is made here, so that there
#  is one as soon as there can be a QQuick3DAbstractLight.
QList.createSpecialization(
    QQuick3DAbstractLight, 'address',
    make='ritual_list_make_QQuick3DAbstractLight_ptr',
    add='ritual_list_add_QQuick3DAbstractLight_ptr',
    size='ritual_list_size_QQuick3DAbstractLight_ptr',
    at='ritual_list_at_QQuick3DAbstractLight_ptr',
    drop='ritual_list_drop_QQuick3DAbstractLight_ptr',
)
