"""
QSSGRhiShaderPipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiShaderPipeline to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGRenderShaderValue, QSSGRenderTextureCoordOp

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QVariant
  from ..QtGui import QRhiShaderStage, QRhiTexture
  from . import QSSGBufferManager, QSSGRhiContext, QSSGRhiTexture
  from . import QSSGShaderDirectionalLightsUniformData
  from . import QSSGShaderLightsUniformData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhiShaderStage = WAIT['QRhiShaderStage']
  QRhiTexture = WAIT['QRhiTexture']
  QSSGBufferManager = WAIT['QSSGBufferManager']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiTexture = WAIT['QSSGRhiTexture']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiShaderPipeline(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiShaderPipeline: a plain Python object standing
  in front of one C++ QSSGRhiShaderPipeline.

  What exists
  -----------

  Every function of Qt's QSSGRhiShaderPipeline that has a ritual and that
  Python can call so far, 48 names in all: 'context', 'isNull', 'addStage',
  'cbeginStages', 'cendStages', 'vertexStage', 'fragmentStage', 'ub0Size',
  'ub0LightDataOffset', 'ub0DirectionalLightDataOffset', 'setUniformValue',
  'setUniform', 'setUniformArray', 'bindingForTexture', 'bindingForImage',
  'setShaderResources', 'setLightsEnabled', 'isLightingEnabled',
  'ensureCombinedUniformBuffer', 'ensureUniformBuffer',
  'setLightProbeTexture', 'lightProbeTexture', 'setScreenTexture',
  'screenTexture', 'setDepthTexture', 'depthTexture', 'setNormalTexture',
  'normalTexture', 'setSsaoTexture', 'ssaoTexture', 'setLightmapTexture',
  'lightmapTexture', 'setMotionVectorTexture', 'MotionVectorTexture',
  'setShadowMapAtlasTexture', 'shadowMapAtlasTexture',
  'setShadowMapBlueNoiseTexture', 'shadowMapBlueNoiseTexture',
  'setOITImages', 'oitImages', 'resetExtraTextures', 'addExtraTexture',
  'extraTextureCount', 'extraTextureAt', 'lightsUniformData',
  'directionalLightsUniformData', 'instanceBufferLocations',
  'offsetOfUniform'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QSSGRhiShaderPipeline that Python can read are
  attributes, 17 in all: 'm_context', 'm_ub0Size', 'm_ub0NextUBufOffset',
  'm_lightsEnabled', 'm_lightsUniformData', 'm_directionalLightsUniformData',
  'm_shadowMapAtlasTexture', 'm_shadowMapBlueNoiseTexture',
  'm_lightProbeTexture', 'm_lightProbeHorzTile', 'm_lightProbeVertTile',
  'm_screenTexture', 'm_depthTexture', 'm_normalTexture', 'm_ssaoTexture',
  'm_lightmapTexture', 'm_motionVectorTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHash<QSSGRhiInputAssemblerState::InputSemantic,
    QShaderDescription::InOutVariable> &QSSGRhiShaderPipeline::vertexInputs()
    const': gives 'QHash<QSSGRhiInputAssemblerState::InputSemantic,
    QShaderDescription::InOutVariable>', which has no cute class yet.
  - Qt's 'QPair<QSSGRenderTextureCoordOp, QSSGRenderTextureCoordOp>
    QSSGRhiShaderPipeline::lightProbeTiling() const': gives a type Python has
    no way to take yet.
  - Qt's 'QSSGRhiTexture &QSSGRhiShaderPipeline::extraTextureAt(int index)':
    takes in Python what 'const QSSGRhiTexture
    &QSSGRhiShaderPipeline::extraTextureAt(int index) const' takes.

  What has no ritual
  ------------------

  2 of the 54 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRhiShaderPipeline is created at the first use, not by
    'QSSGRhiShaderPipeline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRhiShaderPipeline.
  - Each name of Qt's QSSGRhiShaderPipeline that has no cute function yet,
    'lightProbeTiling', 'vertexInputs', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGRhiShaderPipeline, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StageFlag(CuteFlags):
    """
    The flags enum 'QSSGRhiShaderPipeline::StageFlag' of Qt, with the 1 names
    Qt gives in it. Qt names the type of its combinations
    'QSSGRhiShaderPipeline::StageFlags'.
    """

    UsedWithoutIa = 0x1

  StageFlags = StageFlag

  class UniformFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGRhiShaderPipeline::UniformFlag' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QSSGRhiShaderPipeline::UniformFlags'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Mat3 = 0x1

  UniformFlags = UniformFlag

  #  The classes Qt writes inside QSSGRhiShaderPipeline, each a class in here
  #  as in C++.

  class CommonUniformIndices(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiShaderPipeline::CommonUniformIndices: a
    plain Python object standing in front of one C++
    QSSGRhiShaderPipeline::CommonUniformIndices.

    C++ hands a QSSGRhiShaderPipeline::CommonUniformIndices around as a copy,
    so every C++ QSSGRhiShaderPipeline::CommonUniformIndices behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiShaderPipeline::CommonUniformIndices yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGRhiShaderPipeline::CommonUniformIndices that Python can read are
    attributes, 47 in all: 'cameraPositionIdx', 'cameraDirectionIdx',
    'viewProjectionMatrixIdx', 'projectionMatrixIdx',
    'inverseProjectionMatrixIdx', 'viewMatrixIdx', 'modelViewProjectionIdx',
    'normalMatrixIdx', 'modelMatrixIdx', 'lightProbeOrientationIdx',
    'lightProbePropertiesIdx', 'material_emissiveColorIdx',
    'material_baseColorIdx', 'material_specularIdx', 'cameraPropertiesIdx',
    'light_ambient_totalIdx', 'material_propertiesIdx',
    'material_properties2Idx', 'material_properties3Idx',
    'material_properties4Idx', 'material_properties5Idx',
    'material_attenuationIdx', 'thicknessFactorIdx',
    'clearcoatNormalStrengthIdx', 'clearcoatFresnelPowerIdx',
    'rhiPropertiesIdx', 'displaceAmountIdx', 'boneTransformsIdx',
    'boneNormalTransformsIdx', 'shadowDepthAdjustIdx', 'pointSizeIdx',
    'morphWeightsIdx', 'reflectionProbeCubeMapCenter',
    'reflectionProbeBoxMax', 'reflectionProbeBoxMin',
    'reflectionProbeCorrection', 'specularAAIdx', 'fogColorIdx',
    'fogSunColorIdx', 'fogDepthPropertiesIdx', 'fogHeightPropertiesIdx',
    'fogTransmitPropertiesIdx', 'lightAndShadowCountsIdx', 'abufImageWidth',
    'listNodeCount', 'viewSize', 'samples'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGRhiShaderPipeline::CommonUniformIndices::~CommonUniformIndices()':
      the destructor: Python removes its C++
      QSSGRhiShaderPipeline::CommonUniformIndices by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRhiShaderPipeline::CommonUniformIndices is created at the
      first use, not by 'QSSGRhiShaderPipeline::CommonUniformIndices(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiShaderPipeline::CommonUniformIndices back
      gives a copy the ritual made for Python, in a new cute
      QSSGRhiShaderPipeline::CommonUniformIndices.
    """

    #  The classes Qt writes inside
    #  QSSGRhiShaderPipeline::CommonUniformIndices, each a class in here as
    #  in C++.

    class ImageIndices(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices: a plain
      Python object standing in front of one C++
      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices.

      C++ hands a QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices
      around as a copy, so every C++
      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices behind a cute
      one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices yet. It can
      be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices that
      Python can read are attributes, 2 in all: 'imageRotationsUniformIndex',
      'imageOffsetsUniformIndex'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        ~ImageIndices()': the destructor: Python removes its C++
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices by it, and
        has no other use for it.

      What to expect
      --------------

      - The C++ QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices is
        created at the first use, not by
        'QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices back gives
        a copy the ritual made for Python, in a new cute
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices'

      #  Qt's '~QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndicesD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices, each read
      #  and written by rituals of its own. A member that is a value of a
      #  class is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      imageRotationsUniformIndex = Field()
      imageOffsetsUniformIndex = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @imageRotationsUniformIndex.GET
      def _getImageRotationsUniformIndex(self) -> int:
        """
        Reads Qt's data member 'int
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::imageRotationsUniformIndex'.
        """
        #  reads the data member int
        #      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      imageRotationsUniformIndex
        return self.uglySide.call(
            'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12Imag'
            'eIndices26imageRotationsUniformIndex',
        )

      @imageOffsetsUniformIndex.GET
      def _getImageOffsetsUniformIndex(self) -> int:
        """
        Reads Qt's data member 'int
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::imageOffsetsUniformIndex'.
        """
        #  reads the data member int
        #      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      imageOffsetsUniformIndex
        return self.uglySide.call(
            'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12Imag'
            'eIndices24imageOffsetsUniformIndex',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @imageRotationsUniformIndex.SET
      def _setImageRotationsUniformIndex(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::imageRotationsUniformIndex'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('imageRotationsUniformIndex', value, int)
        #  writes the data member int
        #      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      imageRotationsUniformIndex
        self.uglySide.call(
            'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12Imag'
            'eIndices26imageRotationsUniformIndex',
            value,
        )

      @imageOffsetsUniformIndex.SET
      def _setImageOffsetsUniformIndex(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::imageOffsetsUniformIndex'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('imageOffsetsUniformIndex', value, int)
        #  writes the data member int
        #      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      imageOffsetsUniformIndex
        self.uglySide.call(
            'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12Imag'
            'eIndices24imageOffsetsUniformIndex',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> ImageIndices:
        """
        Gives a new QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices
        made by Qt's copy constructor: a C++
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices of its own,
        which Python owns, holding what this one holds.
        """
        return QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices(self)

      def __deepcopy__(self, memo: dict) -> ImageIndices:
        """As '__copy__': C++ copies a QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices whole."""
        return QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        ImageIndices()', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgrhishaderpipeline-commonuniformindices-imageindices.html
        """
        #  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      ImageIndices()
        self._noteCreation(
            QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12Im'
                'ageIndicesC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        ImageIndices(const
        QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgrhishaderpipeline-commonuniformindices-imageindices.html

        Parameters
        ----------

        other : QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices
          Passed on as a value: Qt reads the C++
          QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices, which
          stays Python's own.
        """
        #  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::
        #      ImageIndices(const
        #      QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices
        #      &other)
        self._noteCreation(
            QSSGRhiShaderPipeline.CommonUniformIndices.ImageIndices,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12Im'
                'ageIndicesC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiShaderPipeline::CommonUniformIndices'

    #  Qt's '~QSSGRhiShaderPipeline::CommonUniformIndices()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRhiShaderPipeline::CommonUniformIndices behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiShaderPipeline::CommonUniformIndices,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    cameraPositionIdx = Field()
    cameraDirectionIdx = Field()
    viewProjectionMatrixIdx = Field()
    projectionMatrixIdx = Field()
    inverseProjectionMatrixIdx = Field()
    viewMatrixIdx = Field()
    modelViewProjectionIdx = Field()
    normalMatrixIdx = Field()
    modelMatrixIdx = Field()
    lightProbeOrientationIdx = Field()
    lightProbePropertiesIdx = Field()
    material_emissiveColorIdx = Field()
    material_baseColorIdx = Field()
    material_specularIdx = Field()
    cameraPropertiesIdx = Field()
    light_ambient_totalIdx = Field()
    material_propertiesIdx = Field()
    material_properties2Idx = Field()
    material_properties3Idx = Field()
    material_properties4Idx = Field()
    material_properties5Idx = Field()
    material_attenuationIdx = Field()
    thicknessFactorIdx = Field()
    clearcoatNormalStrengthIdx = Field()
    clearcoatFresnelPowerIdx = Field()
    rhiPropertiesIdx = Field()
    displaceAmountIdx = Field()
    boneTransformsIdx = Field()
    boneNormalTransformsIdx = Field()
    shadowDepthAdjustIdx = Field()
    pointSizeIdx = Field()
    morphWeightsIdx = Field()
    reflectionProbeCubeMapCenter = Field()
    reflectionProbeBoxMax = Field()
    reflectionProbeBoxMin = Field()
    reflectionProbeCorrection = Field()
    specularAAIdx = Field()
    fogColorIdx = Field()
    fogSunColorIdx = Field()
    fogDepthPropertiesIdx = Field()
    fogHeightPropertiesIdx = Field()
    fogTransmitPropertiesIdx = Field()
    lightAndShadowCountsIdx = Field()
    abufImageWidth = Field()
    listNodeCount = Field()
    viewSize = Field()
    samples = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cameraPositionIdx.GET
    def _getCameraPositionIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17camera'
          'PositionIdx',
      )

    @cameraDirectionIdx.GET
    def _getCameraDirectionIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices18camera'
          'DirectionIdx',
      )

    @viewProjectionMatrixIdx.GET
    def _getViewProjectionMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewProjectionMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      viewProjectionMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23viewPr'
          'ojectionMatrixIdx',
      )

    @projectionMatrixIdx.GET
    def _getProjectionMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices19projec'
          'tionMatrixIdx',
      )

    @inverseProjectionMatrixIdx.GET
    def _getInverseProjectionMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::inverseProjectionMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      inverseProjectionMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices26invers'
          'eProjectionMatrixIdx',
      )

    @viewMatrixIdx.GET
    def _getViewMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13viewMa'
          'trixIdx',
      )

    @modelViewProjectionIdx.GET
    def _getModelViewProjectionIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::modelViewProjectionIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      modelViewProjectionIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22modelV'
          'iewProjectionIdx',
      )

    @normalMatrixIdx.GET
    def _getNormalMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices15normal'
          'MatrixIdx',
      )

    @modelMatrixIdx.GET
    def _getModelMatrixIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14modelM'
          'atrixIdx',
      )

    @lightProbeOrientationIdx.GET
    def _getLightProbeOrientationIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbeOrientationIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightProbeOrientationIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24lightP'
          'robeOrientationIdx',
      )

    @lightProbePropertiesIdx.GET
    def _getLightProbePropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbePropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightProbePropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23lightP'
          'robePropertiesIdx',
      )

    @material_emissiveColorIdx.GET
    def _getMaterial_emissiveColorIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_emissiveColorIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_emissiveColorIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices25materi'
          'al_emissiveColorIdx',
      )

    @material_baseColorIdx.GET
    def _getMaterial_baseColorIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_baseColorIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_baseColorIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21materi'
          'al_baseColorIdx',
      )

    @material_specularIdx.GET
    def _getMaterial_specularIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_specularIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_specularIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices20materi'
          'al_specularIdx',
      )

    @cameraPropertiesIdx.GET
    def _getCameraPropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices19camera'
          'PropertiesIdx',
      )

    @light_ambient_totalIdx.GET
    def _getLight_ambient_totalIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::light_ambient_totalIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      light_ambient_totalIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22light_'
          'ambient_totalIdx',
      )

    @material_propertiesIdx.GET
    def _getMaterial_propertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_propertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_propertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22materi'
          'al_propertiesIdx',
      )

    @material_properties2Idx.GET
    def _getMaterial_properties2Idx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties2Idx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties2Idx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties2Idx',
      )

    @material_properties3Idx.GET
    def _getMaterial_properties3Idx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties3Idx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties3Idx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties3Idx',
      )

    @material_properties4Idx.GET
    def _getMaterial_properties4Idx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties4Idx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties4Idx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties4Idx',
      )

    @material_properties5Idx.GET
    def _getMaterial_properties5Idx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties5Idx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties5Idx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties5Idx',
      )

    @material_attenuationIdx.GET
    def _getMaterial_attenuationIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_attenuationIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_attenuationIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_attenuationIdx',
      )

    @thicknessFactorIdx.GET
    def _getThicknessFactorIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices18thickn'
          'essFactorIdx',
      )

    @clearcoatNormalStrengthIdx.GET
    def _getClearcoatNormalStrengthIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatNormalStrengthIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      clearcoatNormalStrengthIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices26clearc'
          'oatNormalStrengthIdx',
      )

    @clearcoatFresnelPowerIdx.GET
    def _getClearcoatFresnelPowerIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatFresnelPowerIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      clearcoatFresnelPowerIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24clearc'
          'oatFresnelPowerIdx',
      )

    @rhiPropertiesIdx.GET
    def _getRhiPropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices16rhiPro'
          'pertiesIdx',
      )

    @displaceAmountIdx.GET
    def _getDisplaceAmountIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17displa'
          'ceAmountIdx',
      )

    @boneTransformsIdx.GET
    def _getBoneTransformsIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices17boneTr'
          'ansformsIdx',
      )

    @boneNormalTransformsIdx.GET
    def _getBoneNormalTransformsIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::boneNormalTransformsIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      boneNormalTransformsIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23boneNo'
          'rmalTransformsIdx',
      )

    @shadowDepthAdjustIdx.GET
    def _getShadowDepthAdjustIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::shadowDepthAdjustIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      shadowDepthAdjustIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices20shadow'
          'DepthAdjustIdx',
      )

    @pointSizeIdx.GET
    def _getPointSizeIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12pointS'
          'izeIdx',
      )

    @morphWeightsIdx.GET
    def _getMorphWeightsIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices15morphW'
          'eightsIdx',
      )

    @reflectionProbeCubeMapCenter.GET
    def _getReflectionProbeCubeMapCenter(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCubeMapCenter'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeCubeMapCenter
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices28reflec'
          'tionProbeCubeMapCenter',
      )

    @reflectionProbeBoxMax.GET
    def _getReflectionProbeBoxMax(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMax'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeBoxMax
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21reflec'
          'tionProbeBoxMax',
      )

    @reflectionProbeBoxMin.GET
    def _getReflectionProbeBoxMin(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMin'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeBoxMin
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21reflec'
          'tionProbeBoxMin',
      )

    @reflectionProbeCorrection.GET
    def _getReflectionProbeCorrection(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCorrection'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeCorrection
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices25reflec'
          'tionProbeCorrection',
      )

    @specularAAIdx.GET
    def _getSpecularAAIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13specul'
          'arAAIdx',
      )

    @fogColorIdx.GET
    def _getFogColorIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices11fogCol'
          'orIdx',
      )

    @fogSunColorIdx.GET
    def _getFogSunColorIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14fogSun'
          'ColorIdx',
      )

    @fogDepthPropertiesIdx.GET
    def _getFogDepthPropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogDepthPropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogDepthPropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices21fogDep'
          'thPropertiesIdx',
      )

    @fogHeightPropertiesIdx.GET
    def _getFogHeightPropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogHeightPropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogHeightPropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices22fogHei'
          'ghtPropertiesIdx',
      )

    @fogTransmitPropertiesIdx.GET
    def _getFogTransmitPropertiesIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogTransmitPropertiesIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogTransmitPropertiesIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices24fogTra'
          'nsmitPropertiesIdx',
      )

    @lightAndShadowCountsIdx.GET
    def _getLightAndShadowCountsIdx(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightAndShadowCountsIdx'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightAndShadowCountsIdx
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices23lightA'
          'ndShadowCountsIdx',
      )

    @abufImageWidth.GET
    def _getAbufImageWidth(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices14abufIm'
          'ageWidth',
      )

    @listNodeCount.GET
    def _getListNodeCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices13listNo'
          'deCount',
      )

    @viewSize.GET
    def _getViewSize(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices8viewSiz'
          'e',
      )

    @samples.GET
    def _getSamples(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::samples'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::samples
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices7samples',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cameraPositionIdx.SET
    def _setCameraPositionIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cameraPositionIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPositionIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17camera'
          'PositionIdx',
          value,
      )

    @cameraDirectionIdx.SET
    def _setCameraDirectionIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cameraDirectionIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraDirectionIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices18camera'
          'DirectionIdx',
          value,
      )

    @viewProjectionMatrixIdx.SET
    def _setViewProjectionMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewProjectionMatrixIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewProjectionMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      viewProjectionMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23viewPr'
          'ojectionMatrixIdx',
          value,
      )

    @projectionMatrixIdx.SET
    def _setProjectionMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('projectionMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::projectionMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices19projec'
          'tionMatrixIdx',
          value,
      )

    @inverseProjectionMatrixIdx.SET
    def _setInverseProjectionMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::inverseProjectionMatrixIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inverseProjectionMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      inverseProjectionMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices26invers'
          'eProjectionMatrixIdx',
          value,
      )

    @viewMatrixIdx.SET
    def _setViewMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::viewMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13viewMa'
          'trixIdx',
          value,
      )

    @modelViewProjectionIdx.SET
    def _setModelViewProjectionIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::modelViewProjectionIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('modelViewProjectionIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      modelViewProjectionIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22modelV'
          'iewProjectionIdx',
          value,
      )

    @normalMatrixIdx.SET
    def _setNormalMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('normalMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::normalMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices15normal'
          'MatrixIdx',
          value,
      )

    @modelMatrixIdx.SET
    def _setModelMatrixIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('modelMatrixIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::modelMatrixIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14modelM'
          'atrixIdx',
          value,
      )

    @lightProbeOrientationIdx.SET
    def _setLightProbeOrientationIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbeOrientationIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lightProbeOrientationIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightProbeOrientationIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24lightP'
          'robeOrientationIdx',
          value,
      )

    @lightProbePropertiesIdx.SET
    def _setLightProbePropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightProbePropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lightProbePropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightProbePropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23lightP'
          'robePropertiesIdx',
          value,
      )

    @material_emissiveColorIdx.SET
    def _setMaterial_emissiveColorIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_emissiveColorIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_emissiveColorIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_emissiveColorIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices25materi'
          'al_emissiveColorIdx',
          value,
      )

    @material_baseColorIdx.SET
    def _setMaterial_baseColorIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_baseColorIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_baseColorIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_baseColorIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21materi'
          'al_baseColorIdx',
          value,
      )

    @material_specularIdx.SET
    def _setMaterial_specularIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_specularIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_specularIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_specularIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices20materi'
          'al_specularIdx',
          value,
      )

    @cameraPropertiesIdx.SET
    def _setCameraPropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cameraPropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::cameraPropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices19camera'
          'PropertiesIdx',
          value,
      )

    @light_ambient_totalIdx.SET
    def _setLight_ambient_totalIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::light_ambient_totalIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('light_ambient_totalIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      light_ambient_totalIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22light_'
          'ambient_totalIdx',
          value,
      )

    @material_propertiesIdx.SET
    def _setMaterial_propertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_propertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_propertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_propertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22materi'
          'al_propertiesIdx',
          value,
      )

    @material_properties2Idx.SET
    def _setMaterial_properties2Idx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties2Idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_properties2Idx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties2Idx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties2Idx',
          value,
      )

    @material_properties3Idx.SET
    def _setMaterial_properties3Idx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties3Idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_properties3Idx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties3Idx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties3Idx',
          value,
      )

    @material_properties4Idx.SET
    def _setMaterial_properties4Idx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties4Idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_properties4Idx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties4Idx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties4Idx',
          value,
      )

    @material_properties5Idx.SET
    def _setMaterial_properties5Idx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_properties5Idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_properties5Idx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_properties5Idx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_properties5Idx',
          value,
      )

    @material_attenuationIdx.SET
    def _setMaterial_attenuationIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::material_attenuationIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('material_attenuationIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      material_attenuationIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23materi'
          'al_attenuationIdx',
          value,
      )

    @thicknessFactorIdx.SET
    def _setThicknessFactorIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('thicknessFactorIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::thicknessFactorIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices18thickn'
          'essFactorIdx',
          value,
      )

    @clearcoatNormalStrengthIdx.SET
    def _setClearcoatNormalStrengthIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatNormalStrengthIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('clearcoatNormalStrengthIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      clearcoatNormalStrengthIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices26clearc'
          'oatNormalStrengthIdx',
          value,
      )

    @clearcoatFresnelPowerIdx.SET
    def _setClearcoatFresnelPowerIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::clearcoatFresnelPowerIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('clearcoatFresnelPowerIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      clearcoatFresnelPowerIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24clearc'
          'oatFresnelPowerIdx',
          value,
      )

    @rhiPropertiesIdx.SET
    def _setRhiPropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiPropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::rhiPropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices16rhiPro'
          'pertiesIdx',
          value,
      )

    @displaceAmountIdx.SET
    def _setDisplaceAmountIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('displaceAmountIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::displaceAmountIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17displa'
          'ceAmountIdx',
          value,
      )

    @boneTransformsIdx.SET
    def _setBoneTransformsIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('boneTransformsIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::boneTransformsIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices17boneTr'
          'ansformsIdx',
          value,
      )

    @boneNormalTransformsIdx.SET
    def _setBoneNormalTransformsIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::boneNormalTransformsIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('boneNormalTransformsIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      boneNormalTransformsIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23boneNo'
          'rmalTransformsIdx',
          value,
      )

    @shadowDepthAdjustIdx.SET
    def _setShadowDepthAdjustIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::shadowDepthAdjustIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('shadowDepthAdjustIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      shadowDepthAdjustIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices20shadow'
          'DepthAdjustIdx',
          value,
      )

    @pointSizeIdx.SET
    def _setPointSizeIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pointSizeIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::pointSizeIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12pointS'
          'izeIdx',
          value,
      )

    @morphWeightsIdx.SET
    def _setMorphWeightsIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('morphWeightsIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::morphWeightsIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices15morphW'
          'eightsIdx',
          value,
      )

    @reflectionProbeCubeMapCenter.SET
    def _setReflectionProbeCubeMapCenter(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCubeMapCenter'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reflectionProbeCubeMapCenter', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeCubeMapCenter
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices28reflec'
          'tionProbeCubeMapCenter',
          value,
      )

    @reflectionProbeBoxMax.SET
    def _setReflectionProbeBoxMax(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMax'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reflectionProbeBoxMax', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeBoxMax
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21reflec'
          'tionProbeBoxMax',
          value,
      )

    @reflectionProbeBoxMin.SET
    def _setReflectionProbeBoxMin(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeBoxMin'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reflectionProbeBoxMin', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeBoxMin
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21reflec'
          'tionProbeBoxMin',
          value,
      )

    @reflectionProbeCorrection.SET
    def _setReflectionProbeCorrection(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::reflectionProbeCorrection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reflectionProbeCorrection', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      reflectionProbeCorrection
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices25reflec'
          'tionProbeCorrection',
          value,
      )

    @specularAAIdx.SET
    def _setSpecularAAIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('specularAAIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::specularAAIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13specul'
          'arAAIdx',
          value,
      )

    @fogColorIdx.SET
    def _setFogColorIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fogColorIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::fogColorIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices11fogCol'
          'orIdx',
          value,
      )

    @fogSunColorIdx.SET
    def _setFogSunColorIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fogSunColorIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::fogSunColorIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14fogSun'
          'ColorIdx',
          value,
      )

    @fogDepthPropertiesIdx.SET
    def _setFogDepthPropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogDepthPropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fogDepthPropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogDepthPropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices21fogDep'
          'thPropertiesIdx',
          value,
      )

    @fogHeightPropertiesIdx.SET
    def _setFogHeightPropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogHeightPropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fogHeightPropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogHeightPropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices22fogHei'
          'ghtPropertiesIdx',
          value,
      )

    @fogTransmitPropertiesIdx.SET
    def _setFogTransmitPropertiesIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::fogTransmitPropertiesIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fogTransmitPropertiesIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      fogTransmitPropertiesIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices24fogTra'
          'nsmitPropertiesIdx',
          value,
      )

    @lightAndShadowCountsIdx.SET
    def _setLightAndShadowCountsIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::lightAndShadowCountsIdx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lightAndShadowCountsIdx', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::
      #      lightAndShadowCountsIdx
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices23lightA'
          'ndShadowCountsIdx',
          value,
      )

    @abufImageWidth.SET
    def _setAbufImageWidth(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('abufImageWidth', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::abufImageWidth
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices14abufIm'
          'ageWidth',
          value,
      )

    @listNodeCount.SET
    def _setListNodeCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('listNodeCount', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::listNodeCount
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices13listNo'
          'deCount',
          value,
      )

    @viewSize.SET
    def _setViewSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewSize', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::viewSize
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices8viewSiz'
          'e',
          value,
      )

    @samples.SET
    def _setSamples(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::CommonUniformIndices::samples'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('samples', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::CommonUniformIndices::samples
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices7samples',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CommonUniformIndices:
      """
      Gives a new QSSGRhiShaderPipeline::CommonUniformIndices made by Qt's
      copy constructor: a C++ QSSGRhiShaderPipeline::CommonUniformIndices of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGRhiShaderPipeline.CommonUniformIndices(self)

    def __deepcopy__(self, memo: dict) -> CommonUniformIndices:
      """As '__copy__': C++ copies a QSSGRhiShaderPipeline::CommonUniformIndices whole."""
      return QSSGRhiShaderPipeline.CommonUniformIndices(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiShaderPipeline::CommonUniformIndices::CommonUniformIndices()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhishaderpipeline-commonuniformindices.html
      """
      #  QSSGRhiShaderPipeline::CommonUniformIndices::CommonUniformIndices()
      self._noteCreation(
          QSSGRhiShaderPipeline.CommonUniformIndices,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRhiShaderPipeline.CommonUniformIndices,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiShaderPipeline::CommonUniformIndices::CommonUniformIndices(
      const QSSGRhiShaderPipeline::CommonUniformIndices &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhishaderpipeline-commonuniformindices.html

      Parameters
      ----------

      other : QSSGRhiShaderPipeline.CommonUniformIndices
        Passed on as a value: Qt reads the C++
        QSSGRhiShaderPipeline::CommonUniformIndices, which stays Python's
        own.
      """
      #  QSSGRhiShaderPipeline::CommonUniformIndices::
      #      CommonUniformIndices(const
      #      QSSGRhiShaderPipeline::CommonUniformIndices &other)
      self._noteCreation(
          QSSGRhiShaderPipeline.CommonUniformIndices,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndicesC1ERKS'
              '0_',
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

  class InstanceLocations(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiShaderPipeline::InstanceLocations: a plain
    Python object standing in front of one C++
    QSSGRhiShaderPipeline::InstanceLocations.

    C++ hands a QSSGRhiShaderPipeline::InstanceLocations around as a copy, so
    every C++ QSSGRhiShaderPipeline::InstanceLocations behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiShaderPipeline::InstanceLocations yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiShaderPipeline::InstanceLocations that Python can read are
    attributes, 5 in all: 'transform0', 'transform1', 'transform2', 'color',
    'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiShaderPipeline::InstanceLocations::~InstanceLocations()':
      the destructor: Python removes its C++
      QSSGRhiShaderPipeline::InstanceLocations by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRhiShaderPipeline::InstanceLocations is created at the
      first use, not by 'QSSGRhiShaderPipeline::InstanceLocations(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiShaderPipeline::InstanceLocations back gives
      a copy the ritual made for Python, in a new cute
      QSSGRhiShaderPipeline::InstanceLocations.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiShaderPipeline::InstanceLocations'

    #  Qt's '~QSSGRhiShaderPipeline::InstanceLocations()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRhiShaderPipeline::InstanceLocations behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiShaderPipeline::InstanceLocations,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    transform0 = Field()
    transform1 = Field()
    transform2 = Field()
    color = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @transform0.GET
    def _getTransform0(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform0'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform0
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '0',
      )

    @transform1.GET
    def _getTransform1(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform1'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform1
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '1',
      )

    @transform2.GET
    def _getTransform2(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform2'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform2
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '2',
      )

    @color.GET
    def _getColor(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::color'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::color
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline17InstanceLocations5color',
      )

    @data.GET
    def _getData(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::data'.
      """
      #  reads the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::data
      return self.uglySide.call(
          'ritual_get_21QSSGRhiShaderPipeline17InstanceLocations4data',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @transform0.SET
    def _setTransform0(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform0'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transform0', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform0
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '0',
          value,
      )

    @transform1.SET
    def _setTransform1(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform1'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transform1', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform1
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '1',
          value,
      )

    @transform2.SET
    def _setTransform2(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::transform2'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transform2', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::transform2
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline17InstanceLocations10transform'
          '2',
          value,
      )

    @color.SET
    def _setColor(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('color', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::color
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline17InstanceLocations5color',
          value,
      )

    @data.SET
    def _setData(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiShaderPipeline::InstanceLocations::data'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('data', value, int)
      #  writes the data member int
      #      QSSGRhiShaderPipeline::InstanceLocations::data
      self.uglySide.call(
          'ritual_set_21QSSGRhiShaderPipeline17InstanceLocations4data',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InstanceLocations:
      """
      Gives a new QSSGRhiShaderPipeline::InstanceLocations made by Qt's copy
      constructor: a C++ QSSGRhiShaderPipeline::InstanceLocations of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGRhiShaderPipeline.InstanceLocations(self)

    def __deepcopy__(self, memo: dict) -> InstanceLocations:
      """As '__copy__': C++ copies a QSSGRhiShaderPipeline::InstanceLocations whole."""
      return QSSGRhiShaderPipeline.InstanceLocations(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhishaderpipeline-instancelocations.html
      """
      #  QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations()
      self._noteCreation(
          QSSGRhiShaderPipeline.InstanceLocations, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRhiShaderPipeline.InstanceLocations,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations(const
      QSSGRhiShaderPipeline::InstanceLocations &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhishaderpipeline-instancelocations.html

      Parameters
      ----------

      other : QSSGRhiShaderPipeline.InstanceLocations
        Passed on as a value: Qt reads the C++
        QSSGRhiShaderPipeline::InstanceLocations, which stays Python's own.
      """
      #  QSSGRhiShaderPipeline::InstanceLocations::InstanceLocations(const
      #      QSSGRhiShaderPipeline::InstanceLocations &other)
      self._noteCreation(
          QSSGRhiShaderPipeline.InstanceLocations, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGRhiShaderPipeline17InstanceLocationsC1ERKS0_',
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
  __qt_class__ = 'QSSGRhiShaderPipeline'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiShaderPipeline, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_ub0Size = Field()
  m_ub0NextUBufOffset = Field()
  m_lightsEnabled = Field()
  m_lightsUniformData = Field()
  m_directionalLightsUniformData = Field()
  m_shadowMapAtlasTexture = Field()
  m_shadowMapBlueNoiseTexture = Field()
  m_lightProbeTexture = Field()
  m_lightProbeHorzTile = Field()
  m_lightProbeVertTile = Field()
  m_screenTexture = Field()
  m_depthTexture = Field()
  m_normalTexture = Field()
  m_ssaoTexture = Field()
  m_lightmapTexture = Field()
  m_motionVectorTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRhiContext]:
    """
    Reads Qt's data member 'QSSGRhiContext &
    QSSGRhiShaderPipeline::m_context'.
    """
    #  reads the data member QSSGRhiContext &
    #      QSSGRhiShaderPipeline::m_context
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline9m_context',
    )
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  @m_ub0Size.GET
  def _getM_ub0Size(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiShaderPipeline::m_ub0Size'.
    """
    #  reads the data member int QSSGRhiShaderPipeline::m_ub0Size
    return self.uglySide.call('ritual_get_21QSSGRhiShaderPipeline9m_ub0Size')

  @m_ub0NextUBufOffset.GET
  def _getM_ub0NextUBufOffset(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiShaderPipeline::m_ub0NextUBufOffset'.
    """
    #  reads the data member int QSSGRhiShaderPipeline::m_ub0NextUBufOffset
    return self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline19m_ub0NextUBufOffset',
    )

  @m_lightsEnabled.GET
  def _getM_lightsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRhiShaderPipeline::m_lightsEnabled'.
    """
    #  reads the data member bool QSSGRhiShaderPipeline::m_lightsEnabled
    return self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline15m_lightsEnabled',
    )

  @m_lightsUniformData.GET
  def _getM_lightsUniformData(self) -> QSSGShaderLightsUniformData:
    """
    Reads Qt's data member 'QSSGShaderLightsUniformData
    QSSGRhiShaderPipeline::m_lightsUniformData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRhiShaderPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderLightsUniformData
    #      QSSGRhiShaderPipeline::m_lightsUniformData
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline19m_lightsUniformData',
    )
    from . import QSSGShaderLightsUniformData
    return QSSGShaderLightsUniformData._cuteInside(address, self)

  @m_directionalLightsUniformData.GET
  def _getM_directionalLightsUniformData(
      self,
  ) -> QSSGShaderDirectionalLightsUniformData:
    """
    Reads Qt's data member 'QSSGShaderDirectionalLightsUniformData
    QSSGRhiShaderPipeline::m_directionalLightsUniformData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRhiShaderPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderDirectionalLightsUniformData
    #      QSSGRhiShaderPipeline::m_directionalLightsUniformData
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline30m_directionalLightsUniformData',
    )
    from . import QSSGShaderDirectionalLightsUniformData
    return QSSGShaderDirectionalLightsUniformData._cuteInside(address, self)

  @m_shadowMapAtlasTexture.GET
  def _getM_shadowMapAtlasTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_shadowMapAtlasTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_shadowMapAtlasTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline23m_shadowMapAtlasTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_shadowMapBlueNoiseTexture.GET
  def _getM_shadowMapBlueNoiseTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_shadowMapBlueNoiseTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_shadowMapBlueNoiseTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline27m_shadowMapBlueNoiseTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_lightProbeTexture.GET
  def _getM_lightProbeTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_lightProbeTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_lightProbeTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline19m_lightProbeTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_lightProbeHorzTile.GET
  def _getM_lightProbeHorzTile(self) -> QSSGRenderTextureCoordOp:
    """
    Reads Qt's data member 'QSSGRenderTextureCoordOp
    QSSGRhiShaderPipeline::m_lightProbeHorzTile'.
    """
    #  reads the data member QSSGRenderTextureCoordOp
    #      QSSGRhiShaderPipeline::m_lightProbeHorzTile
    return QSSGRenderTextureCoordOp(self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline20m_lightProbeHorzTile',
    ))

  @m_lightProbeVertTile.GET
  def _getM_lightProbeVertTile(self) -> QSSGRenderTextureCoordOp:
    """
    Reads Qt's data member 'QSSGRenderTextureCoordOp
    QSSGRhiShaderPipeline::m_lightProbeVertTile'.
    """
    #  reads the data member QSSGRenderTextureCoordOp
    #      QSSGRhiShaderPipeline::m_lightProbeVertTile
    return QSSGRenderTextureCoordOp(self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline20m_lightProbeVertTile',
    ))

  @m_screenTexture.GET
  def _getM_screenTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_screenTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_screenTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline15m_screenTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_depthTexture.GET
  def _getM_depthTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_depthTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_depthTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline14m_depthTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_normalTexture.GET
  def _getM_normalTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_normalTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_normalTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline15m_normalTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_ssaoTexture.GET
  def _getM_ssaoTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_ssaoTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_ssaoTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline13m_ssaoTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_lightmapTexture.GET
  def _getM_lightmapTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_lightmapTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_lightmapTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline17m_lightmapTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_motionVectorTexture.GET
  def _getM_motionVectorTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_motionVectorTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_motionVectorTexture
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiShaderPipeline21m_motionVectorTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def context(self) -> Optional[QSSGRhiContext]:
    """
    Calls Qt's 'QSSGRhiContext &QSSGRhiShaderPipeline::context() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#context

    Returns
    -------

    Optional[QSSGRhiContext]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiContext &QSSGRhiShaderPipeline::context() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline7contextEv',
    )
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QSSGRhiShaderPipeline::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#isNull
    """
    #  bool QSSGRhiShaderPipeline::isNull() const
    return self.uglySide.call('ritual_ZNK21QSSGRhiShaderPipeline6isNullEv')

  def cbeginStages(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage *QSSGRhiShaderPipeline::cbeginStages()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#cbeginStages

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QSSGRhiShaderPipeline::cbeginStages() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline12cbeginStagesEv',
    )
    from ..QtGui import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def cendStages(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage *QSSGRhiShaderPipeline::cendStages()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#cendStages

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QSSGRhiShaderPipeline::cendStages() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline10cendStagesEv',
    )
    from ..QtGui import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def vertexStage(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage *QSSGRhiShaderPipeline::vertexStage()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#vertexStage

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QSSGRhiShaderPipeline::vertexStage() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline11vertexStageEv',
    )
    from ..QtGui import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def fragmentStage(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage *QSSGRhiShaderPipeline::fragmentStage()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#fragmentStage

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QSSGRhiShaderPipeline::fragmentStage() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline13fragmentStageEv',
    )
    from ..QtGui import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def ub0Size(self) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::ub0Size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#ub0Size
    """
    #  int QSSGRhiShaderPipeline::ub0Size() const
    return self.uglySide.call('ritual_ZNK21QSSGRhiShaderPipeline7ub0SizeEv')

  def ub0LightDataOffset(self) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::ub0LightDataOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#ub0LightDataOffset
    """
    #  int QSSGRhiShaderPipeline::ub0LightDataOffset() const
    return self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline18ub0LightDataOffsetEv',
    )

  def ub0DirectionalLightDataOffset(self) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::ub0DirectionalLightDataOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html
    """
    #  int QSSGRhiShaderPipeline::ub0DirectionalLightDataOffset() const
    return self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline29ub0DirectionalLightDataOffsetEv',
    )

  def isLightingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRhiShaderPipeline::isLightingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#isLightingEnabled
    """
    #  bool QSSGRhiShaderPipeline::isLightingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline17isLightingEnabledEv',
    )

  def lightProbeTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::lightProbeTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#lightProbeTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::lightProbeTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline17lightProbeTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def screenTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::screenTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#screenTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::screenTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline13screenTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def depthTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::depthTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#depthTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::depthTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline12depthTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def normalTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::normalTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#normalTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::normalTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline13normalTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def ssaoTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::ssaoTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#ssaoTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::ssaoTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline11ssaoTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def lightmapTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::lightmapTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#lightmapTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::lightmapTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline15lightmapTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def MotionVectorTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::MotionVectorTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#MotionVectorTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::MotionVectorTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline19MotionVectorTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def shadowMapAtlasTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiShaderPipeline::shadowMapAtlasTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#shadowMapAtlasTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::shadowMapAtlasTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline21shadowMapAtlasTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def shadowMapBlueNoiseTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QSSGRhiShaderPipeline::shadowMapBlueNoiseTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiShaderPipeline::shadowMapBlueNoiseTexture() const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline25shadowMapBlueNoiseTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def extraTextureCount(self) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::extraTextureCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#extraTextureCount
    """
    #  int QSSGRhiShaderPipeline::extraTextureCount() const
    return self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline17extraTextureCountEv',
    )

  @overload(int)
  def extraTextureAt(self, index: int) -> QSSGRhiTexture:
    """
    Calls Qt's 'const QSSGRhiTexture
    &QSSGRhiShaderPipeline::extraTextureAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#extraTextureAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QSSGRhiTexture
      A new cute QSSGRhiTexture around the copy Qt gave back. Python owns it.
    """
    #  const QSSGRhiTexture &QSSGRhiShaderPipeline::extraTextureAt(int index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline14extraTextureAtEi', index,
    )
    from . import QSSGRhiTexture
    return QSSGRhiTexture._cuteOwning(address)

  def instanceBufferLocations(self) -> InstanceLocations:
    """
    Calls Qt's 'InstanceLocations
    QSSGRhiShaderPipeline::instanceBufferLocations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#instanceBufferLocations

    Returns
    -------

    InstanceLocations
      A new cute QSSGRhiShaderPipeline::InstanceLocations around the copy Qt
      gave back. Python owns it.
    """
    #  InstanceLocations QSSGRhiShaderPipeline::instanceBufferLocations()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGRhiShaderPipeline23instanceBufferLocationsEv',
    )
    return QSSGRhiShaderPipeline.InstanceLocations._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ub0Size.SET
  def _setM_ub0Size(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiShaderPipeline::m_ub0Size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ub0Size', value, int)
    #  writes the data member int QSSGRhiShaderPipeline::m_ub0Size
    self.uglySide.call('ritual_set_21QSSGRhiShaderPipeline9m_ub0Size', value)

  @m_ub0NextUBufOffset.SET
  def _setM_ub0NextUBufOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiShaderPipeline::m_ub0NextUBufOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ub0NextUBufOffset', value, int)
    #  writes the data member int QSSGRhiShaderPipeline::m_ub0NextUBufOffset
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline19m_ub0NextUBufOffset', value,
    )

  @m_lightsEnabled.SET
  def _setM_lightsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRhiShaderPipeline::m_lightsEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lightsEnabled', value, bool)
    #  writes the data member bool QSSGRhiShaderPipeline::m_lightsEnabled
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline15m_lightsEnabled', value,
    )

  @m_lightsUniformData.SET
  def _setM_lightsUniformData(
      self,
      value: QSSGShaderLightsUniformData,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderLightsUniformData
    QSSGRhiShaderPipeline::m_lightsUniformData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGShaderLightsUniformData
    if not isinstance(value, QSSGShaderLightsUniformData):
      raise TypeException(
          'm_lightsUniformData', value, QSSGShaderLightsUniformData)
    #  writes the data member QSSGShaderLightsUniformData
    #      QSSGRhiShaderPipeline::m_lightsUniformData
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline19m_lightsUniformData',
        self._valueOf(value),
    )

  @m_directionalLightsUniformData.SET
  def _setM_directionalLightsUniformData(
      self,
      value: QSSGShaderDirectionalLightsUniformData,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderDirectionalLightsUniformData
    QSSGRhiShaderPipeline::m_directionalLightsUniformData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderDirectionalLightsUniformData
    if not isinstance(value, QSSGShaderDirectionalLightsUniformData):
      raise TypeException(
          'm_directionalLightsUniformData', value, QSSGShaderDirectionalLightsUniformData)
    #  writes the data member QSSGShaderDirectionalLightsUniformData
    #      QSSGRhiShaderPipeline::m_directionalLightsUniformData
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline30m_directionalLightsUniformData',
        self._valueOf(value),
    )

  @m_shadowMapAtlasTexture.SET
  def _setM_shadowMapAtlasTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_shadowMapAtlasTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_shadowMapAtlasTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_shadowMapAtlasTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline23m_shadowMapAtlasTexture',
        self._addressOf(value),
    )

  @m_shadowMapBlueNoiseTexture.SET
  def _setM_shadowMapBlueNoiseTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_shadowMapBlueNoiseTexture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_shadowMapBlueNoiseTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_shadowMapBlueNoiseTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline27m_shadowMapBlueNoiseTexture',
        self._addressOf(value),
    )

  @m_lightProbeTexture.SET
  def _setM_lightProbeTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_lightProbeTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_lightProbeTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_lightProbeTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline19m_lightProbeTexture',
        self._addressOf(value),
    )

  @m_lightProbeHorzTile.SET
  def _setM_lightProbeHorzTile(
      self,
      value: QSSGRenderTextureCoordOp,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureCoordOp
    QSSGRhiShaderPipeline::m_lightProbeHorzTile'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureCoordOp):
      raise TypeException(
          'm_lightProbeHorzTile', value, QSSGRenderTextureCoordOp)
    #  writes the data member QSSGRenderTextureCoordOp
    #      QSSGRhiShaderPipeline::m_lightProbeHorzTile
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline20m_lightProbeHorzTile',
        value.value,
    )

  @m_lightProbeVertTile.SET
  def _setM_lightProbeVertTile(
      self,
      value: QSSGRenderTextureCoordOp,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureCoordOp
    QSSGRhiShaderPipeline::m_lightProbeVertTile'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureCoordOp):
      raise TypeException(
          'm_lightProbeVertTile', value, QSSGRenderTextureCoordOp)
    #  writes the data member QSSGRenderTextureCoordOp
    #      QSSGRhiShaderPipeline::m_lightProbeVertTile
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline20m_lightProbeVertTile',
        value.value,
    )

  @m_screenTexture.SET
  def _setM_screenTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_screenTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_screenTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_screenTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline15m_screenTexture',
        self._addressOf(value),
    )

  @m_depthTexture.SET
  def _setM_depthTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_depthTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_depthTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_depthTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline14m_depthTexture',
        self._addressOf(value),
    )

  @m_normalTexture.SET
  def _setM_normalTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_normalTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_normalTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_normalTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline15m_normalTexture',
        self._addressOf(value),
    )

  @m_ssaoTexture.SET
  def _setM_ssaoTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_ssaoTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_ssaoTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_ssaoTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline13m_ssaoTexture',
        self._addressOf(value),
    )

  @m_lightmapTexture.SET
  def _setM_lightmapTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_lightmapTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_lightmapTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_lightmapTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline17m_lightmapTexture',
        self._addressOf(value),
    )

  @m_motionVectorTexture.SET
  def _setM_motionVectorTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiShaderPipeline::m_motionVectorTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_motionVectorTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiShaderPipeline::m_motionVectorTexture
    self.uglySide.call(
        'ritual_set_21QSSGRhiShaderPipeline21m_motionVectorTexture',
        self._addressOf(value),
    )

  @overload(object, str, QVariant, QSSGRenderShaderValue.Type)
  @overload(object, NoneType, QVariant, QSSGRenderShaderValue.Type)
  def setUniformValue(
      self,
      ubufData: object,
      name: Optional[str],
      value: QVariant,
      type: QSSGRenderShaderValue.Type,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setUniformValue(char *ubufData,
    const char *name, const QVariant &value, QSSGRenderShaderValue::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setUniformValue

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QSSGRenderShaderValue.Type
      Passed on as its number.
    """
    #  void QSSGRhiShaderPipeline::setUniformValue(char *ubufData, const char
    #      *name, const QVariant &value, QSSGRenderShaderValue::Type type)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15setUniformValueEPcPKcRK8QVariant'
        'N21QSSGRenderShaderValue4TypeE',
        ubufData[0], self._bytesOf(name), self._valueOf(value), type.value,
    )

  @overload(object, str, object, int)
  @overload(object, NoneType, object, int)
  @overload(object, str, object, int, UniformFlags)
  @overload(object, NoneType, object, int, UniformFlags)
  def setUniform(
      self,
      ubufData: object,
      name: Optional[str],
      data: object,
      size: int,
      flags: UniformFlags = UniformFlags(),
  ) -> int:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setUniform(char *ubufData, const
    char *name, const void *data, size_t size, int *storeIndex, UniformFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setUniform

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    size : int
      Passed on as it is.

    flags : UniformFlags
      Passed on as its number. May be left out, as in Qt: it is then
      UniformFlags().

    Returns
    -------

    int
      What Qt left in 'storeIndex', in that order.
    """
    #  void QSSGRhiShaderPipeline::setUniform(char *ubufData, const char
    #      *name, const void *data, size_t size, int *storeIndex,
    #      UniformFlags flags)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    data = self._memoryOf(data, None, False)
    storeIndex = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline10setUniformEPcPKcPKvmPi6QFlagsINS'
        '_11UniformFlagEE',
        ubufData[0], self._bytesOf(name), data[0], size,
        ctypes.addressof(storeIndex), flags.value,
    )
    return storeIndex.value

  @overload(object, str, object, int, QSSGRenderShaderValue.Type)
  @overload(object, NoneType, object, int, QSSGRenderShaderValue.Type)
  def setUniformArray(
      self,
      ubufData: object,
      name: Optional[str],
      data: object,
      itemCount: int,
      type: QSSGRenderShaderValue.Type,
  ) -> int:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setUniformArray(char *ubufData,
    const char *name, const void *data, size_t itemCount,
    QSSGRenderShaderValue::Type type, int *storeIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setUniformArray

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    itemCount : int
      Passed on as it is.

    type : QSSGRenderShaderValue.Type
      Passed on as its number.

    Returns
    -------

    int
      What Qt left in 'storeIndex', in that order.
    """
    #  void QSSGRhiShaderPipeline::setUniformArray(char *ubufData, const char
    #      *name, const void *data, size_t itemCount,
    #      QSSGRenderShaderValue::Type type, int *storeIndex)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    data = self._memoryOf(data, None, False)
    storeIndex = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15setUniformArrayEPcPKcPKvmN21QSSG'
        'RenderShaderValue4TypeEPi',
        ubufData[0], self._bytesOf(name), data[0], itemCount, type.value,
        ctypes.addressof(storeIndex),
    )
    return storeIndex.value

  @overload(
      object, QSSGBufferManager, QByteArray, QVariant,
      QSSGRenderShaderValue.Type,
  )
  def setShaderResources(
      self,
      ubufData: object,
      theBufferManager: QSSGBufferManager,
      inPropertyName: QByteArray,
      propertyValue: QVariant,
      inPropertyType: QSSGRenderShaderValue.Type,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setShaderResources(char
    *ubufData, QSSGBufferManager &theBufferManager, const QByteArray
    &inPropertyName, const QVariant &propertyValue,
    QSSGRenderShaderValue::Type inPropertyType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setShaderResources

    Parameters
    ----------

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    theBufferManager : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inPropertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    propertyValue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    inPropertyType : QSSGRenderShaderValue.Type
      Passed on as its number.
    """
    #  void QSSGRhiShaderPipeline::setShaderResources(char *ubufData,
    #      QSSGBufferManager &theBufferManager, const QByteArray
    #      &inPropertyName, const QVariant &propertyValue,
    #      QSSGRenderShaderValue::Type inPropertyType)
    ubufData = self._memoryOf(ubufData, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline18setShaderResourcesEPcR17QSSGBuff'
        'erManagerRK10QByteArrayRK8QVariantN21QSSGRenderShaderValue4TypeE',
        ubufData[0], self._addressOf(theBufferManager),
        self._valueOf(inPropertyName), self._valueOf(propertyValue),
        inPropertyType.value,
    )

  @overload(bool)
  def setLightsEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setLightsEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setLightsEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QSSGRhiShaderPipeline::setLightsEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline16setLightsEnabledEb', enable,
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  @overload(QRhiTexture, QSSGRenderTextureCoordOp)
  @overload(NoneType, QSSGRenderTextureCoordOp)
  @overload(QRhiTexture, QSSGRenderTextureCoordOp, QSSGRenderTextureCoordOp)
  @overload(NoneType, QSSGRenderTextureCoordOp, QSSGRenderTextureCoordOp)
  def setLightProbeTexture(
      self,
      texture: Optional[QRhiTexture],
      hTile: QSSGRenderTextureCoordOp = QSSGRenderTextureCoordOp.ClampToEdge,
      vTile: QSSGRenderTextureCoordOp = QSSGRenderTextureCoordOp.ClampToEdge,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setLightProbeTexture(QRhiTexture
    *texture, QSSGRenderTextureCoordOp hTile, QSSGRenderTextureCoordOp
    vTile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setLightProbeTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    hTile : QSSGRenderTextureCoordOp
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderTextureCoordOp.ClampToEdge.

    vTile : QSSGRenderTextureCoordOp
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderTextureCoordOp.ClampToEdge.
    """
    #  void QSSGRhiShaderPipeline::setLightProbeTexture(QRhiTexture *texture,
    #      QSSGRenderTextureCoordOp hTile, QSSGRenderTextureCoordOp vTile)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline20setLightProbeTextureEP11QRhiText'
        'ure24QSSGRenderTextureCoordOpS2_',
        self._addressOf(texture), hTile.value, vTile.value,
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setScreenTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setScreenTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setScreenTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setScreenTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline16setScreenTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setDepthTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setDepthTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setDepthTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15setDepthTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setNormalTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setNormalTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setNormalTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setNormalTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline16setNormalTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setSsaoTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setSsaoTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setSsaoTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setSsaoTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline14setSsaoTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setLightmapTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setLightmapTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setLightmapTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setLightmapTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline18setLightmapTextureEP11QRhiTextur'
        'e',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setMotionVectorTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QSSGRhiShaderPipeline::setMotionVectorTexture(QRhiTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setMotionVectorTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setMotionVectorTexture(QRhiTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline22setMotionVectorTextureEP11QRhiTe'
        'xture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setShadowMapAtlasTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QSSGRhiShaderPipeline::setShadowMapAtlasTexture(QRhiTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setShadowMapAtlasTexture(QRhiTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline24setShadowMapAtlasTextureEP11QRhi'
        'Texture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setShadowMapBlueNoiseTexture(
      self,
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRhiShaderPipeline::setShadowMapBlueNoiseTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setShadowMapBlueNoiseTexture(QRhiTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline28setShadowMapBlueNoiseTextureEP11'
        'QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture, QRhiTexture, QRhiTexture)
  @overload(QRhiTexture, QRhiTexture, NoneType)
  @overload(QRhiTexture, NoneType, QRhiTexture)
  @overload(QRhiTexture, NoneType, NoneType)
  @overload(NoneType, QRhiTexture, QRhiTexture)
  @overload(NoneType, QRhiTexture, NoneType)
  @overload(NoneType, NoneType, QRhiTexture)
  @overload(NoneType, NoneType, NoneType)
  def setOITImages(
      self,
      accumulator: Optional[QRhiTexture],
      auxiliary: Optional[QRhiTexture],
      counter: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::setOITImages(QRhiTexture
    *accumulator, QRhiTexture *auxiliary, QRhiTexture *counter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#setOITImages

    Parameters
    ----------

    accumulator : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    auxiliary : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    counter : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiShaderPipeline::setOITImages(QRhiTexture *accumulator,
    #      QRhiTexture *auxiliary, QRhiTexture *counter)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline12setOITImagesEP11QRhiTextureS1_S1'
        '_',
        self._addressOf(accumulator), self._addressOf(auxiliary),
        self._addressOf(counter),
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

  @overload(QSSGRhiContext)
  def __init__(self, context: QSSGRhiContext) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiShaderPipeline::QSSGRhiShaderPipeline(QSSGRhiContext &context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#QSSGRhiShaderPipeline

    Parameters
    ----------

    context : QSSGRhiContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRhiShaderPipeline::QSSGRhiShaderPipeline(QSSGRhiContext &context)
    self._noteCreation(QSSGRhiShaderPipeline, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGRhiShaderPipelineC1ER14QSSGRhiContext',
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

  @overload(QRhiShaderStage)
  @overload(QRhiShaderStage, StageFlags)
  def addStage(
      self,
      stage: QRhiShaderStage,
      flags: StageFlags = StageFlags(),
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::addStage(const QRhiShaderStage
    &stage, StageFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#addStage

    Parameters
    ----------

    stage : QRhiShaderStage
      Passed on as a value: Qt reads the C++ QRhiShaderStage, which stays
      Python's own.

    flags : StageFlags
      Passed on as its number. May be left out, as in Qt: it is then
      StageFlags().
    """
    #  void QSSGRhiShaderPipeline::addStage(const QRhiShaderStage &stage,
    #      StageFlags flags)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline8addStageERK15QRhiShaderStage6QFla'
        'gsINS_9StageFlagEE',
        self._valueOf(stage), flags.value,
    )

  @overload(str)
  @overload(NoneType)
  @overload(str, int)
  @overload(NoneType, int)
  def bindingForTexture(self, name: Optional[str], hint: int = -1) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::bindingForTexture(const char
    *name, int hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#bindingForTexture

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    hint : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QSSGRhiShaderPipeline::bindingForTexture(const char *name, int
    #      hint)
    return self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline17bindingForTextureEPKci',
        self._bytesOf(name), hint,
    )

  @overload(str)
  @overload(NoneType)
  def bindingForImage(self, name: Optional[str]) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::bindingForImage(const char
    *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#bindingForImage

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QSSGRhiShaderPipeline::bindingForImage(const char *name)
    return self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15bindingForImageEPKc',
        self._bytesOf(name),
    )

  @overload(object)
  def ensureCombinedUniformBuffer(self, ubuf: object) -> None:
    """
    Calls Qt's 'void
    QSSGRhiShaderPipeline::ensureCombinedUniformBuffer(QRhiBuffer **ubuf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html

    Parameters
    ----------

    ubuf : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSSGRhiShaderPipeline::ensureCombinedUniformBuffer(QRhiBuffer
    #      **ubuf)
    ubuf = self._memoryOf(ubuf, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline27ensureCombinedUniformBufferEPP10'
        'QRhiBuffer',
        ubuf[0],
    )

  @overload(object)
  def ensureUniformBuffer(self, ubuf: object) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::ensureUniformBuffer(QRhiBuffer
    **ubuf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#ensureUniformBuffer

    Parameters
    ----------

    ubuf : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSSGRhiShaderPipeline::ensureUniformBuffer(QRhiBuffer **ubuf)
    ubuf = self._memoryOf(ubuf, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline19ensureUniformBufferEPP10QRhiBuff'
        'er',
        ubuf[0],
    )

  def oitImages(self) -> Optional[int]:
    """
    Calls Qt's 'QRhiTexture **QSSGRhiShaderPipeline::oitImages()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#oitImages

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QRhiTexture **', as a number; None when Qt
      gave back no address.
    """
    #  QRhiTexture **QSSGRhiShaderPipeline::oitImages()
    return self.uglySide.call('ritual_ZN21QSSGRhiShaderPipeline9oitImagesEv')

  def resetExtraTextures(self) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::resetExtraTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#resetExtraTextures
    """
    #  void QSSGRhiShaderPipeline::resetExtraTextures()
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline18resetExtraTexturesEv',
    )

  @overload(QSSGRhiTexture)
  def addExtraTexture(self, t: QSSGRhiTexture) -> None:
    """
    Calls Qt's 'void QSSGRhiShaderPipeline::addExtraTexture(const
    QSSGRhiTexture &t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#addExtraTexture

    Parameters
    ----------

    t : QSSGRhiTexture
      Passed on as a value: Qt reads the C++ QSSGRhiTexture, which stays
      Python's own.
    """
    #  void QSSGRhiShaderPipeline::addExtraTexture(const QSSGRhiTexture &t)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15addExtraTextureERK14QSSGRhiTextu'
        're',
        self._valueOf(t),
    )

  def lightsUniformData(self) -> Optional[QSSGShaderLightsUniformData]:
    """
    Calls Qt's 'QSSGShaderLightsUniformData
    &QSSGRhiShaderPipeline::lightsUniformData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#lightsUniformData

    Returns
    -------

    Optional[QSSGShaderLightsUniformData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGShaderLightsUniformData
    #      &QSSGRhiShaderPipeline::lightsUniformData()
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline17lightsUniformDataEv',
    )
    from . import QSSGShaderLightsUniformData
    return QSSGShaderLightsUniformData._cuteAt(address)

  def directionalLightsUniformData(
      self,
  ) -> Optional[QSSGShaderDirectionalLightsUniformData]:
    """
    Calls Qt's 'QSSGShaderDirectionalLightsUniformData
    &QSSGRhiShaderPipeline::directionalLightsUniformData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html

    Returns
    -------

    Optional[QSSGShaderDirectionalLightsUniformData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGShaderDirectionalLightsUniformData
    #      &QSSGRhiShaderPipeline::directionalLightsUniformData()
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline28directionalLightsUniformDataEv',
    )
    from . import QSSGShaderDirectionalLightsUniformData
    return QSSGShaderDirectionalLightsUniformData._cuteAt(address)

  @overload(QByteArray)
  def offsetOfUniform(self, name: QByteArray) -> int:
    """
    Calls Qt's 'int QSSGRhiShaderPipeline::offsetOfUniform(const QByteArray
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhishaderpipeline.html#offsetOfUniform

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  int QSSGRhiShaderPipeline::offsetOfUniform(const QByteArray &name)
    return self.uglySide.call(
        'ritual_ZN21QSSGRhiShaderPipeline15offsetOfUniformERK10QByteArray',
        self._valueOf(name),
    )

  @staticmethod
  def lightProbeTiling(*__, **_) -> Never:
    """
    Qt's 'QPair<QSSGRenderTextureCoordOp, QSSGRenderTextureCoordOp>
    QSSGRhiShaderPipeline::lightProbeTiling() const': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGRhiShaderPipeline.lightProbeTiling' has no cute function yet. "
        "Qt's 'QPair<QSSGRenderTextureCoordOp, QSSGRenderTextureCoordOp> "
        "QSSGRhiShaderPipeline::lightProbeTiling() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def vertexInputs(*__, **_) -> Never:
    """
    Qt's 'const QHash<QSSGRhiInputAssemblerState::InputSemantic,
    QShaderDescription::InOutVariable> &QSSGRhiShaderPipeline::vertexInputs()
    const': gives 'QHash<QSSGRhiInputAssemblerState::InputSemantic,
    QShaderDescription::InOutVariable>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRhiShaderPipeline.vertexInputs' has no cute function yet. "
        "Qt's 'const QHash<QSSGRhiInputAssemblerState::InputSemantic, "
        "QShaderDescription::InOutVariable> "
        "&QSSGRhiShaderPipeline::vertexInputs() const': gives "
        "'QHash<QSSGRhiInputAssemblerState::InputSemantic, "
        "QShaderDescription::InOutVariable>', which has no cute class yet.")
