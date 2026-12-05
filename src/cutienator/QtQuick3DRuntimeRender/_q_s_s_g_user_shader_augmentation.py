"""
QSSGUserShaderAugmentation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGUserShaderAugmentation to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSSGUserShaderAugmentation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGUserShaderAugmentation: a plain Python object
  standing in front of one C++ QSSGUserShaderAugmentation.

  C++ hands a QSSGUserShaderAugmentation around as a copy, so every C++
  QSSGUserShaderAugmentation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGUserShaderAugmentation that has a ritual and
  that Python can call so far, 2 names in all: 'hasUserAugmentation',
  'hasPropertyUniforms'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSSGUserShaderAugmentation that Python
  can read are attributes, 16 in all: 'preamble', 'body', 'needsBaseColor',
  'needsRoughness', 'needsMetalness', 'needsDiffuseLight',
  'needsSpecularLight', 'needsEmissiveLight', 'needsWorldNormal',
  'needsWorldTangent', 'needsWorldBinormal', 'needsF0', 'needsF90',
  'outputs', 'propertyUniforms', 'defines'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGUserShaderAugmentation::~QSSGUserShaderAugmentation()': the
    destructor: Python removes its C++ QSSGUserShaderAugmentation by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGUserShaderAugmentation is created at the first use, not by
    'QSSGUserShaderAugmentation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGUserShaderAugmentation back gives a copy the
    ritual made for Python, in a new cute QSSGUserShaderAugmentation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGUserShaderAugmentation'

  #  Qt's '~QSSGUserShaderAugmentation()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGUserShaderAugmentation behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGUserShaderAugmentationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGUserShaderAugmentation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  preamble = Field()
  body = Field()
  needsBaseColor = Field()
  needsRoughness = Field()
  needsMetalness = Field()
  needsDiffuseLight = Field()
  needsSpecularLight = Field()
  needsEmissiveLight = Field()
  needsWorldNormal = Field()
  needsWorldTangent = Field()
  needsWorldBinormal = Field()
  needsF0 = Field()
  needsF90 = Field()
  outputs = Field()
  propertyUniforms = Field()
  defines = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @preamble.GET
  def _getPreamble(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGUserShaderAugmentation::preamble'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGUserShaderAugmentation. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGUserShaderAugmentation::preamble
    address = self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation8preamble',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @body.GET
  def _getBody(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGUserShaderAugmentation::body' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGUserShaderAugmentation. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGUserShaderAugmentation::body
    address = self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation4body',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @needsBaseColor.GET
  def _getNeedsBaseColor(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserShaderAugmentation::needsBaseColor'.
    """
    #  reads the data member bool QSSGUserShaderAugmentation::needsBaseColor
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation14needsBaseColor',
    )

  @needsRoughness.GET
  def _getNeedsRoughness(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserShaderAugmentation::needsRoughness'.
    """
    #  reads the data member bool QSSGUserShaderAugmentation::needsRoughness
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation14needsRoughness',
    )

  @needsMetalness.GET
  def _getNeedsMetalness(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserShaderAugmentation::needsMetalness'.
    """
    #  reads the data member bool QSSGUserShaderAugmentation::needsMetalness
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation14needsMetalness',
    )

  @needsDiffuseLight.GET
  def _getNeedsDiffuseLight(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsDiffuseLight'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsDiffuseLight
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation17needsDiffuseLight',
    )

  @needsSpecularLight.GET
  def _getNeedsSpecularLight(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsSpecularLight'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsSpecularLight
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation18needsSpecularLight',
    )

  @needsEmissiveLight.GET
  def _getNeedsEmissiveLight(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsEmissiveLight'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsEmissiveLight
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation18needsEmissiveLight',
    )

  @needsWorldNormal.GET
  def _getNeedsWorldNormal(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldNormal'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsWorldNormal
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation16needsWorldNormal',
    )

  @needsWorldTangent.GET
  def _getNeedsWorldTangent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldTangent'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsWorldTangent
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation17needsWorldTangent',
    )

  @needsWorldBinormal.GET
  def _getNeedsWorldBinormal(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldBinormal'.
    """
    #  reads the data member bool
    #      QSSGUserShaderAugmentation::needsWorldBinormal
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation18needsWorldBinormal',
    )

  @needsF0.GET
  def _getNeedsF0(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserShaderAugmentation::needsF0'.
    """
    #  reads the data member bool QSSGUserShaderAugmentation::needsF0
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation7needsF0',
    )

  @needsF90.GET
  def _getNeedsF90(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserShaderAugmentation::needsF90'.
    """
    #  reads the data member bool QSSGUserShaderAugmentation::needsF90
    return self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation8needsF90',
    )

  @outputs.GET
  def _getOutputs(self) -> QList[QByteArrayView]:
    """
    Reads Qt's data member 'QSSGUserShaderFragmentOutputs
    QSSGUserShaderAugmentation::outputs' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGUserShaderAugmentation. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGUserShaderFragmentOutputs
    #      QSSGUserShaderAugmentation::outputs
    address = self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation7outputs',
    )
    from ..QtCore import QByteArrayView
    return QList[QByteArrayView]._cuteInside(address, self)

  @propertyUniforms.GET
  def _getPropertyUniforms(self) -> QList[QSSGBaseTypeProperty]:
    """
    Reads Qt's data member 'QSSGUserShaderAugmentation::PropertyUniformsList
    QSSGUserShaderAugmentation::propertyUniforms' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGUserShaderAugmentation. It keeps this object alive while it is held.
    """
    #  reads the data member PropertyUniformsList
    #      QSSGUserShaderAugmentation::propertyUniforms
    address = self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation16propertyUniforms',
    )
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    return QList[QSSGBaseTypeProperty]._cuteInside(address, self)

  @defines.GET
  def _getDefines(self) -> QList[QSSGShaderDefine]:
    """
    Reads Qt's data member 'QSSGShaderDefineList
    QSSGUserShaderAugmentation::defines' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGUserShaderAugmentation. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderDefineList
    #      QSSGUserShaderAugmentation::defines
    address = self.uglySide.call(
        'ritual_get_26QSSGUserShaderAugmentation7defines',
    )
    from . import QSSGShaderDefine
    return QList[QSSGShaderDefine]._cuteInside(address, self)

  def hasUserAugmentation(self) -> bool:
    """
    Calls Qt's 'bool QSSGUserShaderAugmentation::hasUserAugmentation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgusershaderaugmentation.html
    """
    #  bool QSSGUserShaderAugmentation::hasUserAugmentation() const
    return self.uglySide.call(
        'ritual_ZNK26QSSGUserShaderAugmentation19hasUserAugmentationEv',
    )

  def hasPropertyUniforms(self) -> bool:
    """
    Calls Qt's 'bool QSSGUserShaderAugmentation::hasPropertyUniforms()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgusershaderaugmentation.html
    """
    #  bool QSSGUserShaderAugmentation::hasPropertyUniforms() const
    return self.uglySide.call(
        'ritual_ZNK26QSSGUserShaderAugmentation19hasPropertyUniformsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @preamble.SET
  def _setPreamble(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGUserShaderAugmentation::preamble'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('preamble', value, QByteArray)
    #  writes the data member QByteArray QSSGUserShaderAugmentation::preamble
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation8preamble',
        self._valueOf(value),
    )

  @body.SET
  def _setBody(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGUserShaderAugmentation::body'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('body', value, QByteArray)
    #  writes the data member QByteArray QSSGUserShaderAugmentation::body
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation4body', self._valueOf(value),
    )

  @needsBaseColor.SET
  def _setNeedsBaseColor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsBaseColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsBaseColor', value, bool)
    #  writes the data member bool QSSGUserShaderAugmentation::needsBaseColor
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation14needsBaseColor', value,
    )

  @needsRoughness.SET
  def _setNeedsRoughness(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsRoughness'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsRoughness', value, bool)
    #  writes the data member bool QSSGUserShaderAugmentation::needsRoughness
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation14needsRoughness', value,
    )

  @needsMetalness.SET
  def _setNeedsMetalness(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsMetalness'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsMetalness', value, bool)
    #  writes the data member bool QSSGUserShaderAugmentation::needsMetalness
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation14needsMetalness', value,
    )

  @needsDiffuseLight.SET
  def _setNeedsDiffuseLight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsDiffuseLight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsDiffuseLight', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsDiffuseLight
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation17needsDiffuseLight', value,
    )

  @needsSpecularLight.SET
  def _setNeedsSpecularLight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsSpecularLight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsSpecularLight', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsSpecularLight
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation18needsSpecularLight', value,
    )

  @needsEmissiveLight.SET
  def _setNeedsEmissiveLight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsEmissiveLight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsEmissiveLight', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsEmissiveLight
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation18needsEmissiveLight', value,
    )

  @needsWorldNormal.SET
  def _setNeedsWorldNormal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldNormal'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsWorldNormal', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsWorldNormal
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation16needsWorldNormal', value,
    )

  @needsWorldTangent.SET
  def _setNeedsWorldTangent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldTangent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsWorldTangent', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsWorldTangent
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation17needsWorldTangent', value,
    )

  @needsWorldBinormal.SET
  def _setNeedsWorldBinormal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserShaderAugmentation::needsWorldBinormal'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsWorldBinormal', value, bool)
    #  writes the data member bool
    #      QSSGUserShaderAugmentation::needsWorldBinormal
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation18needsWorldBinormal', value,
    )

  @needsF0.SET
  def _setNeedsF0(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGUserShaderAugmentation::needsF0'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsF0', value, bool)
    #  writes the data member bool QSSGUserShaderAugmentation::needsF0
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation7needsF0', value,
    )

  @needsF90.SET
  def _setNeedsF90(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGUserShaderAugmentation::needsF90'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsF90', value, bool)
    #  writes the data member bool QSSGUserShaderAugmentation::needsF90
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation8needsF90', value,
    )

  @outputs.SET
  def _setOutputs(self, value: QList[QByteArrayView]) -> None:
    """
    Writes Qt's data member 'QSSGUserShaderFragmentOutputs
    QSSGUserShaderAugmentation::outputs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArrayView
    if isinstance(value, (list, tuple)):
      value = QList[QByteArrayView](value)
    if not isinstance(value, QList[QByteArrayView]):
      raise TypeException('outputs', value, QList[QByteArrayView])
    #  writes the data member QSSGUserShaderFragmentOutputs
    #      QSSGUserShaderAugmentation::outputs
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation7outputs',
        self._valueOf(value),
    )

  @propertyUniforms.SET
  def _setPropertyUniforms(self, value: QList[QSSGBaseTypeProperty]) -> None:
    """
    Writes Qt's data member 'QSSGUserShaderAugmentation::PropertyUniformsList
    QSSGUserShaderAugmentation::propertyUniforms'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    if isinstance(value, (list, tuple)):
      value = QList[QSSGBaseTypeProperty](value)
    if not isinstance(value, QList[QSSGBaseTypeProperty]):
      raise TypeException(
          'propertyUniforms', value, QList[QSSGBaseTypeProperty])
    #  writes the data member PropertyUniformsList
    #      QSSGUserShaderAugmentation::propertyUniforms
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation16propertyUniforms',
        self._valueOf(value),
    )

  @defines.SET
  def _setDefines(self, value: QList[QSSGShaderDefine]) -> None:
    """
    Writes Qt's data member 'QSSGShaderDefineList
    QSSGUserShaderAugmentation::defines'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGShaderDefine
    if isinstance(value, (list, tuple)):
      value = QList[QSSGShaderDefine](value)
    if not isinstance(value, QList[QSSGShaderDefine]):
      raise TypeException('defines', value, QList[QSSGShaderDefine])
    #  writes the data member QSSGShaderDefineList
    #      QSSGUserShaderAugmentation::defines
    self.uglySide.call(
        'ritual_set_26QSSGUserShaderAugmentation7defines',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGUserShaderAugmentation:
    """
    Gives a new QSSGUserShaderAugmentation made by Qt's copy constructor: a
    C++ QSSGUserShaderAugmentation of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGUserShaderAugmentation(self)

  def __deepcopy__(self, memo: dict) -> QSSGUserShaderAugmentation:
    """As '__copy__': C++ copies a QSSGUserShaderAugmentation whole."""
    return QSSGUserShaderAugmentation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGUserShaderAugmentation::QSSGUserShaderAugmentation()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgusershaderaugmentation.html
    """
    #  QSSGUserShaderAugmentation::QSSGUserShaderAugmentation()
    self._noteCreation(QSSGUserShaderAugmentation, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGUserShaderAugmentationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGUserShaderAugmentation) -> None:
    """
    Notes what was given, for Qt's
    'QSSGUserShaderAugmentation::QSSGUserShaderAugmentation(const
    QSSGUserShaderAugmentation &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgusershaderaugmentation.html

    Parameters
    ----------

    other : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.
    """
    #  QSSGUserShaderAugmentation::QSSGUserShaderAugmentation(const
    #      QSSGUserShaderAugmentation &other)
    self._noteCreation(QSSGUserShaderAugmentation, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGUserShaderAugmentationC1ERKS_',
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
