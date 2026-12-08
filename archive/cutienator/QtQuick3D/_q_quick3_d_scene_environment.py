"""
QQuick3DSceneEnvironment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dsceneenvironment_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DSceneEnvironment to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect
  from ..QtGui import QColor, QVector3D
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from . import QQuick3DCubeMapTexture, QQuick3DDebugSettings, QQuick3DEffect
  from . import QQuick3DFog, QQuick3DLightmapper, QQuick3DSceneManager
  from . import QQuick3DSkyMaterial, QQuick3DTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuick3DCubeMapTexture = WAIT['QQuick3DCubeMapTexture']
  QQuick3DDebugSettings = WAIT['QQuick3DDebugSettings']
  QQuick3DEffect = WAIT['QQuick3DEffect']
  QQuick3DFog = WAIT['QQuick3DFog']
  QQuick3DLightmapper = WAIT['QQuick3DLightmapper']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QQuick3DSkyMaterial = WAIT['QQuick3DSkyMaterial']
  QQuick3DTexture = WAIT['QQuick3DTexture']
  QRect = WAIT['QRect']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSceneEnvironment(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DSceneEnvironment: a plain Python object
  standing in front of one C++ QQuick3DSceneEnvironment.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DSceneEnvironment
  is built on Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DSceneEnvironment that has a ritual and that
  Python can call so far, 107 names in all: 'metaObject', 'tr',
  'antialiasingMode', 'antialiasingQuality', 'temporalAAMode',
  'temporalAAEnabled', 'temporalAAStrength', 'backgroundMode', 'clearColor',
  'aoStrength', 'aoDistance', 'aoSoftness', 'aoDither', 'aoSampleRate',
  'aoBias', 'aoEnabled', 'setAoEnabled', 'lightProbe', 'skyMaterial',
  'probeExposure', 'probeHorizon', 'probeOrientation', 'depthTestEnabled',
  'depthPrePassEnabled', 'tonemapMode', 'skyboxBlurAmount',
  'specularAAEnabled', 'lightmapper', 'skyBoxCubeMap', 'debugSettings',
  'scissorRect', 'fog', 'oitMethod', 'gridEnabled', 'setGridEnabled',
  'gridScale', 'setGridScale', 'gridFlags', 'setGridFlags',
  'setAntialiasingMode', 'setAntialiasingQuality', 'setTemporalAAEnabled',
  'setTemporalAAStrength', 'setBackgroundMode', 'setClearColor',
  'setAoStrength', 'setAoDistance', 'setAoSoftness', 'setAoDither',
  'setAoSampleRate', 'setAoBias', 'setLightProbe', 'setSkyMaterial',
  'setProbeExposure', 'setProbeHorizon', 'setProbeOrientation',
  'setDepthTestEnabled', 'setDepthPrePassEnabled', 'setTonemapMode',
  'setSkyboxBlurAmount', 'setSpecularAAEnabled', 'setSkyBoxCubeMap',
  'setLightmapper', 'setDebugSettings', 'setScissorRect', 'setFog',
  'setOitMethod', 'antialiasingModeChanged', 'antialiasingQualityChanged',
  'temporalAAModeChanged', 'temporalAAEnabledChanged',
  'temporalAAStrengthChanged', 'backgroundModeChanged', 'clearColorChanged',
  'aoStrengthChanged', 'aoDistanceChanged', 'aoSoftnessChanged',
  'aoDitherChanged', 'aoSampleRateChanged', 'aoBiasChanged',
  'aoEnabledChanged', 'lightProbeChanged', 'skyMaterialChanged',
  'probeExposureChanged', 'probeHorizonChanged', 'probeOrientationChanged',
  'depthTestEnabledChanged', 'depthPrePassEnabledChanged',
  'tonemapModeChanged', 'skyboxBlurAmountChanged',
  'specularAAEnabledChanged', 'lightmapperChanged', 'skyBoxCubeMapChanged',
  'debugSettingsChanged', 'scissorRectChanged', 'fogChanged',
  'oitMethodChanged', 'updateSpatialNode', 'itemChange', 'effectList',
  'useBuiltinTonemapper', 'defaultAoDistance', 'qmlAppendEffect',
  'qmlEffectAt', 'qmlEffectsCount', 'qmlClearEffects', 'updateSceneManager'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQuick3DSceneEnvironment that Python can read are attributes, 38 in
  all: 'm_effects', 'm_antialiasingMode', 'm_antialiasingQuality',
  'm_temporalAAMode', 'm_temporalAAEnabled', 'm_temporalAAStrength',
  'm_specularAAEnabled', 'm_backgroundMode', 'm_clearColor', 'm_aoStrength',
  'm_aoDistance', 'm_aoSoftness', 'm_aoBias', 'm_aoSampleRate', 'm_aoDither',
  'm_aoEnabled', 'm_lightProbe', 'm_skyMaterial', 'm_probeExposure',
  'm_probeHorizon', 'm_probeOrientation', 'm_depthTestEnabled',
  'm_depthPrePassEnabled', 'm_tonemapMode', 'm_skyboxBlurAmount',
  'm_lightmapper', 'm_lightmapperSignalConnection', 'm_skyBoxCubeMap',
  'm_debugSettings', 'm_scissorRect', 'm_debugSettingsSignalConnection',
  'm_gridEnabled', 'm_gridFlags', 'm_gridScale', 'm_fog',
  'm_fogSignalConnection', 'm_oitMethod', 'm_dirtyFlags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DSceneEnvironment::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DSceneEnvironment::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DSceneEnvironment::~QQuick3DSceneEnvironment()': the
    destructor: Python never removes a C++ QQuick3DSceneEnvironment.
  - Qt's 'QQmlListProperty<QQuick3DEffect>
    QQuick3DSceneEnvironment::effects()': gives a type Python has no way to
    take yet.
  - Qt's 'void QQuick3DSceneEnvironment::setTemporalAAMode(const
    QQuick3DEnvironmentTemporalAAMode &newTemporalAAMode)': names
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode', which has
    no cute class yet.

  What has no ritual
  ------------------

  2 of the 115 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DSceneEnvironment is created at the first use, not by
    'QQuick3DSceneEnvironment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DSceneEnvironment.
  - Qt tells when it has removed the C++ QQuick3DSceneEnvironment. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DSceneEnvironment that has no cute function yet,
    'effects', 'setTemporalAAMode', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DSceneEnvironment, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class InternalDirtyFlag(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::InternalDirtyFlag' of Qt, with the 1
    names Qt gives in it.
    """

    LightmapperDirty = Kee[int](1)

  class QQuick3DEnvironmentAAModeValues(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAModeValues' of
    Qt, with the 4 names Qt gives in it.
    """

    NoAA = Kee[int](0)
    SSAA = Kee[int](1)
    MSAA = Kee[int](2)
    ProgressiveAA = Kee[int](3)

  class QQuick3DEnvironmentAAQualityValues(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAQualityValues'
    of Qt, with the 3 names Qt gives in it.
    """

    Medium = Kee[int](2)
    High = Kee[int](4)
    VeryHigh = Kee[int](8)

  class QQuick3DEnvironmentBackgroundTypes(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentBackgroundTypes'
    of Qt, with the 6 names Qt gives in it.
    """

    Transparent = Kee[int](0)
    Unspecified = Kee[int](1)
    Color = Kee[int](2)
    SkyBox = Kee[int](3)
    SkyBoxCubeMap = Kee[int](4)
    SkyMaterial = Kee[int](5)

  class QQuick3DEnvironmentOITMethod(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentOITMethod' of Qt,
    with the 3 names Qt gives in it.
    """

    OITNone = Kee[int](0)
    OITWeightedBlended = Kee[int](1)
    OITLinkedList = Kee[int](2)

  class QQuick3DEnvironmentTemporalAAMode(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode' of
    Qt, with the 2 names Qt gives in it.
    """

    TAADefault = Kee[int](0)
    TAAMotionVector = Kee[int](1)

  class QQuick3DEnvironmentTonemapModes(CuteNum):
    """
    The enum 'QQuick3DSceneEnvironment::QQuick3DEnvironmentTonemapModes' of
    Qt, with the 5 names Qt gives in it.
    """

    TonemapModeNone = Kee[int](0)
    TonemapModeLinear = Kee[int](1)
    TonemapModeAces = Kee[int](2)
    TonemapModeHejlDawson = Kee[int](3)
    TonemapModeFilmic = Kee[int](4)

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
    Calls Qt's 'QString QQuick3DSceneEnvironment::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#tr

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
    #  QString QQuick3DSceneEnvironment::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN24QQuick3DSceneEnvironment2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def defaultAoDistance() -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::defaultAoDistance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#defaultAoDistance
    """
    #  float QQuick3DSceneEnvironment::defaultAoDistance()
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironment17defaultAoDistanceEv',
    )

  @staticmethod
  @overload(int, QQuick3DEffect)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DEffect)
  @overload(NoneType, NoneType)
  def qmlAppendEffect(
      list: Optional[int],
      effect: Optional[QQuick3DEffect],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::qmlAppendEffect(
    QQmlListProperty<QQuick3DEffect> *list, QQuick3DEffect *effect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#qmlAppendEffect

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DEffect>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    effect : Optional[QQuick3DEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::qmlAppendEffect(
    #      QQmlListProperty<QQuick3DEffect> *list, QQuick3DEffect *effect)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironment15qmlAppendEffectEP16QQmlListPr'
        'opertyI14QQuick3DEffectEPS1_',
        list, CuteMixin._addressOf(effect),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlEffectAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DEffect]:
    """
    Calls Qt's 'QQuick3DEffect
    *QQuick3DSceneEnvironment::qmlEffectAt(QQmlListProperty<QQuick3DEffect>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#qmlEffectAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DEffect>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DEffect *QQuick3DSceneEnvironment::qmlEffectAt(
    #      QQmlListProperty<QQuick3DEffect> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironment11qmlEffectAtEP16QQmlListProper'
        'tyI14QQuick3DEffectEx',
        list, index,
    )
    from . import QQuick3DEffect
    return QQuick3DEffect._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlEffectsCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DSceneEnvironment::qmlEffectsCount(
    QQmlListProperty<QQuick3DEffect> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#qmlEffectsCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DEffect>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DSceneEnvironment::qmlEffectsCount(
    #      QQmlListProperty<QQuick3DEffect> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironment15qmlEffectsCountEP16QQmlListPr'
        'opertyI14QQuick3DEffectE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearEffects(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::qmlClearEffects(
    QQmlListProperty<QQuick3DEffect> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#qmlClearEffects

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DEffect>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DSceneEnvironment::qmlClearEffects(
    #      QQmlListProperty<QQuick3DEffect> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironment15qmlClearEffectsEP16QQmlListPr'
        'opertyI14QQuick3DEffectE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DSceneEnvironment'
  #  The signals Qt declares in QQuick3DSceneEnvironment, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'antialiasingModeChanged', 'antialiasingQualityChanged',
      'temporalAAModeChanged', 'temporalAAEnabledChanged',
      'temporalAAStrengthChanged', 'backgroundModeChanged',
      'clearColorChanged', 'aoStrengthChanged', 'aoDistanceChanged',
      'aoSoftnessChanged', 'aoDitherChanged', 'aoSampleRateChanged',
      'aoBiasChanged', 'aoEnabledChanged', 'lightProbeChanged',
      'skyMaterialChanged', 'probeExposureChanged', 'probeHorizonChanged',
      'probeOrientationChanged', 'depthTestEnabledChanged',
      'depthPrePassEnabledChanged', 'tonemapModeChanged',
      'skyboxBlurAmountChanged', 'specularAAEnabledChanged',
      'lightmapperChanged', 'skyBoxCubeMapChanged', 'debugSettingsChanged',
      'scissorRectChanged', 'fogChanged', 'oitMethodChanged',
  )

  #  A C++ QQuick3DSceneEnvironment Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DSceneEnvironment'

  #  The functions Qt calls itself that QQuick3DSceneEnvironment is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'effectList': (
          'const QVector<QQuick3DEffect *> '
          '&QQuick3DSceneEnvironment::effectList() const',
      ),
  }

  #  The functions Qt calls itself that QQuick3DSceneEnvironment is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'useBuiltinTonemapper': (
          ('_ZNK24QQuick3DSceneEnvironment20useBuiltinTonemapperEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSceneEnvironment, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_effects = Field()
  m_antialiasingMode = Field()
  m_antialiasingQuality = Field()
  m_temporalAAMode = Field()
  m_temporalAAEnabled = Field()
  m_temporalAAStrength = Field()
  m_specularAAEnabled = Field()
  m_backgroundMode = Field()
  m_clearColor = Field()
  m_aoStrength = Field()
  m_aoDistance = Field()
  m_aoSoftness = Field()
  m_aoBias = Field()
  m_aoSampleRate = Field()
  m_aoDither = Field()
  m_aoEnabled = Field()
  m_lightProbe = Field()
  m_skyMaterial = Field()
  m_probeExposure = Field()
  m_probeHorizon = Field()
  m_probeOrientation = Field()
  m_depthTestEnabled = Field()
  m_depthPrePassEnabled = Field()
  m_tonemapMode = Field()
  m_skyboxBlurAmount = Field()
  m_lightmapper = Field()
  m_lightmapperSignalConnection = Field()
  m_skyBoxCubeMap = Field()
  m_debugSettings = Field()
  m_scissorRect = Field()
  m_debugSettingsSignalConnection = Field()
  m_gridEnabled = Field()
  m_gridFlags = Field()
  m_gridScale = Field()
  m_fog = Field()
  m_fogSignalConnection = Field()
  m_oitMethod = Field()
  m_dirtyFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effects.GET
  def _getM_effects(self) -> QList[QQuick3DEffect]:
    """
    Reads Qt's data member 'QVector<QQuick3DEffect *>
    QQuick3DSceneEnvironment::m_effects' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DSceneEnvironment. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QQuick3DEffect *>
    #      QQuick3DSceneEnvironment::m_effects
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment9m_effects',
    )
    from . import QQuick3DEffect
    return QList[QQuick3DEffect]._cuteInside(address, self)

  @m_antialiasingMode.GET
  def _getM_antialiasingMode(self) -> QQuick3DEnvironmentAAModeValues:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAModeValues
    QQuick3DSceneEnvironment::m_antialiasingMode'.
    """
    #  reads the data member QQuick3DEnvironmentAAModeValues
    #      QQuick3DSceneEnvironment::m_antialiasingMode
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentAAModeValues(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment18m_antialiasingMode',
        ))

  @m_antialiasingQuality.GET
  def _getM_antialiasingQuality(self) -> QQuick3DEnvironmentAAQualityValues:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAQualityValues
    QQuick3DSceneEnvironment::m_antialiasingQuality'.
    """
    #  reads the data member QQuick3DEnvironmentAAQualityValues
    #      QQuick3DSceneEnvironment::m_antialiasingQuality
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentAAQualityValues(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment21m_antialiasingQuality',
        ))

  @m_temporalAAMode.GET
  def _getM_temporalAAMode(self) -> QQuick3DEnvironmentTemporalAAMode:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode
    QQuick3DSceneEnvironment::m_temporalAAMode'.
    """
    #  reads the data member QQuick3DEnvironmentTemporalAAMode
    #      QQuick3DSceneEnvironment::m_temporalAAMode
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentTemporalAAMode(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment16m_temporalAAMode',
        ))

  @m_temporalAAEnabled.GET
  def _getM_temporalAAEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneEnvironment::m_temporalAAEnabled'.
    """
    #  reads the data member bool
    #      QQuick3DSceneEnvironment::m_temporalAAEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment19m_temporalAAEnabled',
    )

  @m_temporalAAStrength.GET
  def _getM_temporalAAStrength(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DSceneEnvironment::m_temporalAAStrength'.
    """
    #  reads the data member float
    #      QQuick3DSceneEnvironment::m_temporalAAStrength
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment20m_temporalAAStrength',
    )

  @m_specularAAEnabled.GET
  def _getM_specularAAEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneEnvironment::m_specularAAEnabled'.
    """
    #  reads the data member bool
    #      QQuick3DSceneEnvironment::m_specularAAEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment19m_specularAAEnabled',
    )

  @m_backgroundMode.GET
  def _getM_backgroundMode(self) -> QQuick3DEnvironmentBackgroundTypes:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentBackgroundTypes
    QQuick3DSceneEnvironment::m_backgroundMode'.
    """
    #  reads the data member QQuick3DEnvironmentBackgroundTypes
    #      QQuick3DSceneEnvironment::m_backgroundMode
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentBackgroundTypes(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment16m_backgroundMode',
        ))

  @m_clearColor.GET
  def _getM_clearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuick3DSceneEnvironment::m_clearColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSceneEnvironment. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuick3DSceneEnvironment::m_clearColor
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_aoStrength.GET
  def _getM_aoStrength(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_aoStrength'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_aoStrength
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_aoStrength',
    )

  @m_aoDistance.GET
  def _getM_aoDistance(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_aoDistance'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_aoDistance
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_aoDistance',
    )

  @m_aoSoftness.GET
  def _getM_aoSoftness(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_aoSoftness'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_aoSoftness
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_aoSoftness',
    )

  @m_aoBias.GET
  def _getM_aoBias(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_aoBias'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_aoBias
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment8m_aoBias',
    )

  @m_aoSampleRate.GET
  def _getM_aoSampleRate(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DSceneEnvironment::m_aoSampleRate'.
    """
    #  reads the data member int QQuick3DSceneEnvironment::m_aoSampleRate
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment14m_aoSampleRate',
    )

  @m_aoDither.GET
  def _getM_aoDither(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneEnvironment::m_aoDither'.
    """
    #  reads the data member bool QQuick3DSceneEnvironment::m_aoDither
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment10m_aoDither',
    )

  @m_aoEnabled.GET
  def _getM_aoEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneEnvironment::m_aoEnabled'.
    """
    #  reads the data member bool QQuick3DSceneEnvironment::m_aoEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment11m_aoEnabled',
    )

  @m_lightProbe.GET
  def _getM_lightProbe(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuick3DSceneEnvironment::m_lightProbe'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuick3DSceneEnvironment::m_lightProbe
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_lightProbe',
    )
    from . import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @m_skyMaterial.GET
  def _getM_skyMaterial(self) -> Optional[QQuick3DSkyMaterial]:
    """
    Reads Qt's data member 'QQuick3DSkyMaterial *
    QQuick3DSceneEnvironment::m_skyMaterial'.
    """
    #  reads the data member QQuick3DSkyMaterial *
    #      QQuick3DSceneEnvironment::m_skyMaterial
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment13m_skyMaterial',
    )
    from . import QQuick3DSkyMaterial
    return QQuick3DSkyMaterial._cuteAt(address)

  @m_probeExposure.GET
  def _getM_probeExposure(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_probeExposure'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_probeExposure
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment15m_probeExposure',
    )

  @m_probeHorizon.GET
  def _getM_probeHorizon(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_probeHorizon'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_probeHorizon
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment14m_probeHorizon',
    )

  @m_probeOrientation.GET
  def _getM_probeOrientation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DSceneEnvironment::m_probeOrientation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneEnvironment. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DSceneEnvironment::m_probeOrientation
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment18m_probeOrientation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_depthTestEnabled.GET
  def _getM_depthTestEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneEnvironment::m_depthTestEnabled'.
    """
    #  reads the data member bool
    #      QQuick3DSceneEnvironment::m_depthTestEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment18m_depthTestEnabled',
    )

  @m_depthPrePassEnabled.GET
  def _getM_depthPrePassEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneEnvironment::m_depthPrePassEnabled'.
    """
    #  reads the data member bool
    #      QQuick3DSceneEnvironment::m_depthPrePassEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment21m_depthPrePassEnabled',
    )

  @m_tonemapMode.GET
  def _getM_tonemapMode(self) -> QQuick3DEnvironmentTonemapModes:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTonemapModes
    QQuick3DSceneEnvironment::m_tonemapMode'.
    """
    #  reads the data member QQuick3DEnvironmentTonemapModes
    #      QQuick3DSceneEnvironment::m_tonemapMode
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentTonemapModes(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment13m_tonemapMode',
        ))

  @m_skyboxBlurAmount.GET
  def _getM_skyboxBlurAmount(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DSceneEnvironment::m_skyboxBlurAmount'.
    """
    #  reads the data member float
    #      QQuick3DSceneEnvironment::m_skyboxBlurAmount
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment18m_skyboxBlurAmount',
    )

  @m_lightmapper.GET
  def _getM_lightmapper(self) -> Optional[QQuick3DLightmapper]:
    """
    Reads Qt's data member 'QQuick3DLightmapper *
    QQuick3DSceneEnvironment::m_lightmapper'.
    """
    #  reads the data member QQuick3DLightmapper *
    #      QQuick3DSceneEnvironment::m_lightmapper
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment13m_lightmapper',
    )
    from . import QQuick3DLightmapper
    return QQuick3DLightmapper._cuteAt(address)

  @m_lightmapperSignalConnection.GET
  def _getM_lightmapperSignalConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_lightmapperSignalConnection' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuick3DSceneEnvironment. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_lightmapperSignalConnection
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment29m_lightmapperSignalConnecti'
        'on',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_skyBoxCubeMap.GET
  def _getM_skyBoxCubeMap(self) -> Optional[QQuick3DCubeMapTexture]:
    """
    Reads Qt's data member 'QQuick3DCubeMapTexture *
    QQuick3DSceneEnvironment::m_skyBoxCubeMap'.
    """
    #  reads the data member QQuick3DCubeMapTexture *
    #      QQuick3DSceneEnvironment::m_skyBoxCubeMap
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment15m_skyBoxCubeMap',
    )
    from . import QQuick3DCubeMapTexture
    return QQuick3DCubeMapTexture._cuteAt(address)

  @m_debugSettings.GET
  def _getM_debugSettings(self) -> Optional[QQuick3DDebugSettings]:
    """
    Reads Qt's data member 'QQuick3DDebugSettings *
    QQuick3DSceneEnvironment::m_debugSettings'.
    """
    #  reads the data member QQuick3DDebugSettings *
    #      QQuick3DSceneEnvironment::m_debugSettings
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment15m_debugSettings',
    )
    from . import QQuick3DDebugSettings
    return QQuick3DDebugSettings._cuteAt(address)

  @m_scissorRect.GET
  def _getM_scissorRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQuick3DSceneEnvironment::m_scissorRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSceneEnvironment. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQuick3DSceneEnvironment::m_scissorRect
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment13m_scissorRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_debugSettingsSignalConnection.GET
  def _getM_debugSettingsSignalConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_debugSettingsSignalConnection' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuick3DSceneEnvironment. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_debugSettingsSignalConnection
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment31m_debugSettingsSignalConnec'
        'tion',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_gridEnabled.GET
  def _getM_gridEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneEnvironment::m_gridEnabled'.
    """
    #  reads the data member bool QQuick3DSceneEnvironment::m_gridEnabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment13m_gridEnabled',
    )

  @m_gridFlags.GET
  def _getM_gridFlags(self) -> int:
    """
    Reads Qt's data member 'uint QQuick3DSceneEnvironment::m_gridFlags'.
    """
    #  reads the data member uint QQuick3DSceneEnvironment::m_gridFlags
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment11m_gridFlags',
    )

  @m_gridScale.GET
  def _getM_gridScale(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DSceneEnvironment::m_gridScale'.
    """
    #  reads the data member float QQuick3DSceneEnvironment::m_gridScale
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment11m_gridScale',
    )

  @m_fog.GET
  def _getM_fog(self) -> Optional[QQuick3DFog]:
    """
    Reads Qt's data member 'QQuick3DFog * QQuick3DSceneEnvironment::m_fog'.
    """
    #  reads the data member QQuick3DFog * QQuick3DSceneEnvironment::m_fog
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment5m_fog',
    )
    from . import QQuick3DFog
    return QQuick3DFog._cuteAt(address)

  @m_fogSignalConnection.GET
  def _getM_fogSignalConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_fogSignalConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneEnvironment. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_fogSignalConnection
    address = self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment21m_fogSignalConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_oitMethod.GET
  def _getM_oitMethod(self) -> QQuick3DEnvironmentOITMethod:
    """
    Reads Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentOITMethod
    QQuick3DSceneEnvironment::m_oitMethod'.
    """
    #  reads the data member QQuick3DEnvironmentOITMethod
    #      QQuick3DSceneEnvironment::m_oitMethod
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentOITMethod(
        self.uglySide.call(
            'ritual_get_24QQuick3DSceneEnvironment11m_oitMethod',
        ))

  @m_dirtyFlags.GET
  def _getM_dirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QQuick3DSceneEnvironment::InternalDirtyFlagT
    QQuick3DSceneEnvironment::m_dirtyFlags'.
    """
    #  reads the data member InternalDirtyFlagT
    #      QQuick3DSceneEnvironment::m_dirtyFlags
    return self.uglySide.call(
        'ritual_get_24QQuick3DSceneEnvironment12m_dirtyFlags',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DSceneEnvironment::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DSceneEnvironment::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def antialiasingMode(self) -> QQuick3DEnvironmentAAModeValues:
    """
    Calls Qt's 'QQuick3DEnvironmentAAModeValues
    QQuick3DSceneEnvironment::antialiasingMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#antialiasingMode

    Returns
    -------

    QQuick3DEnvironmentAAModeValues
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentAAModeValues(number)' gives.
    """
    #  QQuick3DEnvironmentAAModeValues
    #      QQuick3DSceneEnvironment::antialiasingMode() const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentAAModeValues(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment16antialiasingModeEv',
        ))

  def antialiasingQuality(self) -> QQuick3DEnvironmentAAQualityValues:
    """
    Calls Qt's 'QQuick3DEnvironmentAAQualityValues
    QQuick3DSceneEnvironment::antialiasingQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#antialiasingQuality

    Returns
    -------

    QQuick3DEnvironmentAAQualityValues
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentAAQualityValues(number)' gives.
    """
    #  QQuick3DEnvironmentAAQualityValues
    #      QQuick3DSceneEnvironment::antialiasingQuality() const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentAAQualityValues(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment19antialiasingQualityEv',
        ))

  def temporalAAMode(self) -> QQuick3DEnvironmentTemporalAAMode:
    """
    Calls Qt's 'QQuick3DEnvironmentTemporalAAMode
    QQuick3DSceneEnvironment::temporalAAMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#temporalAAMode

    Returns
    -------

    QQuick3DEnvironmentTemporalAAMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentTemporalAAMode(number)' gives.
    """
    #  QQuick3DEnvironmentTemporalAAMode
    #      QQuick3DSceneEnvironment::temporalAAMode() const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentTemporalAAMode(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment14temporalAAModeEv',
        ))

  def temporalAAEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::temporalAAEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#temporalAAEnabled
    """
    #  bool QQuick3DSceneEnvironment::temporalAAEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment17temporalAAEnabledEv',
    )

  def temporalAAStrength(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::temporalAAStrength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#temporalAAStrength
    """
    #  float QQuick3DSceneEnvironment::temporalAAStrength() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment18temporalAAStrengthEv',
    )

  def backgroundMode(self) -> QQuick3DEnvironmentBackgroundTypes:
    """
    Calls Qt's 'QQuick3DEnvironmentBackgroundTypes
    QQuick3DSceneEnvironment::backgroundMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#backgroundMode

    Returns
    -------

    QQuick3DEnvironmentBackgroundTypes
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentBackgroundTypes(number)' gives.
    """
    #  QQuick3DEnvironmentBackgroundTypes
    #      QQuick3DSceneEnvironment::backgroundMode() const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentBackgroundTypes(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment14backgroundModeEv',
        ))

  def clearColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuick3DSceneEnvironment::clearColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#clearColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuick3DSceneEnvironment::clearColor() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10clearColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def aoStrength(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::aoStrength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoStrength
    """
    #  float QQuick3DSceneEnvironment::aoStrength() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10aoStrengthEv',
    )

  def aoDistance(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::aoDistance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoDistance
    """
    #  float QQuick3DSceneEnvironment::aoDistance() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10aoDistanceEv',
    )

  def aoSoftness(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::aoSoftness() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoSoftness
    """
    #  float QQuick3DSceneEnvironment::aoSoftness() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10aoSoftnessEv',
    )

  def aoDither(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::aoDither() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoDither
    """
    #  bool QQuick3DSceneEnvironment::aoDither() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment8aoDitherEv',
    )

  def aoSampleRate(self) -> int:
    """
    Calls Qt's 'int QQuick3DSceneEnvironment::aoSampleRate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoSampleRate
    """
    #  int QQuick3DSceneEnvironment::aoSampleRate() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment12aoSampleRateEv',
    )

  def aoBias(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::aoBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoBias
    """
    #  float QQuick3DSceneEnvironment::aoBias() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment6aoBiasEv',
    )

  def aoEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::aoEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoEnabled
    """
    #  bool QQuick3DSceneEnvironment::aoEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment9aoEnabledEv',
    )

  def lightProbe(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuick3DSceneEnvironment::lightProbe()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#lightProbe

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuick3DSceneEnvironment::lightProbe() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10lightProbeEv',
    )
    from . import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  def skyMaterial(self) -> Optional[QQuick3DSkyMaterial]:
    """
    Calls Qt's 'QQuick3DSkyMaterial *QQuick3DSceneEnvironment::skyMaterial()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#skyMaterial

    Returns
    -------

    Optional[QQuick3DSkyMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DSkyMaterial *QQuick3DSceneEnvironment::skyMaterial() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment11skyMaterialEv',
    )
    from . import QQuick3DSkyMaterial
    return QQuick3DSkyMaterial._cuteAt(address)

  def probeExposure(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::probeExposure() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#probeExposure
    """
    #  float QQuick3DSceneEnvironment::probeExposure() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment13probeExposureEv',
    )

  def probeHorizon(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::probeHorizon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#probeHorizon
    """
    #  float QQuick3DSceneEnvironment::probeHorizon() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment12probeHorizonEv',
    )

  def probeOrientation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DSceneEnvironment::probeOrientation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#probeOrientation

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DSceneEnvironment::probeOrientation() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment16probeOrientationEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def depthTestEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::depthTestEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#depthTestEnabled
    """
    #  bool QQuick3DSceneEnvironment::depthTestEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment16depthTestEnabledEv',
    )

  def depthPrePassEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::depthPrePassEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#depthPrePassEnabled
    """
    #  bool QQuick3DSceneEnvironment::depthPrePassEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment19depthPrePassEnabledEv',
    )

  def tonemapMode(self) -> QQuick3DEnvironmentTonemapModes:
    """
    Calls Qt's 'QQuick3DEnvironmentTonemapModes
    QQuick3DSceneEnvironment::tonemapMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#tonemapMode

    Returns
    -------

    QQuick3DEnvironmentTonemapModes
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentTonemapModes(number)' gives.
    """
    #  QQuick3DEnvironmentTonemapModes
    #      QQuick3DSceneEnvironment::tonemapMode() const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentTonemapModes(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment11tonemapModeEv',
        ))

  def skyboxBlurAmount(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::skyboxBlurAmount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#skyboxBlurAmount
    """
    #  float QQuick3DSceneEnvironment::skyboxBlurAmount() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment16skyboxBlurAmountEv',
    )

  def specularAAEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::specularAAEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#specularAAEnabled
    """
    #  bool QQuick3DSceneEnvironment::specularAAEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment17specularAAEnabledEv',
    )

  def lightmapper(self) -> Optional[QQuick3DLightmapper]:
    """
    Calls Qt's 'QQuick3DLightmapper *QQuick3DSceneEnvironment::lightmapper()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#lightmapper

    Returns
    -------

    Optional[QQuick3DLightmapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DLightmapper *QQuick3DSceneEnvironment::lightmapper() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment11lightmapperEv',
    )
    from . import QQuick3DLightmapper
    return QQuick3DLightmapper._cuteAt(address)

  def skyBoxCubeMap(self) -> Optional[QQuick3DCubeMapTexture]:
    """
    Calls Qt's 'QQuick3DCubeMapTexture
    *QQuick3DSceneEnvironment::skyBoxCubeMap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#skyBoxCubeMap

    Returns
    -------

    Optional[QQuick3DCubeMapTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DCubeMapTexture *QQuick3DSceneEnvironment::skyBoxCubeMap()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment13skyBoxCubeMapEv',
    )
    from . import QQuick3DCubeMapTexture
    return QQuick3DCubeMapTexture._cuteAt(address)

  def debugSettings(self) -> Optional[QQuick3DDebugSettings]:
    """
    Calls Qt's 'QQuick3DDebugSettings
    *QQuick3DSceneEnvironment::debugSettings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#debugSettings

    Returns
    -------

    Optional[QQuick3DDebugSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DDebugSettings *QQuick3DSceneEnvironment::debugSettings() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment13debugSettingsEv',
    )
    from . import QQuick3DDebugSettings
    return QQuick3DDebugSettings._cuteAt(address)

  def scissorRect(self) -> QRect:
    """
    Calls Qt's 'QRect QQuick3DSceneEnvironment::scissorRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#scissorRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQuick3DSceneEnvironment::scissorRect() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment11scissorRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def fog(self) -> Optional[QQuick3DFog]:
    """
    Calls Qt's 'QQuick3DFog *QQuick3DSceneEnvironment::fog() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#fog

    Returns
    -------

    Optional[QQuick3DFog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DFog *QQuick3DSceneEnvironment::fog() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment3fogEv',
    )
    from . import QQuick3DFog
    return QQuick3DFog._cuteAt(address)

  def oitMethod(self) -> QQuick3DEnvironmentOITMethod:
    """
    Calls Qt's 'QQuick3DEnvironmentOITMethod
    QQuick3DSceneEnvironment::oitMethod() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#oitMethod

    Returns
    -------

    QQuick3DEnvironmentOITMethod
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DEnvironmentOITMethod(number)' gives.
    """
    #  QQuick3DEnvironmentOITMethod QQuick3DSceneEnvironment::oitMethod()
    #      const
    return QQuick3DSceneEnvironment.QQuick3DEnvironmentOITMethod(
        self.uglySide.call(
            'ritual_ZNK24QQuick3DSceneEnvironment9oitMethodEv',
        ))

  def gridEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::gridEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#gridEnabled
    """
    #  bool QQuick3DSceneEnvironment::gridEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment11gridEnabledEv',
    )

  def gridScale(self) -> float:
    """
    Calls Qt's 'float QQuick3DSceneEnvironment::gridScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#gridScale
    """
    #  float QQuick3DSceneEnvironment::gridScale() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment9gridScaleEv',
    )

  def gridFlags(self) -> int:
    """
    Calls Qt's 'uint QQuick3DSceneEnvironment::gridFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#gridFlags
    """
    #  uint QQuick3DSceneEnvironment::gridFlags() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment9gridFlagsEv',
    )

  def effectList(self) -> QList[QQuick3DEffect]:
    """
    Calls Qt's 'const QVector<QQuick3DEffect *>
    &QQuick3DSceneEnvironment::effectList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#effectList

    Returns
    -------

    QList[QQuick3DEffect]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QVector<QQuick3DEffect *>
    #      &QQuick3DSceneEnvironment::effectList() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DSceneEnvironment10effectListEv',
    )
    from . import QQuick3DEffect
    return QList[QQuick3DEffect]._cuteOwning(address)

  def useBuiltinTonemapper(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DSceneEnvironment::useBuiltinTonemapper() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#useBuiltinTonemapper
    """
    #  bool QQuick3DSceneEnvironment::useBuiltinTonemapper() const
    ritual = 'ritual_ZNK24QQuick3DSceneEnvironment20useBuiltinTonemapperEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QQuick3DSceneEnvironment20useBuiltinTonemapperEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_effects.SET
  def _setM_effects(self, value: QList[QQuick3DEffect]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DEffect *>
    QQuick3DSceneEnvironment::m_effects'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DEffect
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DEffect](value)
    if not isinstance(value, QList[QQuick3DEffect]):
      raise TypeException('m_effects', value, QList[QQuick3DEffect])
    #  writes the data member QVector<QQuick3DEffect *>
    #      QQuick3DSceneEnvironment::m_effects
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment9m_effects',
        self._valueOf(value),
    )

  @m_antialiasingMode.SET
  def _setM_antialiasingMode(
      self,
      value: QQuick3DEnvironmentAAModeValues,
  ) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAModeValues
    QQuick3DSceneEnvironment::m_antialiasingMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentAAModeValues):
      raise TypeException(
          'm_antialiasingMode', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentAAModeValues)
    #  writes the data member QQuick3DEnvironmentAAModeValues
    #      QQuick3DSceneEnvironment::m_antialiasingMode
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment18m_antialiasingMode',
        value.value,
    )

  @m_antialiasingQuality.SET
  def _setM_antialiasingQuality(
      self,
      value: QQuick3DEnvironmentAAQualityValues,
  ) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentAAQualityValues
    QQuick3DSceneEnvironment::m_antialiasingQuality'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentAAQualityValues):
      raise TypeException(
          'm_antialiasingQuality', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentAAQualityValues)
    #  writes the data member QQuick3DEnvironmentAAQualityValues
    #      QQuick3DSceneEnvironment::m_antialiasingQuality
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment21m_antialiasingQuality',
        value.value,
    )

  @m_temporalAAMode.SET
  def _setM_temporalAAMode(
      self,
      value: QQuick3DEnvironmentTemporalAAMode,
  ) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode
    QQuick3DSceneEnvironment::m_temporalAAMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentTemporalAAMode):
      raise TypeException(
          'm_temporalAAMode', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentTemporalAAMode)
    #  writes the data member QQuick3DEnvironmentTemporalAAMode
    #      QQuick3DSceneEnvironment::m_temporalAAMode
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment16m_temporalAAMode',
        value.value,
    )

  @m_temporalAAEnabled.SET
  def _setM_temporalAAEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneEnvironment::m_temporalAAEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_temporalAAEnabled', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneEnvironment::m_temporalAAEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment19m_temporalAAEnabled', value,
    )

  @m_temporalAAStrength.SET
  def _setM_temporalAAStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DSceneEnvironment::m_temporalAAStrength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_temporalAAStrength', value, int, float)
    #  writes the data member float
    #      QQuick3DSceneEnvironment::m_temporalAAStrength
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment20m_temporalAAStrength', value,
    )

  @m_specularAAEnabled.SET
  def _setM_specularAAEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneEnvironment::m_specularAAEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_specularAAEnabled', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneEnvironment::m_specularAAEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment19m_specularAAEnabled', value,
    )

  @m_backgroundMode.SET
  def _setM_backgroundMode(
      self,
      value: QQuick3DEnvironmentBackgroundTypes,
  ) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentBackgroundTypes
    QQuick3DSceneEnvironment::m_backgroundMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentBackgroundTypes):
      raise TypeException(
          'm_backgroundMode', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentBackgroundTypes)
    #  writes the data member QQuick3DEnvironmentBackgroundTypes
    #      QQuick3DSceneEnvironment::m_backgroundMode
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment16m_backgroundMode',
        value.value,
    )

  @m_clearColor.SET
  def _setM_clearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuick3DSceneEnvironment::m_clearColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_clearColor', value, QColor)
    #  writes the data member QColor QQuick3DSceneEnvironment::m_clearColor
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_clearColor',
        self._valueOf(value),
    )

  @m_aoStrength.SET
  def _setM_aoStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_aoStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aoStrength', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_aoStrength
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_aoStrength', value,
    )

  @m_aoDistance.SET
  def _setM_aoDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_aoDistance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aoDistance', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_aoDistance
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_aoDistance', value,
    )

  @m_aoSoftness.SET
  def _setM_aoSoftness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_aoSoftness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aoSoftness', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_aoSoftness
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_aoSoftness', value,
    )

  @m_aoBias.SET
  def _setM_aoBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_aoBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aoBias', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_aoBias
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment8m_aoBias', value,
    )

  @m_aoSampleRate.SET
  def _setM_aoSampleRate(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DSceneEnvironment::m_aoSampleRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_aoSampleRate', value, int)
    #  writes the data member int QQuick3DSceneEnvironment::m_aoSampleRate
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment14m_aoSampleRate', value,
    )

  @m_aoDither.SET
  def _setM_aoDither(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneEnvironment::m_aoDither'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_aoDither', value, bool)
    #  writes the data member bool QQuick3DSceneEnvironment::m_aoDither
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment10m_aoDither', value,
    )

  @m_aoEnabled.SET
  def _setM_aoEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneEnvironment::m_aoEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_aoEnabled', value, bool)
    #  writes the data member bool QQuick3DSceneEnvironment::m_aoEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment11m_aoEnabled', value,
    )

  @m_lightProbe.SET
  def _setM_lightProbe(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuick3DSceneEnvironment::m_lightProbe'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException('m_lightProbe', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuick3DSceneEnvironment::m_lightProbe
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_lightProbe',
        self._addressOf(value),
    )

  @m_skyMaterial.SET
  def _setM_skyMaterial(self, value: QQuick3DSkyMaterial) -> None:
    """
    Writes Qt's data member 'QQuick3DSkyMaterial *
    QQuick3DSceneEnvironment::m_skyMaterial'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DSkyMaterial
    if not isinstance(value, (QQuick3DSkyMaterial, NoneType)):
      raise TypeException(
          'm_skyMaterial', value, QQuick3DSkyMaterial, NoneType)
    #  writes the data member QQuick3DSkyMaterial *
    #      QQuick3DSceneEnvironment::m_skyMaterial
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment13m_skyMaterial',
        self._addressOf(value),
    )

  @m_probeExposure.SET
  def _setM_probeExposure(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DSceneEnvironment::m_probeExposure'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_probeExposure', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_probeExposure
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment15m_probeExposure', value,
    )

  @m_probeHorizon.SET
  def _setM_probeHorizon(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_probeHorizon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_probeHorizon', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_probeHorizon
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment14m_probeHorizon', value,
    )

  @m_probeOrientation.SET
  def _setM_probeOrientation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DSceneEnvironment::m_probeOrientation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_probeOrientation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DSceneEnvironment::m_probeOrientation
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment18m_probeOrientation',
        self._valueOf(value),
    )

  @m_depthTestEnabled.SET
  def _setM_depthTestEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneEnvironment::m_depthTestEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthTestEnabled', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneEnvironment::m_depthTestEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment18m_depthTestEnabled', value,
    )

  @m_depthPrePassEnabled.SET
  def _setM_depthPrePassEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneEnvironment::m_depthPrePassEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthPrePassEnabled', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneEnvironment::m_depthPrePassEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment21m_depthPrePassEnabled',
        value,
    )

  @m_tonemapMode.SET
  def _setM_tonemapMode(
      self,
      value: QQuick3DEnvironmentTonemapModes,
  ) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTonemapModes
    QQuick3DSceneEnvironment::m_tonemapMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentTonemapModes):
      raise TypeException(
          'm_tonemapMode', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentTonemapModes)
    #  writes the data member QQuick3DEnvironmentTonemapModes
    #      QQuick3DSceneEnvironment::m_tonemapMode
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment13m_tonemapMode', value.value,
    )

  @m_skyboxBlurAmount.SET
  def _setM_skyboxBlurAmount(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DSceneEnvironment::m_skyboxBlurAmount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_skyboxBlurAmount', value, int, float)
    #  writes the data member float
    #      QQuick3DSceneEnvironment::m_skyboxBlurAmount
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment18m_skyboxBlurAmount', value,
    )

  @m_lightmapper.SET
  def _setM_lightmapper(self, value: QQuick3DLightmapper) -> None:
    """
    Writes Qt's data member 'QQuick3DLightmapper *
    QQuick3DSceneEnvironment::m_lightmapper'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DLightmapper
    if not isinstance(value, (QQuick3DLightmapper, NoneType)):
      raise TypeException(
          'm_lightmapper', value, QQuick3DLightmapper, NoneType)
    #  writes the data member QQuick3DLightmapper *
    #      QQuick3DSceneEnvironment::m_lightmapper
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment13m_lightmapper',
        self._addressOf(value),
    )

  @m_lightmapperSignalConnection.SET
  def _setM_lightmapperSignalConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_lightmapperSignalConnection'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_lightmapperSignalConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_lightmapperSignalConnection
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment29m_lightmapperSignalConnecti'
        'on',
        self._valueOf(value),
    )

  @m_skyBoxCubeMap.SET
  def _setM_skyBoxCubeMap(self, value: QQuick3DCubeMapTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DCubeMapTexture *
    QQuick3DSceneEnvironment::m_skyBoxCubeMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DCubeMapTexture
    if not isinstance(value, (QQuick3DCubeMapTexture, NoneType)):
      raise TypeException(
          'm_skyBoxCubeMap', value, QQuick3DCubeMapTexture, NoneType)
    #  writes the data member QQuick3DCubeMapTexture *
    #      QQuick3DSceneEnvironment::m_skyBoxCubeMap
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment15m_skyBoxCubeMap',
        self._addressOf(value),
    )

  @m_debugSettings.SET
  def _setM_debugSettings(self, value: QQuick3DDebugSettings) -> None:
    """
    Writes Qt's data member 'QQuick3DDebugSettings *
    QQuick3DSceneEnvironment::m_debugSettings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DDebugSettings
    if not isinstance(value, (QQuick3DDebugSettings, NoneType)):
      raise TypeException(
          'm_debugSettings', value, QQuick3DDebugSettings, NoneType)
    #  writes the data member QQuick3DDebugSettings *
    #      QQuick3DSceneEnvironment::m_debugSettings
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment15m_debugSettings',
        self._addressOf(value),
    )

  @m_scissorRect.SET
  def _setM_scissorRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQuick3DSceneEnvironment::m_scissorRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_scissorRect', value, QRect)
    #  writes the data member QRect QQuick3DSceneEnvironment::m_scissorRect
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment13m_scissorRect',
        self._valueOf(value),
    )

  @m_debugSettingsSignalConnection.SET
  def _setM_debugSettingsSignalConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_debugSettingsSignalConnection'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_debugSettingsSignalConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_debugSettingsSignalConnection
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment31m_debugSettingsSignalConnec'
        'tion',
        self._valueOf(value),
    )

  @m_gridEnabled.SET
  def _setM_gridEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneEnvironment::m_gridEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridEnabled', value, bool)
    #  writes the data member bool QQuick3DSceneEnvironment::m_gridEnabled
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment13m_gridEnabled', value,
    )

  @m_gridFlags.SET
  def _setM_gridFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuick3DSceneEnvironment::m_gridFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gridFlags', value, int)
    #  writes the data member uint QQuick3DSceneEnvironment::m_gridFlags
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment11m_gridFlags', value,
    )

  @m_gridScale.SET
  def _setM_gridScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DSceneEnvironment::m_gridScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_gridScale', value, int, float)
    #  writes the data member float QQuick3DSceneEnvironment::m_gridScale
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment11m_gridScale', value,
    )

  @m_fog.SET
  def _setM_fog(self, value: QQuick3DFog) -> None:
    """
    Writes Qt's data member 'QQuick3DFog * QQuick3DSceneEnvironment::m_fog'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DFog
    if not isinstance(value, (QQuick3DFog, NoneType)):
      raise TypeException('m_fog', value, QQuick3DFog, NoneType)
    #  writes the data member QQuick3DFog * QQuick3DSceneEnvironment::m_fog
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment5m_fog',
        self._addressOf(value),
    )

  @m_fogSignalConnection.SET
  def _setM_fogSignalConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuick3DSceneEnvironment::m_fogSignalConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_fogSignalConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuick3DSceneEnvironment::m_fogSignalConnection
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment21m_fogSignalConnection',
        self._valueOf(value),
    )

  @m_oitMethod.SET
  def _setM_oitMethod(self, value: QQuick3DEnvironmentOITMethod) -> None:
    """
    Writes Qt's data member
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentOITMethod
    QQuick3DSceneEnvironment::m_oitMethod'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DSceneEnvironment.QQuick3DEnvironmentOITMethod):
      raise TypeException(
          'm_oitMethod', value, QQuick3DSceneEnvironment.QQuick3DEnvironmentOITMethod)
    #  writes the data member QQuick3DEnvironmentOITMethod
    #      QQuick3DSceneEnvironment::m_oitMethod
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment11m_oitMethod', value.value,
    )

  @m_dirtyFlags.SET
  def _setM_dirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneEnvironment::InternalDirtyFlagT
    QQuick3DSceneEnvironment::m_dirtyFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyFlags', value, int)
    #  writes the data member InternalDirtyFlagT
    #      QQuick3DSceneEnvironment::m_dirtyFlags
    self.uglySide.call(
        'ritual_set_24QQuick3DSceneEnvironment12m_dirtyFlags', value,
    )

  @overload(bool)
  def setAoEnabled(self, newAoEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoEnabled(bool
    newAoEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoEnabled

    Parameters
    ----------

    newAoEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoEnabled(bool newAoEnabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment12setAoEnabledEb', newAoEnabled,
    )

  @overload(bool)
  def setGridEnabled(self, newGridEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setGridEnabled(bool
    newGridEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setGridEnabled

    Parameters
    ----------

    newGridEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setGridEnabled(bool newGridEnabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment14setGridEnabledEb',
        newGridEnabled,
    )

  @overload(float)
  def setGridScale(self, newGridScale: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setGridScale(float
    newGridScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setGridScale

    Parameters
    ----------

    newGridScale : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setGridScale(float newGridScale)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment12setGridScaleEf', newGridScale,
    )

  @overload(int)
  def setGridFlags(self, newGridFlags: int) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setGridFlags(uint
    newGridFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setGridFlags

    Parameters
    ----------

    newGridFlags : int
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setGridFlags(uint newGridFlags)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment12setGridFlagsEj', newGridFlags,
    )

  @overload(QQuick3DEnvironmentAAModeValues)
  def setAntialiasingMode(
      self,
      antialiasingMode: QQuick3DEnvironmentAAModeValues,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setAntialiasingMode(QQuick3DSceneEnvironment::
    QQuick3DEnvironmentAAModeValues antialiasingMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAntialiasingMode

    Parameters
    ----------

    antialiasingMode : QQuick3DEnvironmentAAModeValues
      Passed on as its number.
    """
    #  void QQuick3DSceneEnvironment::setAntialiasingMode(
    #      QQuick3DSceneEnvironment::QQuick3DEnvironmentAAModeValues
    #      antialiasingMode)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19setAntialiasingModeENS_31QQui'
        'ck3DEnvironmentAAModeValuesE',
        antialiasingMode.value,
    )

  @overload(QQuick3DEnvironmentAAQualityValues)
  def setAntialiasingQuality(
      self,
      antialiasingQuality: QQuick3DEnvironmentAAQualityValues,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAntialiasingQuality(
    QQuick3DSceneEnvironment::QQuick3DEnvironmentAAQualityValues
    antialiasingQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html

    Parameters
    ----------

    antialiasingQuality : QQuick3DEnvironmentAAQualityValues
      Passed on as its number.
    """
    #  void QQuick3DSceneEnvironment::setAntialiasingQuality(
    #      QQuick3DSceneEnvironment::QQuick3DEnvironmentAAQualityValues
    #      antialiasingQuality)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment22setAntialiasingQualityENS_34Q'
        'Quick3DEnvironmentAAQualityValuesE',
        antialiasingQuality.value,
    )

  @overload(bool)
  def setTemporalAAEnabled(self, temporalAAEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setTemporalAAEnabled(bool
    temporalAAEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setTemporalAAEnabled

    Parameters
    ----------

    temporalAAEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setTemporalAAEnabled(bool
    #      temporalAAEnabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment20setTemporalAAEnabledEb',
        temporalAAEnabled,
    )

  @overload(float)
  def setTemporalAAStrength(self, strength: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setTemporalAAStrength(float
    strength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html

    Parameters
    ----------

    strength : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setTemporalAAStrength(float strength)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment21setTemporalAAStrengthEf',
        strength,
    )

  @overload(QQuick3DEnvironmentBackgroundTypes)
  def setBackgroundMode(
      self,
      backgroundMode: QQuick3DEnvironmentBackgroundTypes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setBackgroundMode(QQuick3DSceneEnvironment::
    QQuick3DEnvironmentBackgroundTypes backgroundMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setBackgroundMode

    Parameters
    ----------

    backgroundMode : QQuick3DEnvironmentBackgroundTypes
      Passed on as its number.
    """
    #  void QQuick3DSceneEnvironment::setBackgroundMode(
    #      QQuick3DSceneEnvironment::QQuick3DEnvironmentBackgroundTypes
    #      backgroundMode)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17setBackgroundModeENS_34QQuick'
        '3DEnvironmentBackgroundTypesE',
        backgroundMode.value,
    )

  @overload(QColor)
  def setClearColor(self, clearColor: QColor) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setClearColor(const QColor
    &clearColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setClearColor

    Parameters
    ----------

    clearColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuick3DSceneEnvironment::setClearColor(const QColor &clearColor)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13setClearColorERK6QColor',
        self._valueOf(clearColor),
    )

  @overload(float)
  def setAoStrength(self, aoStrength: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoStrength(float
    aoStrength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoStrength

    Parameters
    ----------

    aoStrength : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoStrength(float aoStrength)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13setAoStrengthEf', aoStrength,
    )

  @overload(float)
  def setAoDistance(self, aoDistance: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoDistance(float
    aoDistance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoDistance

    Parameters
    ----------

    aoDistance : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoDistance(float aoDistance)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13setAoDistanceEf', aoDistance,
    )

  @overload(float)
  def setAoSoftness(self, aoSoftness: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoSoftness(float
    aoSoftness)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoSoftness

    Parameters
    ----------

    aoSoftness : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoSoftness(float aoSoftness)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13setAoSoftnessEf', aoSoftness,
    )

  @overload(bool)
  def setAoDither(self, aoDither: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoDither(bool aoDither)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoDither

    Parameters
    ----------

    aoDither : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoDither(bool aoDither)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment11setAoDitherEb', aoDither,
    )

  @overload(int)
  def setAoSampleRate(self, aoSampleRate: int) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoSampleRate(int
    aoSampleRate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoSampleRate

    Parameters
    ----------

    aoSampleRate : int
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoSampleRate(int aoSampleRate)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment15setAoSampleRateEi',
        aoSampleRate,
    )

  @overload(float)
  def setAoBias(self, aoBias: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setAoBias(float aoBias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setAoBias

    Parameters
    ----------

    aoBias : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setAoBias(float aoBias)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment9setAoBiasEf', aoBias,
    )

  @overload(QQuick3DTexture)
  @overload(NoneType)
  def setLightProbe(self, lightProbe: Optional[QQuick3DTexture]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setLightProbe(QQuick3DTexture
    *lightProbe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setLightProbe

    Parameters
    ----------

    lightProbe : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setLightProbe(QQuick3DTexture
    #      *lightProbe)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13setLightProbeEP15QQuick3DText'
        'ure',
        self._addressOf(lightProbe),
    )

  @overload(QQuick3DSkyMaterial)
  @overload(NoneType)
  def setSkyMaterial(
      self,
      skyMaterial: Optional[QQuick3DSkyMaterial],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setSkyMaterial(QQuick3DSkyMaterial
    *skyMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setSkyMaterial

    Parameters
    ----------

    skyMaterial : Optional[QQuick3DSkyMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setSkyMaterial(QQuick3DSkyMaterial
    #      *skyMaterial)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment14setSkyMaterialEP19QQuick3DSky'
        'Material',
        self._addressOf(skyMaterial),
    )

  @overload(float)
  def setProbeExposure(self, probeExposure: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setProbeExposure(float
    probeExposure)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setProbeExposure

    Parameters
    ----------

    probeExposure : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setProbeExposure(float probeExposure)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment16setProbeExposureEf',
        probeExposure,
    )

  @overload(float)
  def setProbeHorizon(self, probeHorizon: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setProbeHorizon(float
    probeHorizon)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setProbeHorizon

    Parameters
    ----------

    probeHorizon : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setProbeHorizon(float probeHorizon)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment15setProbeHorizonEf',
        probeHorizon,
    )

  @overload(QVector3D)
  def setProbeOrientation(self, orientation: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setProbeOrientation(const
    QVector3D &orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setProbeOrientation

    Parameters
    ----------

    orientation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DSceneEnvironment::setProbeOrientation(const QVector3D
    #      &orientation)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19setProbeOrientationERK9QVecto'
        'r3D',
        self._valueOf(orientation),
    )

  @overload(bool)
  def setDepthTestEnabled(self, depthTestEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setDepthTestEnabled(bool
    depthTestEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setDepthTestEnabled

    Parameters
    ----------

    depthTestEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setDepthTestEnabled(bool
    #      depthTestEnabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19setDepthTestEnabledEb',
        depthTestEnabled,
    )

  @overload(bool)
  def setDepthPrePassEnabled(self, depthPrePassEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setDepthPrePassEnabled(bool
    depthPrePassEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html

    Parameters
    ----------

    depthPrePassEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setDepthPrePassEnabled(bool
    #      depthPrePassEnabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment22setDepthPrePassEnabledEb',
        depthPrePassEnabled,
    )

  @overload(QQuick3DEnvironmentTonemapModes)
  def setTonemapMode(
      self,
      tonemapMode: QQuick3DEnvironmentTonemapModes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setTonemapMode(QQuick3DSceneEnvironment::
    QQuick3DEnvironmentTonemapModes tonemapMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setTonemapMode

    Parameters
    ----------

    tonemapMode : QQuick3DEnvironmentTonemapModes
      Passed on as its number.
    """
    #  void QQuick3DSceneEnvironment::setTonemapMode(
    #      QQuick3DSceneEnvironment::QQuick3DEnvironmentTonemapModes
    #      tonemapMode)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment14setTonemapModeENS_31QQuick3DE'
        'nvironmentTonemapModesE',
        tonemapMode.value,
    )

  @overload(float)
  def setSkyboxBlurAmount(self, newSkyboxBlurAmount: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setSkyboxBlurAmount(float
    newSkyboxBlurAmount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setSkyboxBlurAmount

    Parameters
    ----------

    newSkyboxBlurAmount : float
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setSkyboxBlurAmount(float
    #      newSkyboxBlurAmount)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19setSkyboxBlurAmountEf',
        newSkyboxBlurAmount,
    )

  @overload(bool)
  def setSpecularAAEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setSpecularAAEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setSpecularAAEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneEnvironment::setSpecularAAEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment20setSpecularAAEnabledEb',
        enabled,
    )

  @overload(QQuick3DCubeMapTexture)
  @overload(NoneType)
  def setSkyBoxCubeMap(
      self,
      newSkyBoxCubeMap: Optional[QQuick3DCubeMapTexture],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setSkyBoxCubeMap(QQuick3DCubeMapTexture
    *newSkyBoxCubeMap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setSkyBoxCubeMap

    Parameters
    ----------

    newSkyBoxCubeMap : Optional[QQuick3DCubeMapTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setSkyBoxCubeMap(QQuick3DCubeMapTexture
    #      *newSkyBoxCubeMap)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment16setSkyBoxCubeMapEP22QQuick3DC'
        'ubeMapTexture',
        self._addressOf(newSkyBoxCubeMap),
    )

  @overload(QQuick3DLightmapper)
  @overload(NoneType)
  def setLightmapper(
      self,
      lightmapper: Optional[QQuick3DLightmapper],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setLightmapper(QQuick3DLightmapper
    *lightmapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setLightmapper

    Parameters
    ----------

    lightmapper : Optional[QQuick3DLightmapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setLightmapper(QQuick3DLightmapper
    #      *lightmapper)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment14setLightmapperEP19QQuick3DLig'
        'htmapper',
        self._addressOf(lightmapper),
    )

  @overload(QQuick3DDebugSettings)
  @overload(NoneType)
  def setDebugSettings(
      self,
      newDebugSettings: Optional[QQuick3DDebugSettings],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setDebugSettings(QQuick3DDebugSettings
    *newDebugSettings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setDebugSettings

    Parameters
    ----------

    newDebugSettings : Optional[QQuick3DDebugSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setDebugSettings(QQuick3DDebugSettings
    #      *newDebugSettings)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment16setDebugSettingsEP21QQuick3DD'
        'ebugSettings',
        self._addressOf(newDebugSettings),
    )

  @overload(QRect)
  def setScissorRect(self, scissorRect: QRect) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setScissorRect(QRect
    scissorRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setScissorRect

    Parameters
    ----------

    scissorRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QQuick3DSceneEnvironment::setScissorRect(QRect scissorRect)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment14setScissorRectE5QRect',
        self._valueOf(scissorRect),
    )

  @overload(QQuick3DFog)
  @overload(NoneType)
  def setFog(self, fog: Optional[QQuick3DFog]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::setFog(QQuick3DFog *fog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setFog

    Parameters
    ----------

    fog : Optional[QQuick3DFog]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::setFog(QQuick3DFog *fog)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment6setFogEP11QQuick3DFog',
        self._addressOf(fog),
    )

  @overload(QQuick3DEnvironmentOITMethod)
  def setOitMethod(self, mode: QQuick3DEnvironmentOITMethod) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::setOitMethod(QQuick3DSceneEnvironment::
    QQuick3DEnvironmentOITMethod mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#setOitMethod

    Parameters
    ----------

    mode : QQuick3DEnvironmentOITMethod
      Passed on as its number.
    """
    #  void QQuick3DSceneEnvironment::setOitMethod(QQuick3DSceneEnvironment::
    #      QQuick3DEnvironmentOITMethod mode)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment12setOitMethodENS_28QQuick3DEnv'
        'ironmentOITMethodE',
        mode.value,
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DSceneEnvironment::QQuick3DSceneEnvironment(QQuick3DObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DSceneEnvironment::QQuick3DSceneEnvironment(QQuick3DObject
    #      *parent)
    self._noteCreation(QQuick3DSceneEnvironment, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DSceneEnvironmentC1EP14QQuick3DObject',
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

  def antialiasingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::antialiasingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::antialiasingModeChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment23antialiasingModeChangedEv',
    )

  def antialiasingQualityChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::antialiasingQualityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::antialiasingQualityChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment26antialiasingQualityChangedEv',
    )

  def temporalAAModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::temporalAAModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::temporalAAModeChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment21temporalAAModeChangedEv',
    )

  def temporalAAEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::temporalAAEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::temporalAAEnabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment24temporalAAEnabledChangedEv',
    )

  def temporalAAStrengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::temporalAAStrengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::temporalAAStrengthChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment25temporalAAStrengthChangedEv',
    )

  def backgroundModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::backgroundModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::backgroundModeChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment21backgroundModeChangedEv',
    )

  def clearColorChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::clearColorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#clearColorChanged
    """
    #  void QQuick3DSceneEnvironment::clearColorChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17clearColorChangedEv',
    )

  def aoStrengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoStrengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoStrengthChanged
    """
    #  void QQuick3DSceneEnvironment::aoStrengthChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17aoStrengthChangedEv',
    )

  def aoDistanceChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoDistanceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoDistanceChanged
    """
    #  void QQuick3DSceneEnvironment::aoDistanceChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17aoDistanceChangedEv',
    )

  def aoSoftnessChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoSoftnessChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoSoftnessChanged
    """
    #  void QQuick3DSceneEnvironment::aoSoftnessChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17aoSoftnessChangedEv',
    )

  def aoDitherChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoDitherChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoDitherChanged
    """
    #  void QQuick3DSceneEnvironment::aoDitherChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment15aoDitherChangedEv',
    )

  def aoSampleRateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoSampleRateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoSampleRateChanged
    """
    #  void QQuick3DSceneEnvironment::aoSampleRateChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19aoSampleRateChangedEv',
    )

  def aoBiasChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoBiasChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoBiasChanged
    """
    #  void QQuick3DSceneEnvironment::aoBiasChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment13aoBiasChangedEv',
    )

  def aoEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::aoEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#aoEnabledChanged
    """
    #  void QQuick3DSceneEnvironment::aoEnabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment16aoEnabledChangedEv',
    )

  def lightProbeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::lightProbeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#lightProbeChanged
    """
    #  void QQuick3DSceneEnvironment::lightProbeChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment17lightProbeChangedEv',
    )

  def skyMaterialChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::skyMaterialChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#skyMaterialChanged
    """
    #  void QQuick3DSceneEnvironment::skyMaterialChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment18skyMaterialChangedEv',
    )

  def probeExposureChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::probeExposureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#probeExposureChanged
    """
    #  void QQuick3DSceneEnvironment::probeExposureChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment20probeExposureChangedEv',
    )

  def probeHorizonChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::probeHorizonChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#probeHorizonChanged
    """
    #  void QQuick3DSceneEnvironment::probeHorizonChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment19probeHorizonChangedEv',
    )

  def probeOrientationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::probeOrientationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::probeOrientationChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment23probeOrientationChangedEv',
    )

  def depthTestEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::depthTestEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::depthTestEnabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment23depthTestEnabledChangedEv',
    )

  def depthPrePassEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::depthPrePassEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::depthPrePassEnabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment26depthPrePassEnabledChangedEv',
    )

  def tonemapModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::tonemapModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#tonemapModeChanged
    """
    #  void QQuick3DSceneEnvironment::tonemapModeChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment18tonemapModeChangedEv',
    )

  def skyboxBlurAmountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::skyboxBlurAmountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::skyboxBlurAmountChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment23skyboxBlurAmountChangedEv',
    )

  def specularAAEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::specularAAEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html
    """
    #  void QQuick3DSceneEnvironment::specularAAEnabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment24specularAAEnabledChangedEv',
    )

  def lightmapperChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::lightmapperChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#lightmapperChanged
    """
    #  void QQuick3DSceneEnvironment::lightmapperChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment18lightmapperChangedEv',
    )

  def skyBoxCubeMapChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::skyBoxCubeMapChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#skyBoxCubeMapChanged
    """
    #  void QQuick3DSceneEnvironment::skyBoxCubeMapChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment20skyBoxCubeMapChangedEv',
    )

  def debugSettingsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::debugSettingsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#debugSettingsChanged
    """
    #  void QQuick3DSceneEnvironment::debugSettingsChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment20debugSettingsChangedEv',
    )

  def scissorRectChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::scissorRectChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#scissorRectChanged
    """
    #  void QQuick3DSceneEnvironment::scissorRectChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment18scissorRectChangedEv',
    )

  def fogChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::fogChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#fogChanged
    """
    #  void QQuick3DSceneEnvironment::fogChanged()
    self.uglySide.call('ritual_ZN24QQuick3DSceneEnvironment10fogChangedEv')

  def oitMethodChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::oitMethodChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#oitMethodChanged
    """
    #  void QQuick3DSceneEnvironment::oitMethodChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment16oitMethodChangedEv',
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DSceneEnvironment::updateSpatialNode(QSSGRenderGraphObject
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#updateSpatialNode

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
    #      *QQuick3DSceneEnvironment::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    ritual = (
        'ritual_ZN24QQuick3DSceneEnvironment17updateSpatialNodeEP21QSSGRend'
        'erGraphObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuick3DSceneEnvironment17updateSpatialNodeEP21QS'
          'SGRenderGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DSceneEnvironment::itemChange(ItemChange a0,
    const ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DSceneEnvironment::itemChange(ItemChange a0, const
    #      ItemChangeData &a1)
    ritual = (
        'ritual_ZN24QQuick3DSceneEnvironment10itemChangeEN14QQuick3DObject1'
        '0ItemChangeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuick3DSceneEnvironment10itemChangeEN14QQuick3DO'
          'bject10ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  @overload(QQuick3DSceneManager)
  @overload(NoneType)
  def updateSceneManager(
      self,
      manager: Optional[QQuick3DSceneManager],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneEnvironment::updateSceneManager(QQuick3DSceneManager
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsceneenvironment.html#updateSceneManager

    Parameters
    ----------

    manager : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneEnvironment::updateSceneManager(QQuick3DSceneManager
    #      *manager)
    self.uglySide.call(
        'ritual_ZN24QQuick3DSceneEnvironment18updateSceneManagerEP20QQuick3'
        'DSceneManager',
        self._addressOf(manager),
    )

  @staticmethod
  def effects(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DEffect>
    QQuick3DSceneEnvironment::effects()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneEnvironment.effects' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DEffect> "
        "QQuick3DSceneEnvironment::effects()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def setTemporalAAMode(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DSceneEnvironment::setTemporalAAMode(const
    QQuick3DEnvironmentTemporalAAMode &newTemporalAAMode)': names
    'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneEnvironment.setTemporalAAMode' has no cute function "
        "yet. Qt's 'void QQuick3DSceneEnvironment::setTemporalAAMode(const "
        "QQuick3DEnvironmentTemporalAAMode &newTemporalAAMode)': names "
        "'QQuick3DSceneEnvironment::QQuick3DEnvironmentTemporalAAMode', "
        "which has no cute class yet.")
