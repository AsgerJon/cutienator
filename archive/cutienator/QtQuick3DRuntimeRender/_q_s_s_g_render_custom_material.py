"""
QSSGRenderCustomMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderCustomMaterial to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject
from ..QtGui import QRhiGraphicsPipeline
from ..QtQuick3DUtils import QSSGCullFaceMode, QSSGDepthDrawMode
from ..QtQuick3DUtils import QSSGRenderShaderValue, QSSGRenderTextureCoordOp
from ..QtQuick3DUtils import QSSGRenderTextureFilterOp
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderCustomMaterial(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderCustomMaterial: a plain Python object
  standing in front of one C++ QSSGRenderCustomMaterial.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderCustomMaterial is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderCustomMaterial that has a ritual and that
  Python can call so far, 4 names in all: 'markDirty', 'clearDirty',
  'setAlwaysDirty', 'isDirty'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderCustomMaterial that Python
  can read are attributes, 18 in all: 'm_customShaderPresence', 'm_iblProbe',
  'm_emissiveMap', 'm_cullMode', 'm_depthDrawMode', 'm_renderFlags',
  'm_srcBlend', 'm_dstBlend', 'm_srcAlphaBlend', 'm_dstAlphaBlend',
  'm_lineWidth', 'm_nextSibling', 'm_shadingMode', 'm_flags',
  'incompleteBuildTimeObject', 'm_usesSharedVariables', 'adapter',
  'debugObjectName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderCustomMaterial::~QSSGRenderCustomMaterial()': the
    destructor: Python never removes a C++ QSSGRenderCustomMaterial.
  - Qt's 'reads the data member TexturePropertyList
    QSSGRenderCustomMaterial::m_textureProperties': a list of
    'QSSGRenderCustomMaterial::TextureProperty', whose class has no rituals
    of that list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member PropertyList
    QSSGRenderCustomMaterial::m_properties': a list of
    'QSSGRenderCustomMaterial::Property', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.

  What to expect
  --------------

  - The C++ QSSGRenderCustomMaterial is created at the first use, not by
    'QSSGRenderCustomMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderCustomMaterial.
  """

  #  The enums Qt writes inside QSSGRenderCustomMaterial, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class CustomShaderPresenceFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGRenderCustomMaterial::CustomShaderPresenceFlag' of
    Qt, with the 2 names Qt gives in it. Qt names the type of its
    combinations 'QSSGRenderCustomMaterial::CustomShaderPresence'. C++ keeps
    these names inside the enum, so the class that holds the enum does not
    have them.
    """

    Vertex = 0x1
    Fragment = 0x2

  CustomShaderPresence = CustomShaderPresenceFlag

  class Flags(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderCustomMaterial::Flags' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Dirty = Kee[int](1)
    AlwaysDirty = Kee[int](2)

  class RenderFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGRenderCustomMaterial::RenderFlag' of Qt, with the 20
    names Qt gives in it. Qt names the type of its combinations
    'QSSGRenderCustomMaterial::RenderFlags'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Blending = 0x1
    ScreenTexture = 0x2
    DepthTexture = 0x4
    AoTexture = 0x8
    OverridesPosition = 0x10
    ProjectionMatrix = 0x20
    InverseProjectionMatrix = 0x40
    ScreenMipTexture = 0x80
    VarColor = 0x100
    IblOrientation = 0x200
    Lightmap = 0x400
    Skinning = 0x800
    Morphing = 0x1000
    ViewIndex = 0x2000
    Clearcoat = 0x4000
    ClearcoatFresnelScaleBias = 0x8000
    FresnelScaleBias = 0x10000
    Transmission = 0x20000
    NormalTexture = 0x40000
    MotionVectorTexture = 0x80000

  RenderFlags = RenderFlag

  class ShadingMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderCustomMaterial::ShadingMode' of Qt, with the 2 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Unshaded = Kee[int](0)
    Shaded = Kee[int](1)

  #  The classes Qt writes inside QSSGRenderCustomMaterial, each a class in
  #  here as in C++.

  class Property(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderCustomMaterial::Property: a plain Python
    object standing in front of one C++ QSSGRenderCustomMaterial::Property.

    C++ hands a QSSGRenderCustomMaterial::Property around as a copy, so every
    C++ QSSGRenderCustomMaterial::Property behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderCustomMaterial::Property yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QSSGRenderCustomMaterial::Property that Python can read are attributes, 4
    in all: 'name', 'value', 'shaderDataType', 'pid'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderCustomMaterial::Property::~Property()': the destructor:
      Python removes its C++ QSSGRenderCustomMaterial::Property by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderCustomMaterial::Property is created at the first use,
      not by 'QSSGRenderCustomMaterial::Property(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderCustomMaterial::Property back gives a
      copy the ritual made for Python, in a new cute
      QSSGRenderCustomMaterial::Property.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QVariant = WAIT['QVariant']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderCustomMaterial::Property'

    #  Qt's '~QSSGRenderCustomMaterial::Property()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRenderCustomMaterial::Property
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QSSGRenderCustomMaterial8PropertyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderCustomMaterial::Property, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    value = Field()
    shaderDataType = Field()
    pid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRenderCustomMaterial::Property::name' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRenderCustomMaterial::Property. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QSSGRenderCustomMaterial::Property::name
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial8Property4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QSSGRenderCustomMaterial::Property::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRenderCustomMaterial::Property. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVariant
      #      QSSGRenderCustomMaterial::Property::value
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial8Property5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @shaderDataType.GET
    def _getShaderDataType(self) -> QSSGRenderShaderValue.Type:
      """
      Reads Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderCustomMaterial::Property::shaderDataType'.
      """
      #  reads the data member QSSGRenderShaderValue::Type
      #      QSSGRenderCustomMaterial::Property::shaderDataType
      return QSSGRenderShaderValue.Type(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial8Property14shaderDataType',
      ))

    @pid.GET
    def _getPid(self) -> int:
      """
      Reads Qt's data member 'int QSSGRenderCustomMaterial::Property::pid'.
      """
      #  reads the data member int QSSGRenderCustomMaterial::Property::pid
      return self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial8Property3pid',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRenderCustomMaterial::Property::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRenderCustomMaterial::Property::name
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial8Property4name',
          self._valueOf(value),
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QSSGRenderCustomMaterial::Property::value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      QSSGRenderCustomMaterial::Property::value
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial8Property5value',
          self._valueOf(value),
      )

    @shaderDataType.SET
    def _setShaderDataType(self, value: QSSGRenderShaderValue.Type) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderCustomMaterial::Property::shaderDataType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderValue.Type):
        raise TypeException(
            'shaderDataType', value, QSSGRenderShaderValue.Type)
      #  writes the data member QSSGRenderShaderValue::Type
      #      QSSGRenderCustomMaterial::Property::shaderDataType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial8Property14shaderDataType',
          value.value,
      )

    @pid.SET
    def _setPid(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSSGRenderCustomMaterial::Property::pid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pid', value, int)
      #  writes the data member int QSSGRenderCustomMaterial::Property::pid
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial8Property3pid', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Property:
      """
      Gives a new QSSGRenderCustomMaterial::Property made by Qt's copy
      constructor: a C++ QSSGRenderCustomMaterial::Property of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRenderCustomMaterial.Property(self)

    def __deepcopy__(self, memo: dict) -> Property:
      """As '__copy__': C++ copies a QSSGRenderCustomMaterial::Property whole."""
      return QSSGRenderCustomMaterial.Property(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCustomMaterial::Property::Property()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercustommaterial-property.html#Property
      """
      #  QSSGRenderCustomMaterial::Property::Property()
      self._noteCreation(
          QSSGRenderCustomMaterial.Property, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGRenderCustomMaterial8PropertyC1Ev',
          ))

    @overload(QByteArray, QVariant, QSSGRenderShaderValue.Type)
    @overload(QByteArray, QVariant, QSSGRenderShaderValue.Type, int)
    def __init__(
        self,
        name: QByteArray,
        value: QVariant,
        shaderDataType: QSSGRenderShaderValue.Type,
        pid: int = -1,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCustomMaterial::Property::Property(const QByteArray &name,
      const QVariant &value, QSSGRenderShaderValue::Type shaderDataType, int
      pid)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercustommaterial-property.html#Property

      Parameters
      ----------

      name : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      value : QVariant
        Passed on as a value: Qt reads the C++ QVariant, which stays Python's
        own.

      shaderDataType : QSSGRenderShaderValue.Type
        Passed on as its number.

      pid : int
        Passed on as it is. May be left out, as in Qt: it is then -1.
      """
      #  QSSGRenderCustomMaterial::Property::Property(const QByteArray &name,
      #      const QVariant &value, QSSGRenderShaderValue::Type
      #      shaderDataType, int pid)
      self._noteCreation(
          QSSGRenderCustomMaterial.Property, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGRenderCustomMaterial8PropertyC1ERK10QByteArra'
              'yRK8QVariantN21QSSGRenderShaderValue4TypeEi',
              self._valueOf(name), self._valueOf(value),
              shaderDataType.value, pid,
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderCustomMaterial.Property) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCustomMaterial::Property::Property(const
      QSSGRenderCustomMaterial::Property &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercustommaterial-property.html#Property

      Parameters
      ----------

      other : QSSGRenderCustomMaterial.Property
        Passed on as a value: Qt reads the C++
        QSSGRenderCustomMaterial::Property, which stays Python's own.
      """
      #  QSSGRenderCustomMaterial::Property::Property(const
      #      QSSGRenderCustomMaterial::Property &other)
      self._noteCreation(
          QSSGRenderCustomMaterial.Property, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGRenderCustomMaterial8PropertyC1ERKS0_',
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

  class TextureProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderCustomMaterial::TextureProperty: a plain
    Python object standing in front of one C++
    QSSGRenderCustomMaterial::TextureProperty.

    C++ hands a QSSGRenderCustomMaterial::TextureProperty around as a copy,
    so every C++ QSSGRenderCustomMaterial::TextureProperty behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderCustomMaterial::TextureProperty yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderCustomMaterial::TextureProperty that Python can read are
    attributes, 17 in all: 'texInput', 'texImage', 'name', 'shaderDataType',
    'minFilterType', 'magFilterType', 'mipFilterType', 'horizontalClampType',
    'verticalClampType', 'zClampType', 'lastConnectedTexture',
    'minFilterChangedConn', 'magFilterChangedConn', 'mipFilterChangedConn',
    'horizontalTilingChangedConn', 'verticalTilingChangedConn',
    'depthTilingChangedConn'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderCustomMaterial::TextureProperty::~TextureProperty()':
      the destructor: Python removes its C++
      QSSGRenderCustomMaterial::TextureProperty by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderCustomMaterial::TextureProperty is created at the
      first use, not by 'QSSGRenderCustomMaterial::TextureProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderCustomMaterial::TextureProperty back
      gives a copy the ritual made for Python, in a new cute
      QSSGRenderCustomMaterial::TextureProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderCustomMaterial::TextureProperty'

    #  Qt's '~QSSGRenderCustomMaterial::TextureProperty()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRenderCustomMaterial::TextureProperty behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderCustomMaterial::TextureProperty,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    texInput = Field()
    texImage = Field()
    name = Field()
    shaderDataType = Field()
    minFilterType = Field()
    magFilterType = Field()
    mipFilterType = Field()
    horizontalClampType = Field()
    verticalClampType = Field()
    zClampType = Field()
    lastConnectedTexture = Field()
    minFilterChangedConn = Field()
    magFilterChangedConn = Field()
    mipFilterChangedConn = Field()
    horizontalTilingChangedConn = Field()
    verticalTilingChangedConn = Field()
    depthTilingChangedConn = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texInput.GET
    def _getTexInput(self) -> Optional[QQuick3DShaderUtilsTextureInput]:
      """
      Reads Qt's data member 'QQuick3DShaderUtilsTextureInput *
      QSSGRenderCustomMaterial::TextureProperty::texInput'.
      """
      #  reads the data member QQuick3DShaderUtilsTextureInput *
      #      QSSGRenderCustomMaterial::TextureProperty::texInput
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty8texInput',
      )
      from ..QtQuick3D import QQuick3DShaderUtilsTextureInput
      return QQuick3DShaderUtilsTextureInput._cuteAt(address)

    @texImage.GET
    def _getTexImage(self) -> Optional[QSSGRenderImage]:
      """
      Reads Qt's data member 'QSSGRenderImage *
      QSSGRenderCustomMaterial::TextureProperty::texImage'.
      """
      #  reads the data member QSSGRenderImage *
      #      QSSGRenderCustomMaterial::TextureProperty::texImage
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty8texImage',
      )
      from . import QSSGRenderImage
      return QSSGRenderImage._cuteAt(address)

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRenderCustomMaterial::TextureProperty::name' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGRenderCustomMaterial::TextureProperty. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGRenderCustomMaterial::TextureProperty::name
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @shaderDataType.GET
    def _getShaderDataType(self) -> QSSGRenderShaderValue.Type:
      """
      Reads Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderCustomMaterial::TextureProperty::shaderDataType'.
      """
      #  reads the data member QSSGRenderShaderValue::Type
      #      QSSGRenderCustomMaterial::TextureProperty::shaderDataType
      return QSSGRenderShaderValue.Type(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty14shaderDa'
          'taType',
      ))

    @minFilterType.GET
    def _getMinFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::minFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::minFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty13minFilte'
          'rType',
      ))

    @magFilterType.GET
    def _getMagFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::magFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::magFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty13magFilte'
          'rType',
      ))

    @mipFilterType.GET
    def _getMipFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::mipFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::mipFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty13mipFilte'
          'rType',
      ))

    @horizontalClampType.GET
    def _getHorizontalClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty19horizont'
          'alClampType',
      ))

    @verticalClampType.GET
    def _getVerticalClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::verticalClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::verticalClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty17vertical'
          'ClampType',
      ))

    @zClampType.GET
    def _getZClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::zClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::zClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty10zClampTy'
          'pe',
      ))

    @lastConnectedTexture.GET
    def _getLastConnectedTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty20lastConn'
          'ectedTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @minFilterChangedConn.GET
    def _getMinFilterChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty20minFilte'
          'rChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @magFilterChangedConn.GET
    def _getMagFilterChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty20magFilte'
          'rChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @mipFilterChangedConn.GET
    def _getMipFilterChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty20mipFilte'
          'rChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @horizontalTilingChangedConn.GET
    def _getHorizontalTilingChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::horizontalTilingChangedConn'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      horizontalTilingChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty27horizont'
          'alTilingChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @verticalTilingChangedConn.GET
    def _getVerticalTilingChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::verticalTilingChangedConn'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      verticalTilingChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty25vertical'
          'TilingChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @depthTilingChangedConn.GET
    def _getDepthTilingChangedConn(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::depthTilingChangedConn' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderCustomMaterial::TextureProperty. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      depthTilingChangedConn
      address = self.uglySide.call(
          'ritual_get_24QSSGRenderCustomMaterial15TextureProperty22depthTil'
          'ingChangedConn',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texInput.SET
    def _setTexInput(self, value: QQuick3DShaderUtilsTextureInput) -> None:
      """
      Writes Qt's data member 'QQuick3DShaderUtilsTextureInput *
      QSSGRenderCustomMaterial::TextureProperty::texInput'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DShaderUtilsTextureInput
      if not isinstance(value, (QQuick3DShaderUtilsTextureInput, NoneType)):
        raise TypeException(
            'texInput', value, QQuick3DShaderUtilsTextureInput, NoneType)
      #  writes the data member QQuick3DShaderUtilsTextureInput *
      #      QSSGRenderCustomMaterial::TextureProperty::texInput
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty8texInput',
          self._addressOf(value),
      )

    @texImage.SET
    def _setTexImage(self, value: QSSGRenderImage) -> None:
      """
      Writes Qt's data member 'QSSGRenderImage *
      QSSGRenderCustomMaterial::TextureProperty::texImage'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImage
      if not isinstance(value, (QSSGRenderImage, NoneType)):
        raise TypeException('texImage', value, QSSGRenderImage, NoneType)
      #  writes the data member QSSGRenderImage *
      #      QSSGRenderCustomMaterial::TextureProperty::texImage
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty8texImage',
          self._addressOf(value),
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRenderCustomMaterial::TextureProperty::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRenderCustomMaterial::TextureProperty::name
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty4name',
          self._valueOf(value),
      )

    @shaderDataType.SET
    def _setShaderDataType(self, value: QSSGRenderShaderValue.Type) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderCustomMaterial::TextureProperty::shaderDataType'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderValue.Type):
        raise TypeException(
            'shaderDataType', value, QSSGRenderShaderValue.Type)
      #  writes the data member QSSGRenderShaderValue::Type
      #      QSSGRenderCustomMaterial::TextureProperty::shaderDataType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty14shaderDa'
          'taType',
          value.value,
      )

    @minFilterType.SET
    def _setMinFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::minFilterType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'minFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::minFilterType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty13minFilte'
          'rType',
          value.value,
      )

    @magFilterType.SET
    def _setMagFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::magFilterType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'magFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::magFilterType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty13magFilte'
          'rType',
          value.value,
      )

    @mipFilterType.SET
    def _setMipFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderCustomMaterial::TextureProperty::mipFilterType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'mipFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderCustomMaterial::TextureProperty::mipFilterType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty13mipFilte'
          'rType',
          value.value,
      )

    @horizontalClampType.SET
    def _setHorizontalClampType(
        self,
        value: QSSGRenderTextureCoordOp,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException(
            'horizontalClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty19horizont'
          'alClampType',
          value.value,
      )

    @verticalClampType.SET
    def _setVerticalClampType(self, value: QSSGRenderTextureCoordOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::verticalClampType'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException(
            'verticalClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::verticalClampType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty17vertical'
          'ClampType',
          value.value,
      )

    @zClampType.SET
    def _setZClampType(self, value: QSSGRenderTextureCoordOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderCustomMaterial::TextureProperty::zClampType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException('zClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderCustomMaterial::TextureProperty::zClampType
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty10zClampTy'
          'pe',
          value.value,
      )

    @lastConnectedTexture.SET
    def _setLastConnectedTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'lastConnectedTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty20lastConn'
          'ectedTexture',
          self._addressOf(value),
      )

    @minFilterChangedConn.SET
    def _setMinFilterChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'minFilterChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty20minFilte'
          'rChangedConn',
          self._valueOf(value),
      )

    @magFilterChangedConn.SET
    def _setMagFilterChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'magFilterChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty20magFilte'
          'rChangedConn',
          self._valueOf(value),
      )

    @mipFilterChangedConn.SET
    def _setMipFilterChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'mipFilterChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty20mipFilte'
          'rChangedConn',
          self._valueOf(value),
      )

    @horizontalTilingChangedConn.SET
    def _setHorizontalTilingChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::horizontalTilingChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'horizontalTilingChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      horizontalTilingChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty27horizont'
          'alTilingChangedConn',
          self._valueOf(value),
      )

    @verticalTilingChangedConn.SET
    def _setVerticalTilingChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::verticalTilingChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'verticalTilingChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      verticalTilingChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty25vertical'
          'TilingChangedConn',
          self._valueOf(value),
      )

    @depthTilingChangedConn.SET
    def _setDepthTilingChangedConn(
        self,
        value: QMetaObject.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSSGRenderCustomMaterial::TextureProperty::depthTilingChangedConn'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'depthTilingChangedConn', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSSGRenderCustomMaterial::TextureProperty::
      #      depthTilingChangedConn
      self.uglySide.call(
          'ritual_set_24QSSGRenderCustomMaterial15TextureProperty22depthTil'
          'ingChangedConn',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureProperty:
      """
      Gives a new QSSGRenderCustomMaterial::TextureProperty made by Qt's copy
      constructor: a C++ QSSGRenderCustomMaterial::TextureProperty of its
      own, which Python owns, holding what this one holds.
      """
      return QSSGRenderCustomMaterial.TextureProperty(self)

    def __deepcopy__(self, memo: dict) -> TextureProperty:
      """As '__copy__': C++ copies a QSSGRenderCustomMaterial::TextureProperty whole."""
      return QSSGRenderCustomMaterial.TextureProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCustomMaterial::TextureProperty::TextureProperty()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercustommaterial-textureproperty.html
      """
      #  QSSGRenderCustomMaterial::TextureProperty::TextureProperty()
      self._noteCreation(
          QSSGRenderCustomMaterial.TextureProperty, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRenderCustomMaterial.TextureProperty,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCustomMaterial::TextureProperty::TextureProperty(const
      QSSGRenderCustomMaterial::TextureProperty &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercustommaterial-textureproperty.html

      Parameters
      ----------

      other : QSSGRenderCustomMaterial.TextureProperty
        Passed on as a value: Qt reads the C++
        QSSGRenderCustomMaterial::TextureProperty, which stays Python's own.
      """
      #  QSSGRenderCustomMaterial::TextureProperty::TextureProperty(const
      #      QSSGRenderCustomMaterial::TextureProperty &other)
      self._noteCreation(
          QSSGRenderCustomMaterial.TextureProperty, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyC1ERKS0_',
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
  __qt_class__ = 'QSSGRenderCustomMaterial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderCustomMaterial, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_customShaderPresence = Field()
  m_iblProbe = Field()
  m_emissiveMap = Field()
  m_cullMode = Field()
  m_depthDrawMode = Field()
  m_renderFlags = Field()
  m_srcBlend = Field()
  m_dstBlend = Field()
  m_srcAlphaBlend = Field()
  m_dstAlphaBlend = Field()
  m_lineWidth = Field()
  m_nextSibling = Field()
  m_shadingMode = Field()
  m_flags = Field()
  incompleteBuildTimeObject = Field()
  m_usesSharedVariables = Field()
  adapter = Field()
  debugObjectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_customShaderPresence.GET
  def _getM_customShaderPresence(self) -> CustomShaderPresence:
    """
    Reads Qt's data member 'QSSGRenderCustomMaterial::CustomShaderPresence
    QSSGRenderCustomMaterial::m_customShaderPresence'.
    """
    #  reads the data member CustomShaderPresence
    #      QSSGRenderCustomMaterial::m_customShaderPresence
    return QSSGRenderCustomMaterial.CustomShaderPresence(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial22m_customShaderPresence',
    ))

  @m_iblProbe.GET
  def _getM_iblProbe(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderCustomMaterial::m_iblProbe'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderCustomMaterial::m_iblProbe
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial10m_iblProbe',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @m_emissiveMap.GET
  def _getM_emissiveMap(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderCustomMaterial::m_emissiveMap'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderCustomMaterial::m_emissiveMap
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial13m_emissiveMap',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @m_cullMode.GET
  def _getM_cullMode(self) -> QSSGCullFaceMode:
    """
    Reads Qt's data member 'QSSGCullFaceMode
    QSSGRenderCustomMaterial::m_cullMode'.
    """
    #  reads the data member QSSGCullFaceMode
    #      QSSGRenderCustomMaterial::m_cullMode
    return QSSGCullFaceMode(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial10m_cullMode',
    ))

  @m_depthDrawMode.GET
  def _getM_depthDrawMode(self) -> QSSGDepthDrawMode:
    """
    Reads Qt's data member 'QSSGDepthDrawMode
    QSSGRenderCustomMaterial::m_depthDrawMode'.
    """
    #  reads the data member QSSGDepthDrawMode
    #      QSSGRenderCustomMaterial::m_depthDrawMode
    return QSSGDepthDrawMode(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial15m_depthDrawMode',
    ))

  @m_renderFlags.GET
  def _getM_renderFlags(self) -> RenderFlags:
    """
    Reads Qt's data member 'QSSGRenderCustomMaterial::RenderFlags
    QSSGRenderCustomMaterial::m_renderFlags'.
    """
    #  reads the data member RenderFlags
    #      QSSGRenderCustomMaterial::m_renderFlags
    return QSSGRenderCustomMaterial.RenderFlags(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial13m_renderFlags',
    ))

  @m_srcBlend.GET
  def _getM_srcBlend(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_srcBlend'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_srcBlend
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial10m_srcBlend',
    ))

  @m_dstBlend.GET
  def _getM_dstBlend(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_dstBlend'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_dstBlend
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial10m_dstBlend',
    ))

  @m_srcAlphaBlend.GET
  def _getM_srcAlphaBlend(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_srcAlphaBlend'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_srcAlphaBlend
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial15m_srcAlphaBlend',
    ))

  @m_dstAlphaBlend.GET
  def _getM_dstAlphaBlend(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_dstAlphaBlend'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_dstAlphaBlend
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial15m_dstAlphaBlend',
    ))

  @m_lineWidth.GET
  def _getM_lineWidth(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderCustomMaterial::m_lineWidth'.
    """
    #  reads the data member float QSSGRenderCustomMaterial::m_lineWidth
    return self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial11m_lineWidth',
    )

  @m_nextSibling.GET
  def _getM_nextSibling(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderCustomMaterial::m_nextSibling'.
    """
    #  reads the data member QSSGRenderGraphObject *
    #      QSSGRenderCustomMaterial::m_nextSibling
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial13m_nextSibling',
    )
    return QSSGRenderGraphObject._cuteAt(address)

  @m_shadingMode.GET
  def _getM_shadingMode(self) -> ShadingMode:
    """
    Reads Qt's data member 'QSSGRenderCustomMaterial::ShadingMode
    QSSGRenderCustomMaterial::m_shadingMode'.
    """
    #  reads the data member ShadingMode
    #      QSSGRenderCustomMaterial::m_shadingMode
    return QSSGRenderCustomMaterial.ShadingMode(self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial13m_shadingMode',
    ))

  @m_flags.GET
  def _getM_flags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderCustomMaterial::FlagT
    QSSGRenderCustomMaterial::m_flags'.
    """
    #  reads the data member FlagT QSSGRenderCustomMaterial::m_flags
    return self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial7m_flags',
    )

  @incompleteBuildTimeObject.GET
  def _getIncompleteBuildTimeObject(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderCustomMaterial::incompleteBuildTimeObject'.
    """
    #  reads the data member bool
    #      QSSGRenderCustomMaterial::incompleteBuildTimeObject
    return self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial25incompleteBuildTimeObject',
    )

  @m_usesSharedVariables.GET
  def _getM_usesSharedVariables(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderCustomMaterial::m_usesSharedVariables'.
    """
    #  reads the data member bool
    #      QSSGRenderCustomMaterial::m_usesSharedVariables
    return self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial21m_usesSharedVariables',
    )

  @adapter.GET
  def _getAdapter(self) -> Optional[QSSGShaderMaterialAdapter]:
    """
    Reads Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGRenderCustomMaterial::adapter'.
    """
    #  reads the data member QSSGShaderMaterialAdapter *
    #      QSSGRenderCustomMaterial::adapter
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial7adapter',
    )
    from . import QSSGShaderMaterialAdapter
    return QSSGShaderMaterialAdapter._cuteAt(address)

  @debugObjectName.GET
  def _getDebugObjectName(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGRenderCustomMaterial::debugObjectName'.
    """
    #  reads the data member QString
    #      QSSGRenderCustomMaterial::debugObjectName
    return self.uglySide.call(
        'ritual_get_24QSSGRenderCustomMaterial15debugObjectName',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderCustomMaterial::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercustommaterial.html#isDirty
    """
    #  bool QSSGRenderCustomMaterial::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGRenderCustomMaterial7isDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_customShaderPresence.SET
  def _setM_customShaderPresence(self, value: CustomShaderPresence) -> None:
    """
    Writes Qt's data member 'QSSGRenderCustomMaterial::CustomShaderPresence
    QSSGRenderCustomMaterial::m_customShaderPresence'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCustomMaterial.CustomShaderPresence):
      raise TypeException(
          'm_customShaderPresence', value, QSSGRenderCustomMaterial.CustomShaderPresence)
    #  writes the data member CustomShaderPresence
    #      QSSGRenderCustomMaterial::m_customShaderPresence
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial22m_customShaderPresence',
        value.value,
    )

  @m_iblProbe.SET
  def _setM_iblProbe(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderCustomMaterial::m_iblProbe'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('m_iblProbe', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderCustomMaterial::m_iblProbe
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial10m_iblProbe',
        self._addressOf(value),
    )

  @m_emissiveMap.SET
  def _setM_emissiveMap(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderCustomMaterial::m_emissiveMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('m_emissiveMap', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderCustomMaterial::m_emissiveMap
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial13m_emissiveMap',
        self._addressOf(value),
    )

  @m_cullMode.SET
  def _setM_cullMode(self, value: QSSGCullFaceMode) -> None:
    """
    Writes Qt's data member 'QSSGCullFaceMode
    QSSGRenderCustomMaterial::m_cullMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGCullFaceMode):
      raise TypeException('m_cullMode', value, QSSGCullFaceMode)
    #  writes the data member QSSGCullFaceMode
    #      QSSGRenderCustomMaterial::m_cullMode
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial10m_cullMode', value.value,
    )

  @m_depthDrawMode.SET
  def _setM_depthDrawMode(self, value: QSSGDepthDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGDepthDrawMode
    QSSGRenderCustomMaterial::m_depthDrawMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGDepthDrawMode):
      raise TypeException('m_depthDrawMode', value, QSSGDepthDrawMode)
    #  writes the data member QSSGDepthDrawMode
    #      QSSGRenderCustomMaterial::m_depthDrawMode
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial15m_depthDrawMode',
        value.value,
    )

  @m_renderFlags.SET
  def _setM_renderFlags(self, value: RenderFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderCustomMaterial::RenderFlags
    QSSGRenderCustomMaterial::m_renderFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCustomMaterial.RenderFlags):
      raise TypeException(
          'm_renderFlags', value, QSSGRenderCustomMaterial.RenderFlags)
    #  writes the data member RenderFlags
    #      QSSGRenderCustomMaterial::m_renderFlags
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial13m_renderFlags', value.value,
    )

  @m_srcBlend.SET
  def _setM_srcBlend(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_srcBlend'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'm_srcBlend', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_srcBlend
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial10m_srcBlend', value.value,
    )

  @m_dstBlend.SET
  def _setM_dstBlend(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_dstBlend'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'm_dstBlend', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_dstBlend
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial10m_dstBlend', value.value,
    )

  @m_srcAlphaBlend.SET
  def _setM_srcAlphaBlend(
      self,
      value: QRhiGraphicsPipeline.BlendFactor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_srcAlphaBlend'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'm_srcAlphaBlend', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_srcAlphaBlend
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial15m_srcAlphaBlend',
        value.value,
    )

  @m_dstAlphaBlend.SET
  def _setM_dstAlphaBlend(
      self,
      value: QRhiGraphicsPipeline.BlendFactor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSSGRenderCustomMaterial::m_dstAlphaBlend'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'm_dstAlphaBlend', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSSGRenderCustomMaterial::m_dstAlphaBlend
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial15m_dstAlphaBlend',
        value.value,
    )

  @m_lineWidth.SET
  def _setM_lineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderCustomMaterial::m_lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lineWidth', value, int, float)
    #  writes the data member float QSSGRenderCustomMaterial::m_lineWidth
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial11m_lineWidth', value,
    )

  @m_nextSibling.SET
  def _setM_nextSibling(self, value: QSSGRenderGraphObject) -> None:
    """
    Writes Qt's data member 'QSSGRenderGraphObject *
    QSSGRenderCustomMaterial::m_nextSibling'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderGraphObject, NoneType)):
      raise TypeException(
          'm_nextSibling', value, QSSGRenderGraphObject, NoneType)
    #  writes the data member QSSGRenderGraphObject *
    #      QSSGRenderCustomMaterial::m_nextSibling
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial13m_nextSibling',
        self._addressOf(value),
    )

  @m_shadingMode.SET
  def _setM_shadingMode(self, value: ShadingMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderCustomMaterial::ShadingMode
    QSSGRenderCustomMaterial::m_shadingMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCustomMaterial.ShadingMode):
      raise TypeException(
          'm_shadingMode', value, QSSGRenderCustomMaterial.ShadingMode)
    #  writes the data member ShadingMode
    #      QSSGRenderCustomMaterial::m_shadingMode
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial13m_shadingMode', value.value,
    )

  @m_flags.SET
  def _setM_flags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderCustomMaterial::FlagT
    QSSGRenderCustomMaterial::m_flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_flags', value, int)
    #  writes the data member FlagT QSSGRenderCustomMaterial::m_flags
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial7m_flags', value,
    )

  @incompleteBuildTimeObject.SET
  def _setIncompleteBuildTimeObject(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderCustomMaterial::incompleteBuildTimeObject'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('incompleteBuildTimeObject', value, bool)
    #  writes the data member bool
    #      QSSGRenderCustomMaterial::incompleteBuildTimeObject
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial25incompleteBuildTimeObject',
        value,
    )

  @m_usesSharedVariables.SET
  def _setM_usesSharedVariables(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderCustomMaterial::m_usesSharedVariables'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_usesSharedVariables', value, bool)
    #  writes the data member bool
    #      QSSGRenderCustomMaterial::m_usesSharedVariables
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial21m_usesSharedVariables',
        value,
    )

  @adapter.SET
  def _setAdapter(self, value: QSSGShaderMaterialAdapter) -> None:
    """
    Writes Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGRenderCustomMaterial::adapter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderMaterialAdapter
    if not isinstance(value, (QSSGShaderMaterialAdapter, NoneType)):
      raise TypeException(
          'adapter', value, QSSGShaderMaterialAdapter, NoneType)
    #  writes the data member QSSGShaderMaterialAdapter *
    #      QSSGRenderCustomMaterial::adapter
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial7adapter',
        self._addressOf(value),
    )

  @debugObjectName.SET
  def _setDebugObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGRenderCustomMaterial::debugObjectName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('debugObjectName', value, str)
    #  writes the data member QString
    #      QSSGRenderCustomMaterial::debugObjectName
    self.uglySide.call(
        'ritual_set_24QSSGRenderCustomMaterial15debugObjectName', value,
    )

  @overload(bool)
  def setAlwaysDirty(self, v: bool) -> None:
    """
    Calls Qt's 'void QSSGRenderCustomMaterial::setAlwaysDirty(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercustommaterial.html#setAlwaysDirty

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QSSGRenderCustomMaterial::setAlwaysDirty(bool v)
    self.uglySide.call(
        'ritual_ZN24QSSGRenderCustomMaterial14setAlwaysDirtyEb', v,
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
    'QSSGRenderCustomMaterial::QSSGRenderCustomMaterial()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercustommaterial.html
    """
    #  QSSGRenderCustomMaterial::QSSGRenderCustomMaterial()
    self._noteCreation(QSSGRenderCustomMaterial, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGRenderCustomMaterialC1Ev',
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

  def markDirty(self) -> None:
    """
    Calls Qt's 'void QSSGRenderCustomMaterial::markDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercustommaterial.html#markDirty
    """
    #  void QSSGRenderCustomMaterial::markDirty()
    self.uglySide.call('ritual_ZN24QSSGRenderCustomMaterial9markDirtyEv')

  def clearDirty(self) -> None:
    """
    Calls Qt's 'void QSSGRenderCustomMaterial::clearDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercustommaterial.html#clearDirty
    """
    #  void QSSGRenderCustomMaterial::clearDirty()
    self.uglySide.call('ritual_ZN24QSSGRenderCustomMaterial10clearDirtyEv')
