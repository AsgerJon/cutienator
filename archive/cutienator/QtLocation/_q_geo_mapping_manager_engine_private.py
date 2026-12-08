"""
QGeoMappingManagerEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomappingmanagerengine_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoMappingManagerEnginePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QGeoMappingManagerEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoMappingManagerEnginePrivate: a plain Python
  object standing in front of one C++ QGeoMappingManagerEnginePrivate.

  What exists
  -----------

  No function of Qt's QGeoMappingManagerEnginePrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoMappingManagerEnginePrivate that Python can read are attributes, 6 in
  all: 'managerName', 'supportedMapTypes', 'locale', 'capabilities_',
  'initialized', 'managerVersion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QGeoMappingManagerEnginePrivate::~QGeoMappingManagerEnginePrivate()':
    the destructor: Python never removes a C++
    QGeoMappingManagerEnginePrivate.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoMappingManagerEnginePrivate is created at the first use, not
    by 'QGeoMappingManagerEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoMappingManagerEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMappingManagerEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMappingManagerEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managerName = Field()
  supportedMapTypes = Field()
  locale = Field()
  capabilities_ = Field()
  initialized = Field()
  managerVersion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.GET
  def _getManagerName(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoMappingManagerEnginePrivate::managerName'.
    """
    #  reads the data member QString
    #      QGeoMappingManagerEnginePrivate::managerName
    return self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate11managerName',
    )

  @supportedMapTypes.GET
  def _getSupportedMapTypes(self) -> QList[QGeoMapType]:
    """
    Reads Qt's data member 'QList<QGeoMapType>
    QGeoMappingManagerEnginePrivate::supportedMapTypes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoMappingManagerEnginePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QGeoMapType>
    #      QGeoMappingManagerEnginePrivate::supportedMapTypes
    address = self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate17supportedMapTypes',
    )
    from . import QGeoMapType
    return QList[QGeoMapType]._cuteInside(address, self)

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QGeoMappingManagerEnginePrivate::locale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMappingManagerEnginePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QLocale QGeoMappingManagerEnginePrivate::locale
    address = self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate6locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @capabilities_.GET
  def _getCapabilities_(self) -> QGeoCameraCapabilities:
    """
    Reads Qt's data member 'QGeoCameraCapabilities
    QGeoMappingManagerEnginePrivate::capabilities_' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoMappingManagerEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoCameraCapabilities
    #      QGeoMappingManagerEnginePrivate::capabilities_
    address = self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate13capabilities_',
    )
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteInside(address, self)

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGeoMappingManagerEnginePrivate::initialized'.
    """
    #  reads the data member bool
    #      QGeoMappingManagerEnginePrivate::initialized
    return self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate11initialized',
    )

  @managerVersion.GET
  def _getManagerVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoMappingManagerEnginePrivate::managerVersion'.
    """
    #  reads the data member int
    #      QGeoMappingManagerEnginePrivate::managerVersion
    return self.uglySide.call(
        'ritual_get_31QGeoMappingManagerEnginePrivate14managerVersion',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.SET
  def _setManagerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoMappingManagerEnginePrivate::managerName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('managerName', value, str)
    #  writes the data member QString
    #      QGeoMappingManagerEnginePrivate::managerName
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate11managerName', value,
    )

  @supportedMapTypes.SET
  def _setSupportedMapTypes(self, value: QList[QGeoMapType]) -> None:
    """
    Writes Qt's data member 'QList<QGeoMapType>
    QGeoMappingManagerEnginePrivate::supportedMapTypes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QGeoMapType
    if isinstance(value, (list, tuple)):
      value = QList[QGeoMapType](value)
    if not isinstance(value, QList[QGeoMapType]):
      raise TypeException('supportedMapTypes', value, QList[QGeoMapType])
    #  writes the data member QList<QGeoMapType>
    #      QGeoMappingManagerEnginePrivate::supportedMapTypes
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate17supportedMapTypes',
        self._valueOf(value),
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale
    QGeoMappingManagerEnginePrivate::locale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QGeoMappingManagerEnginePrivate::locale
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate6locale',
        self._valueOf(value),
    )

  @capabilities_.SET
  def _setCapabilities_(self, value: QGeoCameraCapabilities) -> None:
    """
    Writes Qt's data member 'QGeoCameraCapabilities
    QGeoMappingManagerEnginePrivate::capabilities_'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoCameraCapabilities
    if not isinstance(value, QGeoCameraCapabilities):
      raise TypeException('capabilities_', value, QGeoCameraCapabilities)
    #  writes the data member QGeoCameraCapabilities
    #      QGeoMappingManagerEnginePrivate::capabilities_
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate13capabilities_',
        self._valueOf(value),
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGeoMappingManagerEnginePrivate::initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool
    #      QGeoMappingManagerEnginePrivate::initialized
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate11initialized', value,
    )

  @managerVersion.SET
  def _setManagerVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoMappingManagerEnginePrivate::managerVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('managerVersion', value, int)
    #  writes the data member int
    #      QGeoMappingManagerEnginePrivate::managerVersion
    self.uglySide.call(
        'ritual_set_31QGeoMappingManagerEnginePrivate14managerVersion',
        value,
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
    'QGeoMappingManagerEnginePrivate::QGeoMappingManagerEnginePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappingmanagerengineprivate.html
    """
    #  QGeoMappingManagerEnginePrivate::QGeoMappingManagerEnginePrivate()
    self._noteCreation(
        QGeoMappingManagerEnginePrivate, lambda: Rituals.callFrom(
            'QtLocation', 'ritual_ZN31QGeoMappingManagerEnginePrivateC1Ev',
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
