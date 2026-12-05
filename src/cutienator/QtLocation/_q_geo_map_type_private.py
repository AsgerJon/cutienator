"""
QGeoMapTypePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomaptype_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGeoMapTypePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMap, QSharedData
from . import QGeoMapType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QVariant
  from . import QGeoCameraCapabilities
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QGeoCameraCapabilities = WAIT['QGeoCameraCapabilities']
  QVariant = WAIT['QVariant']


class QGeoMapTypePrivate(QSharedData):
  """
  The cute side of Qt's QGeoMapTypePrivate: a plain Python object standing in
  front of one C++ QGeoMapTypePrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoMapTypePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoMapTypePrivate around as a copy, so every C++
  QGeoMapTypePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoMapTypePrivate that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QGeoMapTypePrivate that
  Python can read are attributes, 9 in all: 'name_', 'description_',
  'pluginName_', 'cameraCapabilities_', 'metadata_', 'style_', 'mapId_',
  'mobile_', 'night_'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoMapTypePrivate::~QGeoMapTypePrivate()': the destructor: Python
    removes its C++ QGeoMapTypePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGeoMapTypePrivate is created at the first use, not by
    'QGeoMapTypePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoMapTypePrivate back gives a copy the ritual made
    for Python, in a new cute QGeoMapTypePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapTypePrivate'

  #  Qt's '~QGeoMapTypePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QGeoMapTypePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGeoMapTypePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapTypePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name_ = Field()
  description_ = Field()
  pluginName_ = Field()
  cameraCapabilities_ = Field()
  metadata_ = Field()
  style_ = Field()
  mapId_ = Field()
  mobile_ = Field()
  night_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name_.GET
  def _getName_(self) -> str:
    """
    Reads Qt's data member 'QString QGeoMapTypePrivate::name_'.
    """
    #  reads the data member QString QGeoMapTypePrivate::name_
    return self.uglySide.call('ritual_get_18QGeoMapTypePrivate5name_')

  @description_.GET
  def _getDescription_(self) -> str:
    """
    Reads Qt's data member 'QString QGeoMapTypePrivate::description_'.
    """
    #  reads the data member QString QGeoMapTypePrivate::description_
    return self.uglySide.call(
        'ritual_get_18QGeoMapTypePrivate12description_',
    )

  @pluginName_.GET
  def _getPluginName_(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QGeoMapTypePrivate::pluginName_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapTypePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QGeoMapTypePrivate::pluginName_
    address = self.uglySide.call(
        'ritual_get_18QGeoMapTypePrivate11pluginName_',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @cameraCapabilities_.GET
  def _getCameraCapabilities_(self) -> QGeoCameraCapabilities:
    """
    Reads Qt's data member 'QGeoCameraCapabilities
    QGeoMapTypePrivate::cameraCapabilities_' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoMapTypePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCameraCapabilities
    #      QGeoMapTypePrivate::cameraCapabilities_
    address = self.uglySide.call(
        'ritual_get_18QGeoMapTypePrivate19cameraCapabilities_',
    )
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteInside(address, self)

  @metadata_.GET
  def _getMetadata_(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QGeoMapTypePrivate::metadata_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapTypePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantMap QGeoMapTypePrivate::metadata_
    address = self.uglySide.call('ritual_get_18QGeoMapTypePrivate9metadata_')
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @style_.GET
  def _getStyle_(self) -> QGeoMapType.MapStyle:
    """
    Reads Qt's data member 'QGeoMapType::MapStyle
    QGeoMapTypePrivate::style_'.
    """
    #  reads the data member QGeoMapType::MapStyle QGeoMapTypePrivate::style_
    return QGeoMapType.MapStyle(self.uglySide.call(
        'ritual_get_18QGeoMapTypePrivate6style_',
    ))

  @mapId_.GET
  def _getMapId_(self) -> int:
    """
    Reads Qt's data member 'int QGeoMapTypePrivate::mapId_'.
    """
    #  reads the data member int QGeoMapTypePrivate::mapId_
    return self.uglySide.call('ritual_get_18QGeoMapTypePrivate6mapId_')

  @mobile_.GET
  def _getMobile_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapTypePrivate::mobile_'.
    """
    #  reads the data member bool QGeoMapTypePrivate::mobile_
    return self.uglySide.call('ritual_get_18QGeoMapTypePrivate7mobile_')

  @night_.GET
  def _getNight_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapTypePrivate::night_'.
    """
    #  reads the data member bool QGeoMapTypePrivate::night_
    return self.uglySide.call('ritual_get_18QGeoMapTypePrivate6night_')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name_.SET
  def _setName_(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoMapTypePrivate::name_'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name_', value, str)
    #  writes the data member QString QGeoMapTypePrivate::name_
    self.uglySide.call('ritual_set_18QGeoMapTypePrivate5name_', value)

  @description_.SET
  def _setDescription_(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoMapTypePrivate::description_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description_', value, str)
    #  writes the data member QString QGeoMapTypePrivate::description_
    self.uglySide.call(
        'ritual_set_18QGeoMapTypePrivate12description_', value,
    )

  @pluginName_.SET
  def _setPluginName_(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QGeoMapTypePrivate::pluginName_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('pluginName_', value, QByteArray)
    #  writes the data member QByteArray QGeoMapTypePrivate::pluginName_
    self.uglySide.call(
        'ritual_set_18QGeoMapTypePrivate11pluginName_', self._valueOf(value),
    )

  @cameraCapabilities_.SET
  def _setCameraCapabilities_(self, value: QGeoCameraCapabilities) -> None:
    """
    Writes Qt's data member 'QGeoCameraCapabilities
    QGeoMapTypePrivate::cameraCapabilities_'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGeoCameraCapabilities
    if not isinstance(value, QGeoCameraCapabilities):
      raise TypeException(
          'cameraCapabilities_', value, QGeoCameraCapabilities)
    #  writes the data member QGeoCameraCapabilities
    #      QGeoMapTypePrivate::cameraCapabilities_
    self.uglySide.call(
        'ritual_set_18QGeoMapTypePrivate19cameraCapabilities_',
        self._valueOf(value),
    )

  @metadata_.SET
  def _setMetadata_(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QGeoMapTypePrivate::metadata_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('metadata_', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QGeoMapTypePrivate::metadata_
    self.uglySide.call(
        'ritual_set_18QGeoMapTypePrivate9metadata_', self._valueOf(value),
    )

  @style_.SET
  def _setStyle_(self, value: QGeoMapType.MapStyle) -> None:
    """
    Writes Qt's data member 'QGeoMapType::MapStyle
    QGeoMapTypePrivate::style_'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoMapType.MapStyle):
      raise TypeException('style_', value, QGeoMapType.MapStyle)
    #  writes the data member QGeoMapType::MapStyle
    #      QGeoMapTypePrivate::style_
    self.uglySide.call('ritual_set_18QGeoMapTypePrivate6style_', value.value)

  @mapId_.SET
  def _setMapId_(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoMapTypePrivate::mapId_'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mapId_', value, int)
    #  writes the data member int QGeoMapTypePrivate::mapId_
    self.uglySide.call('ritual_set_18QGeoMapTypePrivate6mapId_', value)

  @mobile_.SET
  def _setMobile_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapTypePrivate::mobile_'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mobile_', value, bool)
    #  writes the data member bool QGeoMapTypePrivate::mobile_
    self.uglySide.call('ritual_set_18QGeoMapTypePrivate7mobile_', value)

  @night_.SET
  def _setNight_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapTypePrivate::night_'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('night_', value, bool)
    #  writes the data member bool QGeoMapTypePrivate::night_
    self.uglySide.call('ritual_set_18QGeoMapTypePrivate6night_', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoMapTypePrivate:
    """
    Gives a new QGeoMapTypePrivate made by Qt's copy constructor: a C++
    QGeoMapTypePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoMapTypePrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoMapTypePrivate:
    """As '__copy__': C++ copies a QGeoMapTypePrivate whole."""
    return QGeoMapTypePrivate(self)

  @overload(THIS)
  def __eq__(self, other: QGeoMapTypePrivate) -> bool:
    """
    Calls Qt's 'bool QGeoMapTypePrivate::operator==(const QGeoMapTypePrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaptypeprivate.html#operator==

    Parameters
    ----------

    other : QGeoMapTypePrivate
      Passed on as a value: Qt reads the C++ QGeoMapTypePrivate, which stays
      Python's own.
    """
    #  bool QGeoMapTypePrivate::operator==(const QGeoMapTypePrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QGeoMapTypePrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapTypePrivate::QGeoMapTypePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaptypeprivate.html#QGeoMapTypePrivate
    """
    #  QGeoMapTypePrivate::QGeoMapTypePrivate()
    self._noteCreation(QGeoMapTypePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QGeoMapTypePrivateC1Ev',
    ))

  @overload(
      QGeoMapType.MapStyle, str, str, bool, bool, int, QByteArray,
      QGeoCameraCapabilities, QMap[str, QVariant],
  )
  def __init__(
      self,
      style: QGeoMapType.MapStyle,
      name: str,
      description: str,
      mobile: bool,
      night: bool,
      mapId: int,
      pluginName: QByteArray,
      cameraCapabilities: QGeoCameraCapabilities,
      metadata: QMap[str, QVariant],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapTypePrivate::QGeoMapTypePrivate(QGeoMapType::MapStyle style,
    const QString &name, const QString &description, bool mobile, bool night,
    int mapId, const QByteArray &pluginName, const QGeoCameraCapabilities
    &cameraCapabilities, const QVariantMap &metadata)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaptypeprivate.html#QGeoMapTypePrivate

    Parameters
    ----------

    style : QGeoMapType.MapStyle
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    description : str
      Passed on as it is: a QString is made of it for the call.

    mobile : bool
      Passed on as it is.

    night : bool
      Passed on as it is.

    mapId : int
      Passed on as it is.

    pluginName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    cameraCapabilities : QGeoCameraCapabilities
      Passed on as a value: Qt reads the C++ QGeoCameraCapabilities, which
      stays Python's own.

    metadata : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  QGeoMapTypePrivate::QGeoMapTypePrivate(QGeoMapType::MapStyle style,
    #      const QString &name, const QString &description, bool mobile, bool
    #      night, int mapId, const QByteArray &pluginName, const
    #      QGeoCameraCapabilities &cameraCapabilities, const QVariantMap
    #      &metadata)
    self._noteCreation(QGeoMapTypePrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN18QGeoMapTypePrivateC1EN11QGeoMapType8MapStyleERK7QString'
        'S4_bbiRK10QByteArrayRK22QGeoCameraCapabilitiesRK4QMapIS2_8QVariant'
        'E',
        style.value, name, description, mobile, night, mapId,
        self._valueOf(pluginName), self._valueOf(cameraCapabilities),
        self._valueOf(metadata),
    ))

  @overload(THIS)
  def __init__(self, other: QGeoMapTypePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapTypePrivate::QGeoMapTypePrivate(const QGeoMapTypePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaptypeprivate.html#QGeoMapTypePrivate

    Parameters
    ----------

    other : QGeoMapTypePrivate
      Passed on as a value: Qt reads the C++ QGeoMapTypePrivate, which stays
      Python's own.
    """
    #  QGeoMapTypePrivate::QGeoMapTypePrivate(const QGeoMapTypePrivate
    #      &other)
    self._noteCreation(QGeoMapTypePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QGeoMapTypePrivateC1ERKS_',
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
