"""
Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractPhysicalDeviceBackendNodePrivate(Qt3DCore.QBackendNodePrivate):
  """
  The cute side of Qt's Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate:
  a plain Python object standing in front of one C++
  Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate.

  It is built on the cute 'Qt3DCore::QBackendNodePrivate', as Qt's
  Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate is built on Qt's
  Qt3DCore::QBackendNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate
  that has a ritual and that Python can call so far, 5 names in all:
  'q_func', 'addAxisSetting', 'removeAxisSetting', 'getOrCreateFilter',
  'getAxisSetting'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate
  that Python can read are attributes, 4 in all: 'm_currentAxisSettingIds',
  'm_axisSettings', 'm_axisFilters', 'm_inputAspect'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractPhysicalDeviceBackendNode
    *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::q_func() const':
    takes in Python what 'QAbstractPhysicalDeviceBackendNode
    *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate is created
    at the first use, not by
    'Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate'

  #  A C++ Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate Python makes
  #  is of a Cute++ class, in which Python can take functions over. This
  #  ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAbstractPhysicalDeviceBackendNodePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_currentAxisSettingIds = Field()
  m_axisSettings = Field()
  m_axisFilters = Field()
  m_inputAspect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentAxisSettingIds.GET
  def _getM_currentAxisSettingIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_currentAxisSettingIds'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_currentAxisSettingIds
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate23'
        'm_currentAxisSettingIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_axisSettings.GET
  def _getM_axisSettings(self) -> QList[Qt3DInput.Input.AxisIdSetting]:
    """
    Reads Qt's data member 'QList<Qt3DInput::Input::AxisIdSetting>
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_axisSettings' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<Input::AxisIdSetting>
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_axisSettings
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate14'
        'm_axisSettings',
    )
    return QList[Qt3DInput.Input.AxisIdSetting]._cuteInside(address, self)

  @m_axisFilters.GET
  def _getM_axisFilters(self) -> QList[Qt3DInput.Input.AxisIdFilter]:
    """
    Reads Qt's data member 'QList<Qt3DInput::Input::AxisIdFilter>
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_axisFilters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<Input::AxisIdFilter>
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_axisFilters
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate13'
        'm_axisFilters',
    )
    return QList[Qt3DInput.Input.AxisIdFilter]._cuteInside(address, self)

  @m_inputAspect.GET
  def _getM_inputAspect(self) -> Optional[Qt3DInput.QInputAspect]:
    """
    Reads Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_inputAspect'.
    """
    #  reads the data member QInputAspect *
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_inputAspect
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate13'
        'm_inputAspect',
    )
    return Qt3DInput.QInputAspect._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def getAxisSetting(
      self,
      axisSettingId: Qt3DCore.QNodeId,
  ) -> Optional[Qt3DInput.Input.AxisSetting]:
    """
    Calls Qt's 'Input::AxisSetting
    *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::getAxisSetting(
    Qt3DCore::QNodeId axisSettingId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Parameters
    ----------

    axisSettingId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DInput.Input.AxisSetting]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Input::AxisSetting
    #      *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      getAxisSetting(Qt3DCore::QNodeId axisSettingId) const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate14g'
        'etAxisSettingEN8Qt3DCore7QNodeIdE',
        self._valueOf(axisSettingId),
    )
    return Qt3DInput.Input.AxisSetting._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentAxisSettingIds.SET
  def _setM_currentAxisSettingIds(
      self,
      value: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_currentAxisSettingIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_currentAxisSettingIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_currentAxisSettingIds
    self.uglySide.call(
        'ritual_set_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate23'
        'm_currentAxisSettingIds',
        self._valueOf(value),
    )

  @m_axisSettings.SET
  def _setM_axisSettings(
      self,
      value: QList[Qt3DInput.Input.AxisIdSetting],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::Input::AxisIdSetting>
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_axisSettings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.Input.AxisIdSetting](value)
    if not isinstance(value, QList[Qt3DInput.Input.AxisIdSetting]):
      raise TypeException(
          'm_axisSettings', value, QList[Qt3DInput.Input.AxisIdSetting])
    #  writes the data member QList<Input::AxisIdSetting>
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_axisSettings
    self.uglySide.call(
        'ritual_set_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate14'
        'm_axisSettings',
        self._valueOf(value),
    )

  @m_axisFilters.SET
  def _setM_axisFilters(
      self,
      value: QList[Qt3DInput.Input.AxisIdFilter],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::Input::AxisIdFilter>
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_axisFilters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.Input.AxisIdFilter](value)
    if not isinstance(value, QList[Qt3DInput.Input.AxisIdFilter]):
      raise TypeException(
          'm_axisFilters', value, QList[Qt3DInput.Input.AxisIdFilter])
    #  writes the data member QList<Input::AxisIdFilter>
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_axisFilters
    self.uglySide.call(
        'ritual_set_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate13'
        'm_axisFilters',
        self._valueOf(value),
    )

  @m_inputAspect.SET
  def _setM_inputAspect(self, value: Qt3DInput.QInputAspect) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::m_inputAspect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputAspect, NoneType)):
      raise TypeException(
          'm_inputAspect', value, Qt3DInput.QInputAspect, NoneType)
    #  writes the data member QInputAspect *
    #      Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      m_inputAspect
    self.uglySide.call(
        'ritual_set_9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate13'
        'm_inputAspect',
        self._addressOf(value),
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
  @overload(Qt3DCore.QBackendNode.Mode)
  def __init__(
      self,
      mode: Qt3DCore.QBackendNode.Mode = Qt3DCore.QBackendNode.Mode.ReadOnly,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    QAbstractPhysicalDeviceBackendNodePrivate(Qt3DCore::QBackendNode::Mode
    mode)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Parameters
    ----------

    mode : Qt3DCore.QBackendNode.Mode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt3DCore.QBackendNode.Mode.ReadOnly.
    """
    #  Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      QAbstractPhysicalDeviceBackendNodePrivate(Qt3DCore::
    #      QBackendNode::Mode mode)
    self._noteCreation(
        QAbstractPhysicalDeviceBackendNodePrivate, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate'
            'C1EN8Qt3DCore12QBackendNode4ModeE',
            mode.value,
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

  def q_func(self) -> Optional[Qt3DInput.QAbstractPhysicalDeviceBackendNode]:
    """
    Calls Qt's 'QAbstractPhysicalDeviceBackendNode
    *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Returns
    -------

    Optional[Qt3DInput.QAbstractPhysicalDeviceBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractPhysicalDeviceBackendNode
    #      *Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate6q_f'
        'uncEv',
    )
    return Qt3DInput.QAbstractPhysicalDeviceBackendNode._cuteAt(address)

  @overload(int, WAIT['Qt3DCore.QNodeId'])
  def addAxisSetting(
      self,
      axisIdentifier: int,
      axisSettingId: Qt3DCore.QNodeId,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::addAxisSetting(int
    axisIdentifier, Qt3DCore::QNodeId axisSettingId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Parameters
    ----------

    axisIdentifier : int
      Passed on as it is.

    axisSettingId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      addAxisSetting(int axisIdentifier, Qt3DCore::QNodeId
    #      axisSettingId)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate14ad'
        'dAxisSettingEiN8Qt3DCore7QNodeIdE',
        axisIdentifier, self._valueOf(axisSettingId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeAxisSetting(self, axisSettingsId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::removeAxisSetting(
    Qt3DCore::QNodeId axisSettingsId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Parameters
    ----------

    axisSettingsId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      removeAxisSetting(Qt3DCore::QNodeId axisSettingsId)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate17re'
        'moveAxisSettingEN8Qt3DCore7QNodeIdE',
        self._valueOf(axisSettingsId),
    )

  @overload(int)
  def getOrCreateFilter(
      self,
      axisIdentifier: int,
  ) -> Optional[Qt3DInput.Input.MovingAverage]:
    """
    Calls Qt's 'Input::MovingAverage
    &Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::getOrCreateFilter(
    int axisIdentifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldevicebackendnodeprivate.html

    Parameters
    ----------

    axisIdentifier : int
      Passed on as it is.

    Returns
    -------

    Optional[Qt3DInput.Input.MovingAverage]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  Input::MovingAverage
    #      &Qt3DInput::QAbstractPhysicalDeviceBackendNodePrivate::
    #      getOrCreateFilter(int axisIdentifier)
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput41QAbstractPhysicalDeviceBackendNodePrivate17ge'
        'tOrCreateFilterEi',
        axisIdentifier,
    )
    return Qt3DInput.Input.MovingAverage._cuteAt(address)
