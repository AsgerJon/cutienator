"""
QSSGShaderDefaultMaterialKeyProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderDefaultMaterialKeyProperties to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGShaderDefaultMaterialKeyProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderDefaultMaterialKeyProperties: a plain
  Python object standing in front of one C++
  QSSGShaderDefaultMaterialKeyProperties.

  C++ hands a QSSGShaderDefaultMaterialKeyProperties around as a copy, so
  every C++ QSSGShaderDefaultMaterialKeyProperties behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGShaderDefaultMaterialKeyProperties that has a
  ritual and that Python can call so far, 1 name in all: 'init'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGShaderDefaultMaterialKeyProperties that Python can read are attributes,
  38 in all: 'm_hasLighting', 'm_hasPunctualLights', 'm_hasShadows',
  'm_hasIbl', 'm_specularEnabled', 'm_fresnelScaleBiasEnabled',
  'm_clearcoatFresnelScaleBiasEnabled', 'm_fresnelEnabled',
  'm_baseColorSingleChannelEnabled', 'm_specularSingleChannelEnabled',
  'm_emissiveSingleChannelEnabled', 'm_invertOpacityMapValue',
  'm_vertexColorsEnabled', 'm_vertexColorsMaskEnabled', 'm_specularModel',
  'm_diffuseModel', 'm_isDoubleSided', 'm_overridesPosition',
  'm_usesProjectionMatrix', 'm_usesInverseProjectionMatrix',
  'm_usesPointsTopology', 'm_usesVarColor', 'm_alphaMode',
  'm_vertexAttributes', 'm_usesFloatJointIndices', 'm_stringBufferSizeHint',
  'm_usesInstancing', 'm_blendParticles', 'm_clearcoatEnabled',
  'm_transmissionEnabled', 'm_specularAAEnabled', 'm_lightmapEnabled',
  'm_specularGlossyEnabled', 'm_metallicRoughnessEnabled', 'm_fogEnabled',
  'm_usesViewIndex', 'm_oitMSAA', 'm_shadowSoftness'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderDefaultMaterialKeyProperties::
    ~QSSGShaderDefaultMaterialKeyProperties()': the destructor: Python
    removes its C++ QSSGShaderDefaultMaterialKeyProperties by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QSSGShaderDefaultMaterialKeyProperties is created at the first
    use, not by 'QSSGShaderDefaultMaterialKeyProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderDefaultMaterialKeyProperties back gives a
    copy the ritual made for Python, in a new cute
    QSSGShaderDefaultMaterialKeyProperties.
  - Each name of Qt's QSSGShaderDefaultMaterialKeyProperties that has no cute
    function yet, 'visitProperties', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGShaderDefaultMaterialKeyProperties, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class ImageChannelNames(CuteNum):
    """
    The enum 'QSSGShaderDefaultMaterialKeyProperties::ImageChannelNames' of
    Qt, with the 13 names Qt gives in it.
    """

    OpacityChannel = Kee[int](0)
    RoughnessChannel = Kee[int](1)
    MetalnessChannel = Kee[int](2)
    OcclusionChannel = Kee[int](3)
    TranslucencyChannel = Kee[int](4)
    HeightChannel = Kee[int](5)
    ClearcoatChannel = Kee[int](6)
    ClearcoatRoughnessChannel = Kee[int](7)
    TransmissionChannel = Kee[int](8)
    ThicknessChannel = Kee[int](9)
    BaseColorChannel = Kee[int](10)
    SpecularAmountChannel = Kee[int](11)
    EmissiveChannel = Kee[int](12)

  class ImageMapNames(CuteNum):
    """
    The enum 'QSSGShaderDefaultMaterialKeyProperties::ImageMapNames' of Qt,
    with the 20 names Qt gives in it.
    """

    DiffuseMap = Kee[int](0)
    BumpMap = Kee[int](1)
    SpecularMap = Kee[int](2)
    NormalMap = Kee[int](3)
    ClearcoatNormalMap = Kee[int](4)
    OpacityMap = Kee[int](5)
    RoughnessMap = Kee[int](6)
    MetalnessMap = Kee[int](7)
    OcclusionMap = Kee[int](8)
    TranslucencyMap = Kee[int](9)
    HeightMap = Kee[int](10)
    ClearcoatMap = Kee[int](11)
    ClearcoatRoughnessMap = Kee[int](12)
    TransmissionMap = Kee[int](13)
    ThicknessMap = Kee[int](14)
    BaseColorMap = Kee[int](15)
    SpecularAmountMap = Kee[int](16)
    EmissiveMap = Kee[int](17)
    ImageMapCount = Kee[int](18)
    SingleChannelImagesFirst = Kee[int](5)

  #  The classes Qt writes inside QSSGShaderDefaultMaterialKeyProperties,
  #  each a class in here as in C++.

  class InitVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor: a plain Python
    object standing in front of one C++
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor.

    C++ hands a QSSGShaderDefaultMaterialKeyProperties::InitVisitor around as
    a copy, so every C++ QSSGShaderDefaultMaterialKeyProperties::InitVisitor
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderDefaultMaterialKeyProperties::InitVisitor
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGShaderDefaultMaterialKeyProperties::InitVisitor::~InitVisitor()':
      the destructor: Python removes its C++
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor by it, and has no
      other use for it.
    - Qt's 'reads the data member OffsetVisitor
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::offsetVisitor':
      names 'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor', which
      stands beside this class inside
      'QSSGShaderDefaultMaterialKeyProperties' and cannot be named from here.
    - Qt's 'reads the data member StringSizeVisitor
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::
      stringSizeVisitor': names
      'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor', which
      stands beside this class inside
      'QSSGShaderDefaultMaterialKeyProperties' and cannot be named from here.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderDefaultMaterialKeyProperties::InitVisitor is created
      at the first use, not by
      'QSSGShaderDefaultMaterialKeyProperties::InitVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGShaderDefaultMaterialKeyProperties::InitVisitor
      back gives a copy the ritual made for Python, in a new cute
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor.
    - Each name of Qt's QSSGShaderDefaultMaterialKeyProperties::InitVisitor
      that has no cute function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderDefaultMaterialKeyProperties::InitVisitor'

    #  Qt's '~QSSGShaderDefaultMaterialKeyProperties::InitVisitor()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QSSGShaderDefaultMaterialKeyProperties::InitVisitor behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisitorD1Ev')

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

    def __copy__(self) -> InitVisitor:
      """
      Gives a new QSSGShaderDefaultMaterialKeyProperties::InitVisitor made by
      Qt's copy constructor: a C++
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGShaderDefaultMaterialKeyProperties.InitVisitor(self)

    def __deepcopy__(self, memo: dict) -> InitVisitor:
      """As '__copy__': C++ copies a QSSGShaderDefaultMaterialKeyProperties::InitVisitor whole."""
      return QSSGShaderDefaultMaterialKeyProperties.InitVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::InitVisitor::InitVisitor()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-initvisitor.html
      """
      #  QSSGShaderDefaultMaterialKeyProperties::InitVisitor::InitVisitor()
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.InitVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisit'
              'orC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderDefaultMaterialKeyProperties.InitVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::InitVisitor::InitVisitor(const
      QSSGShaderDefaultMaterialKeyProperties::InitVisitor &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-initvisitor.html

      Parameters
      ----------

      other : QSSGShaderDefaultMaterialKeyProperties.InitVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderDefaultMaterialKeyProperties::InitVisitor, which stays
        Python's own.
      """
      #  QSSGShaderDefaultMaterialKeyProperties::InitVisitor::
      #      InitVisitor(const
      #      QSSGShaderDefaultMaterialKeyProperties::InitVisitor &other)
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.InitVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisit'
              'orC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's 'QSSGShaderDefaultMaterialKeyProperties::InitVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderDefaultMaterialKeyProperties.InitVisitor.visit' has "
          "no cute function yet. Qt's "
          "'QSSGShaderDefaultMaterialKeyProperties::InitVisitor::visit': a "
          "template: a pattern and no single function.")

  class OffsetVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor: a plain Python
    object standing in front of one C++
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor.

    C++ hands a QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor around
    as a copy, so every C++
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor
    that Python can read are attributes, 1 in all: 'm_offset'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::~OffsetVisitor(
      )': the destructor: Python removes its C++
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor by it, and has no
      other use for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor is
      created at the first use, not by
      'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor back gives a copy
      the ritual made for Python, in a new cute
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor.
    - Each name of Qt's QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor
      that has no cute function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor'

    #  Qt's '~QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_offset.GET
    def _getM_offset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset'.
      """
      #  reads the data member quint32
      #      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset
      return self.uglySide.call(
          'ritual_get_38QSSGShaderDefaultMaterialKeyProperties13OffsetVisit'
          'or8m_offset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_offset.SET
    def _setM_offset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_offset', value, int)
      #  writes the data member quint32
      #      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset
      self.uglySide.call(
          'ritual_set_38QSSGShaderDefaultMaterialKeyProperties13OffsetVisit'
          'or8m_offset',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OffsetVisitor:
      """
      Gives a new QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor made
      by Qt's copy constructor: a C++
      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor(self)

    def __deepcopy__(self, memo: dict) -> OffsetVisitor:
      """As '__copy__': C++ copies a QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor whole."""
      return QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::OffsetVisitor(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-offsetvisitor.html
      """
      #  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::
      #      OffsetVisitor()
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVis'
              'itorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::OffsetVisitor(
      const QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-offsetvisitor.html

      Parameters
      ----------

      other : QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor, which stays
        Python's own.
      """
      #  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::
      #      OffsetVisitor(const
      #      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor &other)
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVis'
              'itorC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's 'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderDefaultMaterialKeyProperties.OffsetVisitor.visit' has "
          "no cute function yet. Qt's "
          "'QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::visit': "
          "a template: a pattern and no single function.")

  class StringSizeVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor: a plain Python
    object standing in front of one C++
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor.

    C++ hands a QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor
    around as a copy, so every C++
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor that Python can
    read are attributes, 1 in all: 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::
      ~StringSizeVisitor()': the destructor: Python removes its C++
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor by it, and
      has no other use for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor is
      created at the first use, not by
      'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor back gives a
      copy the ritual made for Python, in a new cute
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor.
    - Each name of Qt's
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor that has no
      cute function yet, 'visit', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor'

    #  Qt's '~QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size'.
      """
      #  reads the data member qsizetype
      #      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size
      return self.uglySide.call(
          'ritual_get_38QSSGShaderDefaultMaterialKeyProperties17StringSizeV'
          'isitor4size',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member qsizetype
      #      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size
      self.uglySide.call(
          'ritual_set_38QSSGShaderDefaultMaterialKeyProperties17StringSizeV'
          'isitor4size',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StringSizeVisitor:
      """
      Gives a new QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor
      made by Qt's copy constructor: a C++
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor(self)

    def __deepcopy__(self, memo: dict) -> StringSizeVisitor:
      """As '__copy__': C++ copies a QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor whole."""
      return QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::
      StringSizeVisitor()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-stringsizevisitor.html
      """
      #  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::
      #      StringSizeVisitor()
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSiz'
              'eVisitorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::
      StringSizeVisitor(const
      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties-stringsizevisitor.html

      Parameters
      ----------

      other : QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor
        Passed on as a value: Qt reads the C++
        QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor, which
        stays Python's own.
      """
      #  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::
      #      StringSizeVisitor(const
      #      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor
      #      &other)
      self._noteCreation(
          QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSiz'
              'eVisitorC1ERKS0_',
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

    @staticmethod
    def visit(*__, **_) -> Never:
      """
      Qt's
      'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::visit': a
      template: a pattern and no single function.
      """
      raise NotImplementedError(
          "'QSSGShaderDefaultMaterialKeyProperties.StringSizeVisitor.visit' "
          "has no cute function yet. Qt's "
          "'QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::visit"
          "': a template: a pattern and no single function.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderDefaultMaterialKeyProperties'

  #  Qt's '~QSSGShaderDefaultMaterialKeyProperties()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QSSGShaderDefaultMaterialKeyProperties behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderDefaultMaterialKeyProperties, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_hasLighting = Field()
  m_hasPunctualLights = Field()
  m_hasShadows = Field()
  m_hasIbl = Field()
  m_specularEnabled = Field()
  m_fresnelScaleBiasEnabled = Field()
  m_clearcoatFresnelScaleBiasEnabled = Field()
  m_fresnelEnabled = Field()
  m_baseColorSingleChannelEnabled = Field()
  m_specularSingleChannelEnabled = Field()
  m_emissiveSingleChannelEnabled = Field()
  m_invertOpacityMapValue = Field()
  m_vertexColorsEnabled = Field()
  m_vertexColorsMaskEnabled = Field()
  m_specularModel = Field()
  m_diffuseModel = Field()
  m_isDoubleSided = Field()
  m_overridesPosition = Field()
  m_usesProjectionMatrix = Field()
  m_usesInverseProjectionMatrix = Field()
  m_usesPointsTopology = Field()
  m_usesVarColor = Field()
  m_alphaMode = Field()
  m_vertexAttributes = Field()
  m_usesFloatJointIndices = Field()
  m_stringBufferSizeHint = Field()
  m_usesInstancing = Field()
  m_blendParticles = Field()
  m_clearcoatEnabled = Field()
  m_transmissionEnabled = Field()
  m_specularAAEnabled = Field()
  m_lightmapEnabled = Field()
  m_specularGlossyEnabled = Field()
  m_metallicRoughnessEnabled = Field()
  m_fogEnabled = Field()
  m_usesViewIndex = Field()
  m_oitMSAA = Field()
  m_shadowSoftness = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasLighting.GET
  def _getM_hasLighting(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasLighting' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasLighting
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties13m_hasLighting',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_hasPunctualLights.GET
  def _getM_hasPunctualLights(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_hasPunctual'
        'Lights',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_hasShadows.GET
  def _getM_hasShadows(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasShadows' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasShadows
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties12m_hasShadows',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_hasIbl.GET
  def _getM_hasIbl(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasIbl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasIbl
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties8m_hasIbl',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_specularEnabled.GET
  def _getM_specularEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties17m_specularEna'
        'bled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_fresnelScaleBiasEnabled.GET
  def _getM_fresnelScaleBiasEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties25m_fresnelScal'
        'eBiasEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_clearcoatFresnelScaleBiasEnabled.GET
  def _getM_clearcoatFresnelScaleBiasEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_clearcoatFresnelScaleBiasEnabled'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_clearcoatFresnelScaleBiasEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties34m_clearcoatFr'
        'esnelScaleBiasEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_fresnelEnabled.GET
  def _getM_fresnelEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_fresnelEnab'
        'led',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_baseColorSingleChannelEnabled.GET
  def _getM_baseColorSingleChannelEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_baseColorSingleChannelEnabled'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_baseColorSingleChannelEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties31m_baseColorSi'
        'ngleChannelEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_specularSingleChannelEnabled.GET
  def _getM_specularSingleChannelEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularSingleChannelEnabled'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_specularSingleChannelEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties30m_specularSin'
        'gleChannelEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_emissiveSingleChannelEnabled.GET
  def _getM_emissiveSingleChannelEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_emissiveSingleChannelEnabled'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_emissiveSingleChannelEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties30m_emissiveSin'
        'gleChannelEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_invertOpacityMapValue.GET
  def _getM_invertOpacityMapValue(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_invertOpaci'
        'tyMapValue',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_vertexColorsEnabled.GET
  def _getM_vertexColorsEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties21m_vertexColor'
        'sEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_vertexColorsMaskEnabled.GET
  def _getM_vertexColorsMaskEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties25m_vertexColor'
        'sMaskEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_specularModel.GET
  def _getM_specularModel(self) -> QSSGShaderKeySpecularModel:
    """
    Reads Qt's data member 'QSSGShaderKeySpecularModel
    QSSGShaderDefaultMaterialKeyProperties::m_specularModel' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeySpecularModel
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularModel
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_specularMod'
        'el',
    )
    from . import QSSGShaderKeySpecularModel
    return QSSGShaderKeySpecularModel._cuteInside(address, self)

  @m_diffuseModel.GET
  def _getM_diffuseModel(self) -> QSSGShaderKeyDiffuseModel:
    """
    Reads Qt's data member 'QSSGShaderKeyDiffuseModel
    QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyDiffuseModel
    #      QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties14m_diffuseMode'
        'l',
    )
    from . import QSSGShaderKeyDiffuseModel
    return QSSGShaderKeyDiffuseModel._cuteInside(address, self)

  @m_isDoubleSided.GET
  def _getM_isDoubleSided(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_isDoubleSid'
        'ed',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_overridesPosition.GET
  def _getM_overridesPosition(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_overridesPo'
        'sition',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_usesProjectionMatrix.GET
  def _getM_usesProjectionMatrix(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties22m_usesProject'
        'ionMatrix',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_usesInverseProjectionMatrix.GET
  def _getM_usesInverseProjectionMatrix(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesInverseProjectionMatrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_usesInverseProjectionMatrix
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties29m_usesInverse'
        'ProjectionMatrix',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_usesPointsTopology.GET
  def _getM_usesPointsTopology(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties20m_usesPointsT'
        'opology',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_usesVarColor.GET
  def _getM_usesVarColor(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties14m_usesVarColo'
        'r',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_alphaMode.GET
  def _getM_alphaMode(self) -> QSSGShaderKeyAlphaMode:
    """
    Reads Qt's data member 'QSSGShaderKeyAlphaMode
    QSSGShaderDefaultMaterialKeyProperties::m_alphaMode' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyAlphaMode
    #      QSSGShaderDefaultMaterialKeyProperties::m_alphaMode
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties11m_alphaMode',
    )
    from . import QSSGShaderKeyAlphaMode
    return QSSGShaderKeyAlphaMode._cuteInside(address, self)

  @m_vertexAttributes.GET
  def _getM_vertexAttributes(self) -> QSSGShaderKeyVertexAttribute:
    """
    Reads Qt's data member 'QSSGShaderKeyVertexAttribute
    QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyVertexAttribute
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties18m_vertexAttri'
        'butes',
    )
    from . import QSSGShaderKeyVertexAttribute
    return QSSGShaderKeyVertexAttribute._cuteInside(address, self)

  @m_usesFloatJointIndices.GET
  def _getM_usesFloatJointIndices(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_usesFloatJo'
        'intIndices',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_stringBufferSizeHint.GET
  def _getM_stringBufferSizeHint(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint'.
    """
    #  reads the data member qsizetype
    #      QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint
    return self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties22m_stringBuffe'
        'rSizeHint',
    )

  @m_usesInstancing.GET
  def _getM_usesInstancing(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_usesInstanc'
        'ing',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_blendParticles.GET
  def _getM_blendParticles(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_blendParticles' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_blendParticles
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_blendPartic'
        'les',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_clearcoatEnabled.GET
  def _getM_clearcoatEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties18m_clearcoatEn'
        'abled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_transmissionEnabled.GET
  def _getM_transmissionEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties21m_transmissio'
        'nEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_specularAAEnabled.GET
  def _getM_specularAAEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties19m_specularAAE'
        'nabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_lightmapEnabled.GET
  def _getM_lightmapEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties17m_lightmapEna'
        'bled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_specularGlossyEnabled.GET
  def _getM_specularGlossyEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties23m_specularGlo'
        'ssyEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_metallicRoughnessEnabled.GET
  def _getM_metallicRoughnessEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderDefaultMaterialKeyProperties. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties26m_metallicRou'
        'ghnessEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_fogEnabled.GET
  def _getM_fogEnabled(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties12m_fogEnabled',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_usesViewIndex.GET
  def _getM_usesViewIndex(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties15m_usesViewInd'
        'ex',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_oitMSAA.GET
  def _getM_oitMSAA(self) -> QSSGShaderKeyBoolean:
    """
    Reads Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderDefaultMaterialKeyProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties9m_oitMSAA',
    )
    from . import QSSGShaderKeyBoolean
    return QSSGShaderKeyBoolean._cuteInside(address, self)

  @m_shadowSoftness.GET
  def _getM_shadowSoftness(self) -> QSSGShaderKeyShadowSoftness:
    """
    Reads Qt's data member 'QSSGShaderKeyShadowSoftness
    QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGShaderDefaultMaterialKeyProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSSGShaderKeyShadowSoftness
    #      QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness
    address = self.uglySide.call(
        'ritual_get_38QSSGShaderDefaultMaterialKeyProperties16m_shadowSoftn'
        'ess',
    )
    from . import QSSGShaderKeyShadowSoftness
    return QSSGShaderKeyShadowSoftness._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasLighting.SET
  def _setM_hasLighting(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasLighting'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_hasLighting', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasLighting
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties13m_hasLighting',
        self._valueOf(value),
    )

  @m_hasPunctualLights.SET
  def _setM_hasPunctualLights(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_hasPunctualLights', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasPunctualLights
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_hasPunctual'
        'Lights',
        self._valueOf(value),
    )

  @m_hasShadows.SET
  def _setM_hasShadows(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasShadows'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_hasShadows', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasShadows
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties12m_hasShadows',
        self._valueOf(value),
    )

  @m_hasIbl.SET
  def _setM_hasIbl(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_hasIbl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_hasIbl', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_hasIbl
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties8m_hasIbl',
        self._valueOf(value),
    )

  @m_specularEnabled.SET
  def _setM_specularEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_specularEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties17m_specularEna'
        'bled',
        self._valueOf(value),
    )

  @m_fresnelScaleBiasEnabled.SET
  def _setM_fresnelScaleBiasEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_fresnelScaleBiasEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fresnelScaleBiasEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties25m_fresnelScal'
        'eBiasEnabled',
        self._valueOf(value),
    )

  @m_clearcoatFresnelScaleBiasEnabled.SET
  def _setM_clearcoatFresnelScaleBiasEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_clearcoatFresnelScaleBiasEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_clearcoatFresnelScaleBiasEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_clearcoatFresnelScaleBiasEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties34m_clearcoatFr'
        'esnelScaleBiasEnabled',
        self._valueOf(value),
    )

  @m_fresnelEnabled.SET
  def _setM_fresnelEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_fresnelEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fresnelEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_fresnelEnab'
        'led',
        self._valueOf(value),
    )

  @m_baseColorSingleChannelEnabled.SET
  def _setM_baseColorSingleChannelEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_baseColorSingleChannelEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_baseColorSingleChannelEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_baseColorSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties31m_baseColorSi'
        'ngleChannelEnabled',
        self._valueOf(value),
    )

  @m_specularSingleChannelEnabled.SET
  def _setM_specularSingleChannelEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularSingleChannelEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_specularSingleChannelEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_specularSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties30m_specularSin'
        'gleChannelEnabled',
        self._valueOf(value),
    )

  @m_emissiveSingleChannelEnabled.SET
  def _setM_emissiveSingleChannelEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_emissiveSingleChannelEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_emissiveSingleChannelEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_emissiveSingleChannelEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties30m_emissiveSin'
        'gleChannelEnabled',
        self._valueOf(value),
    )

  @m_invertOpacityMapValue.SET
  def _setM_invertOpacityMapValue(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_invertOpacityMapValue', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_invertOpacityMapValue
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_invertOpaci'
        'tyMapValue',
        self._valueOf(value),
    )

  @m_vertexColorsEnabled.SET
  def _setM_vertexColorsEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_vertexColorsEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties21m_vertexColor'
        'sEnabled',
        self._valueOf(value),
    )

  @m_vertexColorsMaskEnabled.SET
  def _setM_vertexColorsMaskEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_vertexColorsMaskEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexColorsMaskEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties25m_vertexColor'
        'sMaskEnabled',
        self._valueOf(value),
    )

  @m_specularModel.SET
  def _setM_specularModel(self, value: QSSGShaderKeySpecularModel) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeySpecularModel
    QSSGShaderDefaultMaterialKeyProperties::m_specularModel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeySpecularModel
    if not isinstance(value, QSSGShaderKeySpecularModel):
      raise TypeException(
          'm_specularModel', value, QSSGShaderKeySpecularModel)
    #  writes the data member QSSGShaderKeySpecularModel
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularModel
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_specularMod'
        'el',
        self._valueOf(value),
    )

  @m_diffuseModel.SET
  def _setM_diffuseModel(self, value: QSSGShaderKeyDiffuseModel) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyDiffuseModel
    QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyDiffuseModel
    if not isinstance(value, QSSGShaderKeyDiffuseModel):
      raise TypeException('m_diffuseModel', value, QSSGShaderKeyDiffuseModel)
    #  writes the data member QSSGShaderKeyDiffuseModel
    #      QSSGShaderDefaultMaterialKeyProperties::m_diffuseModel
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties14m_diffuseMode'
        'l',
        self._valueOf(value),
    )

  @m_isDoubleSided.SET
  def _setM_isDoubleSided(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_isDoubleSided', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_isDoubleSided
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_isDoubleSid'
        'ed',
        self._valueOf(value),
    )

  @m_overridesPosition.SET
  def _setM_overridesPosition(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_overridesPosition', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_overridesPosition
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_overridesPo'
        'sition',
        self._valueOf(value),
    )

  @m_usesProjectionMatrix.SET
  def _setM_usesProjectionMatrix(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_usesProjectionMatrix', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesProjectionMatrix
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties22m_usesProject'
        'ionMatrix',
        self._valueOf(value),
    )

  @m_usesInverseProjectionMatrix.SET
  def _setM_usesInverseProjectionMatrix(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesInverseProjectionMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_usesInverseProjectionMatrix', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::
    #      m_usesInverseProjectionMatrix
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties29m_usesInverse'
        'ProjectionMatrix',
        self._valueOf(value),
    )

  @m_usesPointsTopology.SET
  def _setM_usesPointsTopology(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_usesPointsTopology', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesPointsTopology
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties20m_usesPointsT'
        'opology',
        self._valueOf(value),
    )

  @m_usesVarColor.SET
  def _setM_usesVarColor(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_usesVarColor', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesVarColor
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties14m_usesVarColo'
        'r',
        self._valueOf(value),
    )

  @m_alphaMode.SET
  def _setM_alphaMode(self, value: QSSGShaderKeyAlphaMode) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyAlphaMode
    QSSGShaderDefaultMaterialKeyProperties::m_alphaMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyAlphaMode
    if not isinstance(value, QSSGShaderKeyAlphaMode):
      raise TypeException('m_alphaMode', value, QSSGShaderKeyAlphaMode)
    #  writes the data member QSSGShaderKeyAlphaMode
    #      QSSGShaderDefaultMaterialKeyProperties::m_alphaMode
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties11m_alphaMode',
        self._valueOf(value),
    )

  @m_vertexAttributes.SET
  def _setM_vertexAttributes(
      self,
      value: QSSGShaderKeyVertexAttribute,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyVertexAttribute
    QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyVertexAttribute
    if not isinstance(value, QSSGShaderKeyVertexAttribute):
      raise TypeException(
          'm_vertexAttributes', value, QSSGShaderKeyVertexAttribute)
    #  writes the data member QSSGShaderKeyVertexAttribute
    #      QSSGShaderDefaultMaterialKeyProperties::m_vertexAttributes
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties18m_vertexAttri'
        'butes',
        self._valueOf(value),
    )

  @m_usesFloatJointIndices.SET
  def _setM_usesFloatJointIndices(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_usesFloatJointIndices', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesFloatJointIndices
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_usesFloatJo'
        'intIndices',
        self._valueOf(value),
    )

  @m_stringBufferSizeHint.SET
  def _setM_stringBufferSizeHint(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stringBufferSizeHint', value, int)
    #  writes the data member qsizetype
    #      QSSGShaderDefaultMaterialKeyProperties::m_stringBufferSizeHint
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties22m_stringBuffe'
        'rSizeHint',
        value,
    )

  @m_usesInstancing.SET
  def _setM_usesInstancing(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_usesInstancing', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesInstancing
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_usesInstanc'
        'ing',
        self._valueOf(value),
    )

  @m_blendParticles.SET
  def _setM_blendParticles(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_blendParticles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_blendParticles', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_blendParticles
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_blendPartic'
        'les',
        self._valueOf(value),
    )

  @m_clearcoatEnabled.SET
  def _setM_clearcoatEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_clearcoatEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_clearcoatEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties18m_clearcoatEn'
        'abled',
        self._valueOf(value),
    )

  @m_transmissionEnabled.SET
  def _setM_transmissionEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_transmissionEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_transmissionEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties21m_transmissio'
        'nEnabled',
        self._valueOf(value),
    )

  @m_specularAAEnabled.SET
  def _setM_specularAAEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_specularAAEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularAAEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties19m_specularAAE'
        'nabled',
        self._valueOf(value),
    )

  @m_lightmapEnabled.SET
  def _setM_lightmapEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_lightmapEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_lightmapEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties17m_lightmapEna'
        'bled',
        self._valueOf(value),
    )

  @m_specularGlossyEnabled.SET
  def _setM_specularGlossyEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_specularGlossyEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_specularGlossyEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties23m_specularGlo'
        'ssyEnabled',
        self._valueOf(value),
    )

  @m_metallicRoughnessEnabled.SET
  def _setM_metallicRoughnessEnabled(
      self,
      value: QSSGShaderKeyBoolean,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException(
          'm_metallicRoughnessEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_metallicRoughnessEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties26m_metallicRou'
        'ghnessEnabled',
        self._valueOf(value),
    )

  @m_fogEnabled.SET
  def _setM_fogEnabled(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_fogEnabled', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_fogEnabled
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties12m_fogEnabled',
        self._valueOf(value),
    )

  @m_usesViewIndex.SET
  def _setM_usesViewIndex(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_usesViewIndex', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_usesViewIndex
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties15m_usesViewInd'
        'ex',
        self._valueOf(value),
    )

  @m_oitMSAA.SET
  def _setM_oitMSAA(self, value: QSSGShaderKeyBoolean) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyBoolean
    QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyBoolean
    if not isinstance(value, QSSGShaderKeyBoolean):
      raise TypeException('m_oitMSAA', value, QSSGShaderKeyBoolean)
    #  writes the data member QSSGShaderKeyBoolean
    #      QSSGShaderDefaultMaterialKeyProperties::m_oitMSAA
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties9m_oitMSAA',
        self._valueOf(value),
    )

  @m_shadowSoftness.SET
  def _setM_shadowSoftness(self, value: QSSGShaderKeyShadowSoftness) -> None:
    """
    Writes Qt's data member 'QSSGShaderKeyShadowSoftness
    QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderKeyShadowSoftness
    if not isinstance(value, QSSGShaderKeyShadowSoftness):
      raise TypeException(
          'm_shadowSoftness', value, QSSGShaderKeyShadowSoftness)
    #  writes the data member QSSGShaderKeyShadowSoftness
    #      QSSGShaderDefaultMaterialKeyProperties::m_shadowSoftness
    self.uglySide.call(
        'ritual_set_38QSSGShaderDefaultMaterialKeyProperties16m_shadowSoftn'
        'ess',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderDefaultMaterialKeyProperties:
    """
    Gives a new QSSGShaderDefaultMaterialKeyProperties made by Qt's copy
    constructor: a C++ QSSGShaderDefaultMaterialKeyProperties of its own,
    which Python owns, holding what this one holds.
    """
    return QSSGShaderDefaultMaterialKeyProperties(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderDefaultMaterialKeyProperties:
    """As '__copy__': C++ copies a QSSGShaderDefaultMaterialKeyProperties whole."""
    return QSSGShaderDefaultMaterialKeyProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDefaultMaterialKeyProperties::
    QSSGShaderDefaultMaterialKeyProperties()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties.html
    """
    #  QSSGShaderDefaultMaterialKeyProperties::
    #      QSSGShaderDefaultMaterialKeyProperties()
    self._noteCreation(
        QSSGShaderDefaultMaterialKeyProperties, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderDefaultMaterialKeyProperties) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderDefaultMaterialKeyProperties::
    QSSGShaderDefaultMaterialKeyProperties(const
    QSSGShaderDefaultMaterialKeyProperties &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties.html

    Parameters
    ----------

    other : QSSGShaderDefaultMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderDefaultMaterialKeyProperties, which stays Python's own.
    """
    #  QSSGShaderDefaultMaterialKeyProperties::
    #      QSSGShaderDefaultMaterialKeyProperties(const
    #      QSSGShaderDefaultMaterialKeyProperties &other)
    self._noteCreation(
        QSSGShaderDefaultMaterialKeyProperties, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN38QSSGShaderDefaultMaterialKeyPropertiesC1ERKS_',
            self._valueOf(other),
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

  def init(self) -> None:
    """
    Calls Qt's 'void QSSGShaderDefaultMaterialKeyProperties::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdefaultmaterialkeyproperties.html#init
    """
    #  void QSSGShaderDefaultMaterialKeyProperties::init()
    self.uglySide.call(
        'ritual_ZN38QSSGShaderDefaultMaterialKeyProperties4initEv',
    )

  @staticmethod
  def visitProperties(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderDefaultMaterialKeyProperties::visitProperties': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QSSGShaderDefaultMaterialKeyProperties.visitProperties' has no "
        "cute function yet. Qt's "
        "'QSSGShaderDefaultMaterialKeyProperties::visitProperties': a "
        "template: a pattern and no single function.")
