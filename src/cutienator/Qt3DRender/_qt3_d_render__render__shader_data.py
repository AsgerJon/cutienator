"""
Qt3DRender::Render::ShaderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/shaderdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::ShaderData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ShaderData(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::ShaderData: a plain Python object
  standing in front of one C++ Qt3DRender::Render::ShaderData.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::ShaderData is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ShaderData that has a ritual and
  that Python can call so far, 7 names in all: 'updateWorldTransform',
  'getTransformedProperty', 'propertyTransformType', 'setManagers',
  'syncFromFrontEnd', 'generatePropertyValuesForBlockIfNeeded',
  'lookupResource'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DRender::Render::ShaderData that Python can read
  are attributes, 3 in all: 'm_propertyReader', 'm_worldMatrix',
  'm_managers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ShaderData::~ShaderData()': the destructor:
    Python never removes a C++ Qt3DRender::Render::ShaderData.
  - Qt's 'const QHash<QString, PropertyValue>
    &Qt3DRender::Render::ShaderData::properties() const': gives
    'QHash<QString, Qt3DRender::Render::ShaderData::PropertyValue>', which
    has no cute class yet.
  - Qt's 'const PropertyValuesForBlock
    &Qt3DRender::Render::ShaderData::propertyValuesForBlock(int blockNameId)
    const': gives 'std::vector<std::tuple<int, int, const
    Qt3DRender::Render::ShaderData::PropertyValue *>>', which has no cute
    class yet.
  - Qt's 'writes the data member PropertyReaderInterfacePtr
    Qt3DRender::Render::ShaderData::m_propertyReader': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ShaderData is created at the first use, not
    by 'Qt3DRender::Render::ShaderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::ShaderData.
  - Each name of Qt's Qt3DRender::Render::ShaderData that has no cute
    function yet, 'properties', 'propertyValuesForBlock', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  - Qt's Qt3DRender::Render::ShaderData has static functions beside functions
    of the object at 'lookupResource'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside Qt3DRender::Render::ShaderData, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class TransformType(CuteNum):
    """
    The enum 'Qt3DRender::Render::ShaderData::TransformType' of Qt, with the
    4 names Qt gives in it.
    """

    NoTransform = Kee[int](-1)
    ModelToEye = Kee[int](0)
    ModelToWorld = Kee[int](1)
    ModelToWorldDirection = Kee[int](2)

  #  The classes Qt writes inside Qt3DRender::Render::ShaderData, each a
  #  class in here as in C++.

  class PropertyValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::ShaderData::PropertyValue: a
    plain Python object standing in front of one C++
    Qt3DRender::Render::ShaderData::PropertyValue.

    C++ hands a Qt3DRender::Render::ShaderData::PropertyValue around as a
    copy, so every C++ Qt3DRender::Render::ShaderData::PropertyValue behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::ShaderData::PropertyValue yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's Qt3DRender::Render::ShaderData::PropertyValue that Python can read
    are attributes, 5 in all: 'value', 'isNode', 'isArray', 'isTransformed',
    'transformedPropertyName'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::ShaderData::PropertyValue::~PropertyValue()':
      the destructor: Python removes its C++
      Qt3DRender::Render::ShaderData::PropertyValue by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::ShaderData::PropertyValue is created at the
      first use, not by 'Qt3DRender::Render::ShaderData::PropertyValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::ShaderData::PropertyValue back
      gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::ShaderData::PropertyValue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::ShaderData::PropertyValue'

    #  Qt's '~Qt3DRender::Render::ShaderData::PropertyValue()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DRender::Render::ShaderData::PropertyValue behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::Render::ShaderData::PropertyValue, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    value = Field()
    isNode = Field()
    isArray = Field()
    isTransformed = Field()
    transformedPropertyName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      Qt3DRender::Render::ShaderData::PropertyValue::value' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::ShaderData::PropertyValue. It keeps
      this object alive while it is held.
      """
      #  reads the data member QVariant
      #      Qt3DRender::Render::ShaderData::PropertyValue::value
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @isNode.GET
    def _getIsNode(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isNode'.
      """
      #  reads the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isNode
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue6isNode',
      )

    @isArray.GET
    def _getIsArray(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isArray'.
      """
      #  reads the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isArray
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue7isArra'
          'y',
      )

    @isTransformed.GET
    def _getIsTransformed(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed'.
      """
      #  reads the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue13isTra'
          'nsformed',
      )

    @transformedPropertyName.GET
    def _getTransformedPropertyName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::Render::ShaderData::PropertyValue::transformedPropertyName'.
      """
      #  reads the data member QString
      #      Qt3DRender::Render::ShaderData::PropertyValue::
      #      transformedPropertyName
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render10ShaderData13PropertyValue23trans'
          'formedPropertyName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      Qt3DRender::Render::ShaderData::PropertyValue::value'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      Qt3DRender::Render::ShaderData::PropertyValue::value
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue5value',
          self._valueOf(value),
      )

    @isNode.SET
    def _setIsNode(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isNode'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isNode', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isNode
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue6isNode',
          value,
      )

    @isArray.SET
    def _setIsArray(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isArray'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isArray', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isArray
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue7isArra'
          'y',
          value,
      )

    @isTransformed.SET
    def _setIsTransformed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isTransformed', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Render::ShaderData::PropertyValue::isTransformed
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue13isTra'
          'nsformed',
          value,
      )

    @transformedPropertyName.SET
    def _setTransformedPropertyName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::Render::ShaderData::PropertyValue::transformedPropertyName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('transformedPropertyName', value, str)
      #  writes the data member QString
      #      Qt3DRender::Render::ShaderData::PropertyValue::
      #      transformedPropertyName
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render10ShaderData13PropertyValue23trans'
          'formedPropertyName',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PropertyValue:
      """
      Gives a new Qt3DRender::Render::ShaderData::PropertyValue made by Qt's
      copy constructor: a C++ Qt3DRender::Render::ShaderData::PropertyValue
      of its own, which Python owns, holding what this one holds.
      """
      return ShaderData.PropertyValue(self)

    def __deepcopy__(self, memo: dict) -> PropertyValue:
      """As '__copy__': C++ copies a Qt3DRender::Render::ShaderData::PropertyValue whole."""
      return ShaderData.PropertyValue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-shaderdata-propertyvalue.html
      """
      #  Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue()
      self._noteCreation(ShaderData.PropertyValue, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: ShaderData.PropertyValue) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue(const
      Qt3DRender::Render::ShaderData::PropertyValue &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-shaderdata-propertyvalue.html

      Parameters
      ----------

      other : ShaderData.PropertyValue
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::ShaderData::PropertyValue, which stays Python's
        own.
      """
      #  Qt3DRender::Render::ShaderData::PropertyValue::PropertyValue(const
      #      Qt3DRender::Render::ShaderData::PropertyValue &other)
      self._noteCreation(ShaderData.PropertyValue, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render10ShaderData13PropertyValueC1ERKS2_',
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
  @overload(WAIT['Qt3DRender.Render.NodeManagers'], WAIT['Qt3DCore.QNodeId'])
  @overload(NoneType, WAIT['Qt3DCore.QNodeId'])
  def lookupResource(
      managers: Optional[Qt3DRender.Render.NodeManagers],
      id: Qt3DCore.QNodeId,
  ) -> Optional[ShaderData]:
    """
    Calls Qt's 'ShaderData
    *Qt3DRender::Render::ShaderData::lookupResource(NodeManagers *managers,
    Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html#lookupResource

    Parameters
    ----------

    managers : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[ShaderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderData
    #      *Qt3DRender::Render::ShaderData::lookupResource(NodeManagers
    #      *managers, Qt3DCore::QNodeId id)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render10ShaderData14lookupResourceEPNS0_12No'
        'deManagersEN8Qt3DCore7QNodeIdE',
        CuteMixin._addressOf(managers), CuteMixin._valueOf(id),
    )
    return ShaderData._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def lookupResource(self, id: Qt3DCore.QNodeId) -> Optional[ShaderData]:
    """
    Calls Qt's 'ShaderData
    *Qt3DRender::Render::ShaderData::lookupResource(Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html#lookupResource

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[ShaderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ShaderData
    #      *Qt3DRender::Render::ShaderData::lookupResource(Qt3DCore::QNodeId
    #      id)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10ShaderData14lookupResourceEN8Qt3DCor'
        'e7QNodeIdE',
        self._valueOf(id),
    )
    return ShaderData._cuteAt(address)

  @overload(WAIT['Qt3DRender.Render.NodeManagers'], WAIT['Qt3DCore.QNodeId'])
  @overload(NoneType, WAIT['Qt3DCore.QNodeId'])
  def lookupResource(
      self,
      *args: object,
      **kwargs: object,
  ) -> Optional[ShaderData]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'Qt3DRender.Render.ShaderData.lookupResource(...)', which calls Qt's
    'static ShaderData
    *Qt3DRender::Render::ShaderData::lookupResource(NodeManagers *managers,
    Qt3DCore::QNodeId id)'.
    """
    return Qt3DRender.Render.ShaderData.lookupResource(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ShaderData'

  #  A C++ Qt3DRender::Render::ShaderData Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_ShaderData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ShaderData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_propertyReader = Field()
  m_worldMatrix = Field()
  m_managers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_propertyReader.GET
  def _getM_propertyReader(
      self,
  ) -> Optional[Qt3DRender.PropertyReaderInterface]:
    """
    Reads Qt's data member 'Qt3DRender::PropertyReaderInterfacePtr
    Qt3DRender::Render::ShaderData::m_propertyReader'.
    """
    #  reads the data member PropertyReaderInterfacePtr
    #      Qt3DRender::Render::ShaderData::m_propertyReader
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10ShaderData16m_propertyReader',
    )
    return Qt3DRender.PropertyReaderInterface._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_Render_ShaderData__qsp_Qt3DRender_PropertyReaderIn'
            'terface'))

  @m_worldMatrix.GET
  def _getM_worldMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'Matrix4x4
    Qt3DRender::Render::ShaderData::m_worldMatrix'.
    """
    #  reads the data member Matrix4x4
    #      Qt3DRender::Render::ShaderData::m_worldMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10ShaderData13m_worldMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @m_managers.GET
  def _getM_managers(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::ShaderData::m_managers'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::ShaderData::m_managers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10ShaderData10m_managers',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @overload(PropertyValue, QMatrix4x4)
  @overload(NoneType, QMatrix4x4)
  def getTransformedProperty(
      self,
      v: Optional[PropertyValue],
      viewMatrix: QMatrix4x4,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DRender::Render::ShaderData::getTransformedProperty(const
    PropertyValue *v, const Matrix4x4 &viewMatrix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html

    Parameters
    ----------

    v : Optional[PropertyValue]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DRender::Render::ShaderData::getTransformedProperty(const
    #      PropertyValue *v, const Matrix4x4 &viewMatrix) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10ShaderData22getTransformedPropertyE'
        'PKNS1_13PropertyValueERK10QMatrix4x4',
        self._addressOf(v), self._valueOf(viewMatrix),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(str)
  def propertyTransformType(self, name: str) -> TransformType:
    """
    Calls Qt's 'TransformType
    Qt3DRender::Render::ShaderData::propertyTransformType(const QString
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    TransformType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TransformType(number)'
      gives.
    """
    #  TransformType
    #      Qt3DRender::Render::ShaderData::propertyTransformType(const
    #      QString &name) const
    return ShaderData.TransformType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10ShaderData21propertyTransformTypeER'
        'K7QString',
        name,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_worldMatrix.SET
  def _setM_worldMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'Matrix4x4
    Qt3DRender::Render::ShaderData::m_worldMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_worldMatrix', value, QMatrix4x4)
    #  writes the data member Matrix4x4
    #      Qt3DRender::Render::ShaderData::m_worldMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10ShaderData13m_worldMatrix',
        self._valueOf(value),
    )

  @m_managers.SET
  def _setM_managers(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::ShaderData::m_managers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_managers', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::ShaderData::m_managers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10ShaderData10m_managers',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManagers(
      self,
      managers: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ShaderData::setManagers(NodeManagers
    *managers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html#setManagers

    Parameters
    ----------

    managers : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::ShaderData::setManagers(NodeManagers
    #      *managers)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10ShaderData11setManagersEPNS0_12NodeM'
        'anagersE',
        self._addressOf(managers),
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
    'Qt3DRender::Render::ShaderData::ShaderData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html#ShaderData
    """
    #  Qt3DRender::Render::ShaderData::ShaderData()
    self._noteCreation(ShaderData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10ShaderDataC1Ev',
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

  @overload(QMatrix4x4)
  def updateWorldTransform(self, worldMatrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::ShaderData::updateWorldTransform(const Matrix4x4
    &worldMatrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html

    Parameters
    ----------

    worldMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::ShaderData::updateWorldTransform(const
    #      Matrix4x4 &worldMatrix)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10ShaderData20updateWorldTransformERK1'
        '0QMatrix4x4',
        self._valueOf(worldMatrix),
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ShaderData::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::ShaderData::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render10ShaderData16syncFromFrontEndEPKN8Qt3'
        'DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render10ShaderData16syncFromFrontEndEP'
          'KN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @overload(str)
  def generatePropertyValuesForBlockIfNeeded(self, blockName: str) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::ShaderData::generatePropertyValuesForBlockIfNeeded(
    const QString &blockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderdata.html

    Parameters
    ----------

    blockName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::Render::ShaderData::
    #      generatePropertyValuesForBlockIfNeeded(const QString &blockName)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10ShaderData38generatePropertyValuesFo'
        'rBlockIfNeededERK7QString',
        blockName,
    )

  @staticmethod
  def properties(*__, **_) -> Never:
    """
    Qt's 'const QHash<QString, PropertyValue>
    &Qt3DRender::Render::ShaderData::properties() const': gives
    'QHash<QString, Qt3DRender::Render::ShaderData::PropertyValue>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.ShaderData.properties' has no cute function "
        "yet. Qt's 'const QHash<QString, PropertyValue> "
        "&Qt3DRender::Render::ShaderData::properties() const': gives "
        "'QHash<QString, Qt3DRender::Render::ShaderData::PropertyValue>', "
        "which has no cute class yet.")

  @staticmethod
  def propertyValuesForBlock(*__, **_) -> Never:
    """
    Qt's 'const PropertyValuesForBlock
    &Qt3DRender::Render::ShaderData::propertyValuesForBlock(int blockNameId)
    const': gives 'std::vector<std::tuple<int, int, const
    Qt3DRender::Render::ShaderData::PropertyValue *>>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.ShaderData.propertyValuesForBlock' has no cute "
        "function yet. Qt's 'const PropertyValuesForBlock "
        "&Qt3DRender::Render::ShaderData::propertyValuesForBlock(int "
        "blockNameId) const': gives 'std::vector<std::tuple<int, int, const "
        "Qt3DRender::Render::ShaderData::PropertyValue *>>', which has no "
        "cute class yet.")
