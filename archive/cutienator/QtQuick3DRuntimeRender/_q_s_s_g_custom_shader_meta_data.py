"""
QSSGCustomShaderMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGCustomShaderMetaData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QSet


class QSSGCustomShaderMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCustomShaderMetaData: a plain Python object
  standing in front of one C++ QSSGCustomShaderMetaData.

  C++ hands a QSSGCustomShaderMetaData around as a copy, so every C++
  QSSGCustomShaderMetaData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGCustomShaderMetaData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGCustomShaderMetaData that Python can read are attributes, 3 in all:
  'flags', 'customFunctions', 'features'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGCustomShaderMetaData::~QSSGCustomShaderMetaData()': the
    destructor: Python removes its C++ QSSGCustomShaderMetaData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGCustomShaderMetaData is created at the first use, not by
    'QSSGCustomShaderMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGCustomShaderMetaData back gives a copy the ritual
    made for Python, in a new cute QSSGCustomShaderMetaData.
  """

  #  The enums Qt writes inside QSSGCustomShaderMetaData, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QSSGCustomShaderMetaData::Flag' of Qt, with the 22 names
    Qt gives in it. Qt names the type of its combinations
    'QSSGCustomShaderMetaData::Flags'.
    """

    UsesScreenTexture = 0x1
    UsesDepthTexture = 0x2
    UsesAoTexture = 0x4
    OverridesPosition = 0x8
    UsesProjectionMatrix = 0x10
    UsesInverseProjectionMatrix = 0x20
    UsesScreenMipTexture = 0x40
    UsesVarColor = 0x80
    UsesSharedVars = 0x100
    UsesIblOrientation = 0x200
    UsesLightmap = 0x400
    UsesSkinning = 0x800
    UsesMorphing = 0x1000
    UsesViewIndex = 0x2000
    UsesInputTexture = 0x4000
    UsesClearcoat = 0x8000
    UsesClearcoatFresnelScaleBias = 0x10000
    UsesFresnelScaleBias = 0x20000
    UsesTransmission = 0x40000
    UsesViewMatrix = 0x80000
    UsesNormalTexture = 0x100000
    UsesMotionVectorTexture = 0x200000

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCustomShaderMetaData'

  #  Qt's '~QSSGCustomShaderMetaData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGCustomShaderMetaData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGCustomShaderMetaDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCustomShaderMetaData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  flags = Field()
  customFunctions = Field()
  features = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.GET
  def _getFlags(self) -> Flags:
    """
    Reads Qt's data member 'QSSGCustomShaderMetaData::Flags
    QSSGCustomShaderMetaData::flags'.
    """
    #  reads the data member Flags QSSGCustomShaderMetaData::flags
    return QSSGCustomShaderMetaData.Flags(self.uglySide.call(
        'ritual_get_24QSSGCustomShaderMetaData5flags',
    ))

  @customFunctions.GET
  def _getCustomFunctions(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QSSGCustomShaderMetaData::customFunctions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGCustomShaderMetaData. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QSSGCustomShaderMetaData::customFunctions
    address = self.uglySide.call(
        'ritual_get_24QSSGCustomShaderMetaData15customFunctions',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @features.GET
  def _getFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures
    QSSGCustomShaderMetaData::features' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGCustomShaderMetaData. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderFeatures
    #      QSSGCustomShaderMetaData::features
    address = self.uglySide.call(
        'ritual_get_24QSSGCustomShaderMetaData8features',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QSSGCustomShaderMetaData::Flags
    QSSGCustomShaderMetaData::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGCustomShaderMetaData.Flags):
      raise TypeException('flags', value, QSSGCustomShaderMetaData.Flags)
    #  writes the data member Flags QSSGCustomShaderMetaData::flags
    self.uglySide.call(
        'ritual_set_24QSSGCustomShaderMetaData5flags', value.value,
    )

  @customFunctions.SET
  def _setCustomFunctions(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QSSGCustomShaderMetaData::customFunctions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('customFunctions', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QSSGCustomShaderMetaData::customFunctions
    self.uglySide.call(
        'ritual_set_24QSSGCustomShaderMetaData15customFunctions',
        self._valueOf(value),
    )

  @features.SET
  def _setFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    QSSGCustomShaderMetaData::features'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('features', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      QSSGCustomShaderMetaData::features
    self.uglySide.call(
        'ritual_set_24QSSGCustomShaderMetaData8features',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGCustomShaderMetaData:
    """
    Gives a new QSSGCustomShaderMetaData made by Qt's copy constructor: a C++
    QSSGCustomShaderMetaData of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGCustomShaderMetaData(self)

  def __deepcopy__(self, memo: dict) -> QSSGCustomShaderMetaData:
    """As '__copy__': C++ copies a QSSGCustomShaderMetaData whole."""
    return QSSGCustomShaderMetaData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGCustomShaderMetaData::QSSGCustomShaderMetaData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustomshadermetadata.html
    """
    #  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData()
    self._noteCreation(QSSGCustomShaderMetaData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGCustomShaderMetaDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGCustomShaderMetaData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGCustomShaderMetaData::QSSGCustomShaderMetaData(const
    QSSGCustomShaderMetaData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcustomshadermetadata.html

    Parameters
    ----------

    other : QSSGCustomShaderMetaData
      Passed on as a value: Qt reads the C++ QSSGCustomShaderMetaData, which
      stays Python's own.
    """
    #  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData(const
    #      QSSGCustomShaderMetaData &other)
    self._noteCreation(QSSGCustomShaderMetaData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGCustomShaderMetaDataC1ERKS_',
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


#  Qt's 'QHash<QByteArray, QSSGCustomShaderMetaData>', which
#  'QHash[QByteArray, QSSGCustomShaderMetaData]' gives. It is completed here,
#  in the file of the class whose rituals it has.
from ..QtCore import QByteArray
QHash.createSpecialization(
    QByteArray, QSSGCustomShaderMetaData, 'value',
    keyCrossing='value',
    make='ritual_map_make_QHash_QByteArray_QSSGCustomShaderMetaData',
    put='ritual_map_put_QHash_QByteArray_QSSGCustomShaderMetaData',
    size='ritual_map_size_QHash_QByteArray_QSSGCustomShaderMetaData',
    key='ritual_map_key_QHash_QByteArray_QSSGCustomShaderMetaData',
    value='ritual_map_value_QHash_QByteArray_QSSGCustomShaderMetaData',
    has='ritual_map_has_QHash_QByteArray_QSSGCustomShaderMetaData',
    get='ritual_map_get_QHash_QByteArray_QSSGCustomShaderMetaData',
    drop='ritual_map_drop_QHash_QByteArray_QSSGCustomShaderMetaData',
)
