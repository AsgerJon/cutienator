"""
Qt3DRender::GraphicsApiFilterData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qgraphicsapifilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::GraphicsApiFilterData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList
from . import Qt3DRender


class GraphicsApiFilterData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::GraphicsApiFilterData: a plain Python
  object standing in front of one C++ Qt3DRender::GraphicsApiFilterData.

  C++ hands a Qt3DRender::GraphicsApiFilterData around as a copy, so every
  C++ Qt3DRender::GraphicsApiFilterData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::GraphicsApiFilterData that has a ritual
  and that Python can call so far, 4 names in all: 'toString', '__eq__',
  '__ne__', '__lt__'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DRender::GraphicsApiFilterData that Python can
  read are attributes, 6 in all: 'm_api', 'm_profile', 'm_minor', 'm_major',
  'm_extensions', 'm_vendor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::GraphicsApiFilterData::~GraphicsApiFilterData()': the
    destructor: Python removes its C++ Qt3DRender::GraphicsApiFilterData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::GraphicsApiFilterData is created at the first use,
    not by 'Qt3DRender::GraphicsApiFilterData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::GraphicsApiFilterData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::GraphicsApiFilterData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::GraphicsApiFilterData'

  #  Qt's '~Qt3DRender::GraphicsApiFilterData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::GraphicsApiFilterData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender21GraphicsApiFilterDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::GraphicsApiFilterData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_api = Field()
  m_profile = Field()
  m_minor = Field()
  m_major = Field()
  m_extensions = Field()
  m_vendor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_api.GET
  def _getM_api(self) -> Qt3DRender.QGraphicsApiFilter.Api:
    """
    Reads Qt's data member 'Qt3DRender::QGraphicsApiFilter::Api
    Qt3DRender::GraphicsApiFilterData::m_api'.
    """
    #  reads the data member QGraphicsApiFilter::Api
    #      Qt3DRender::GraphicsApiFilterData::m_api
    return Qt3DRender.QGraphicsApiFilter.Api(self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData5m_api',
    ))

  @m_profile.GET
  def _getM_profile(self) -> Qt3DRender.QGraphicsApiFilter.OpenGLProfile:
    """
    Reads Qt's data member 'Qt3DRender::QGraphicsApiFilter::OpenGLProfile
    Qt3DRender::GraphicsApiFilterData::m_profile'.
    """
    #  reads the data member QGraphicsApiFilter::OpenGLProfile
    #      Qt3DRender::GraphicsApiFilterData::m_profile
    return Qt3DRender.QGraphicsApiFilter.OpenGLProfile(self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData9m_profile',
    ))

  @m_minor.GET
  def _getM_minor(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::GraphicsApiFilterData::m_minor'.
    """
    #  reads the data member int Qt3DRender::GraphicsApiFilterData::m_minor
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData7m_minor',
    )

  @m_major.GET
  def _getM_major(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::GraphicsApiFilterData::m_major'.
    """
    #  reads the data member int Qt3DRender::GraphicsApiFilterData::m_major
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData7m_major',
    )

  @m_extensions.GET
  def _getM_extensions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    Qt3DRender::GraphicsApiFilterData::m_extensions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::GraphicsApiFilterData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      Qt3DRender::GraphicsApiFilterData::m_extensions
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData12m_extensions',
    )
    return QStringList._cuteInside(address, self)

  @m_vendor.GET
  def _getM_vendor(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::GraphicsApiFilterData::m_vendor'.
    """
    #  reads the data member QString
    #      Qt3DRender::GraphicsApiFilterData::m_vendor
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21GraphicsApiFilterData8m_vendor',
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::GraphicsApiFilterData::toString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::GraphicsApiFilterData::toString() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender21GraphicsApiFilterData8toStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_api.SET
  def _setM_api(self, value: Qt3DRender.QGraphicsApiFilter.Api) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGraphicsApiFilter::Api
    Qt3DRender::GraphicsApiFilterData::m_api'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QGraphicsApiFilter.Api):
      raise TypeException('m_api', value, Qt3DRender.QGraphicsApiFilter.Api)
    #  writes the data member QGraphicsApiFilter::Api
    #      Qt3DRender::GraphicsApiFilterData::m_api
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData5m_api', value.value,
    )

  @m_profile.SET
  def _setM_profile(
      self,
      value: Qt3DRender.QGraphicsApiFilter.OpenGLProfile,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGraphicsApiFilter::OpenGLProfile
    Qt3DRender::GraphicsApiFilterData::m_profile'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QGraphicsApiFilter.OpenGLProfile):
      raise TypeException(
          'm_profile', value, Qt3DRender.QGraphicsApiFilter.OpenGLProfile)
    #  writes the data member QGraphicsApiFilter::OpenGLProfile
    #      Qt3DRender::GraphicsApiFilterData::m_profile
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData9m_profile',
        value.value,
    )

  @m_minor.SET
  def _setM_minor(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::GraphicsApiFilterData::m_minor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minor', value, int)
    #  writes the data member int Qt3DRender::GraphicsApiFilterData::m_minor
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData7m_minor', value,
    )

  @m_major.SET
  def _setM_major(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::GraphicsApiFilterData::m_major'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_major', value, int)
    #  writes the data member int Qt3DRender::GraphicsApiFilterData::m_major
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData7m_major', value,
    )

  @m_extensions.SET
  def _setM_extensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    Qt3DRender::GraphicsApiFilterData::m_extensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_extensions', value, QStringList)
    #  writes the data member QStringList
    #      Qt3DRender::GraphicsApiFilterData::m_extensions
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData12m_extensions',
        self._valueOf(value),
    )

  @m_vendor.SET
  def _setM_vendor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::GraphicsApiFilterData::m_vendor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_vendor', value, str)
    #  writes the data member QString
    #      Qt3DRender::GraphicsApiFilterData::m_vendor
    self.uglySide.call(
        'ritual_set_10Qt3DRender21GraphicsApiFilterData8m_vendor', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GraphicsApiFilterData:
    """
    Gives a new Qt3DRender::GraphicsApiFilterData made by Qt's copy
    constructor: a C++ Qt3DRender::GraphicsApiFilterData of its own, which
    Python owns, holding what this one holds.
    """
    return GraphicsApiFilterData(self)

  def __deepcopy__(self, memo: dict) -> GraphicsApiFilterData:
    """As '__copy__': C++ copies a Qt3DRender::GraphicsApiFilterData whole."""
    return GraphicsApiFilterData(self)

  @overload(THIS)
  def __eq__(self, other: GraphicsApiFilterData) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::GraphicsApiFilterData::operator==(const
    GraphicsApiFilterData &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html#operator==

    Parameters
    ----------

    other : GraphicsApiFilterData
      Passed on as a value: Qt reads the C++
      Qt3DRender::GraphicsApiFilterData, which stays Python's own.
    """
    #  bool Qt3DRender::GraphicsApiFilterData::operator==(const
    #      GraphicsApiFilterData &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender21GraphicsApiFilterDataeqERKS0_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: GraphicsApiFilterData) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::GraphicsApiFilterData::operator!=(const
    GraphicsApiFilterData &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html#operator!=

    Parameters
    ----------

    other : GraphicsApiFilterData
      Passed on as a value: Qt reads the C++
      Qt3DRender::GraphicsApiFilterData, which stays Python's own.
    """
    #  bool Qt3DRender::GraphicsApiFilterData::operator!=(const
    #      GraphicsApiFilterData &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender21GraphicsApiFilterDataneERKS0_',
        self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, other: GraphicsApiFilterData) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::GraphicsApiFilterData::operator<(const
    GraphicsApiFilterData &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html#operator<

    Parameters
    ----------

    other : GraphicsApiFilterData
      Passed on as a value: Qt reads the C++
      Qt3DRender::GraphicsApiFilterData, which stays Python's own.
    """
    #  bool Qt3DRender::GraphicsApiFilterData::operator<(const
    #      GraphicsApiFilterData &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender21GraphicsApiFilterDataltERKS0_',
        self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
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
    'Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html
    """
    #  Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData()
    self._noteCreation(GraphicsApiFilterData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21GraphicsApiFilterDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GraphicsApiFilterData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData(const
    Qt3DRender::GraphicsApiFilterData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-graphicsapifilterdata.html

    Parameters
    ----------

    other : GraphicsApiFilterData
      Passed on as a value: Qt reads the C++
      Qt3DRender::GraphicsApiFilterData, which stays Python's own.
    """
    #  Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData(const
    #      Qt3DRender::GraphicsApiFilterData &other)
    self._noteCreation(GraphicsApiFilterData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21GraphicsApiFilterDataC1ERKS0_',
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
