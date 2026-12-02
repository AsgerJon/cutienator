"""
QtPipeWire::QAudioDevices binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qpipewire_audiodevices_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtPipeWire::QAudioDevices to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject
from . import QPlatformAudioDevices

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QLatin1String
  from . import QAudioDevice, QAudioFormat, QPlatformAudioSink
  from . import QPlatformAudioSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioFormat = WAIT['QAudioFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioDevices(QPlatformAudioDevices):
  """
  The cute side of Qt's QtPipeWire::QAudioDevices: a plain Python object
  standing in front of one C++ QtPipeWire::QAudioDevices.

  It is built on the cute 'QPlatformAudioDevices', as Qt's
  QtPipeWire::QAudioDevices is built on Qt's QPlatformAudioDevices, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtPipeWire::QAudioDevices that has a ritual and that
  Python can call so far, 6 names in all: 'findAudioInputs',
  'findAudioOutputs', 'createAudioSource', 'createAudioSink', 'backendName',
  'hasCallbackApi'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QtPipeWire::QAudioDevices that Python can read are attributes, 2 in all:
  'm_sourceDeviceList', 'm_sinkDeviceList'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPipeWire::QAudioDevices::~QAudioDevices()': the destructor:
    Python never removes a C++ QtPipeWire::QAudioDevices.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QtPipeWire::QAudioDevices is created at the first use, not by
    'QtPipeWire::QAudioDevices(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPipeWire::QAudioDevices.
  - Qt tells when it has removed the C++ QtPipeWire::QAudioDevices. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtPipeWire::QAudioDevices that has no cute function
    yet, '__init__', 'isSupported', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPipeWire::QAudioDevices'

  #  A C++ QtPipeWire::QAudioDevices Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtPipeWire_QAudioDevices'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPipeWire::QAudioDevices, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sourceDeviceList = Field()
  m_sinkDeviceList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceDeviceList.GET
  def _getM_sourceDeviceList(self) -> QList[QAudioDevice]:
    """
    Reads Qt's data member 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::m_sourceDeviceList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtPipeWire::QAudioDevices. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAudioDevice>
    #      QtPipeWire::QAudioDevices::m_sourceDeviceList
    address = self.uglySide.call(
        'ritual_get_10QtPipeWire13QAudioDevices18m_sourceDeviceList',
    )
    from . import QAudioDevice
    return QList[QAudioDevice]._cuteInside(address, self)

  @m_sinkDeviceList.GET
  def _getM_sinkDeviceList(self) -> QList[QAudioDevice]:
    """
    Reads Qt's data member 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::m_sinkDeviceList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtPipeWire::QAudioDevices. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAudioDevice>
    #      QtPipeWire::QAudioDevices::m_sinkDeviceList
    address = self.uglySide.call(
        'ritual_get_10QtPipeWire13QAudioDevices16m_sinkDeviceList',
    )
    from . import QAudioDevice
    return QList[QAudioDevice]._cuteInside(address, self)

  def findAudioInputs(self) -> QList[QAudioDevice]:
    """
    Calls Qt's 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::findAudioInputs() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#findAudioInputs

    Returns
    -------

    QList[QAudioDevice]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioInputs() const
    ritual = 'ritual_ZNK10QtPipeWire13QAudioDevices15findAudioInputsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QtPipeWire13QAudioDevices15findAudioInputsEv'
    address = self.uglySide.call(ritual)
    from . import QAudioDevice
    return QList[QAudioDevice]._cuteOwning(address)

  def findAudioOutputs(self) -> QList[QAudioDevice]:
    """
    Calls Qt's 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::findAudioOutputs() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#findAudioOutputs

    Returns
    -------

    QList[QAudioDevice]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioOutputs()
    #      const
    ritual = 'ritual_ZNK10QtPipeWire13QAudioDevices16findAudioOutputsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QtPipeWire13QAudioDevices16findAudioOutputsEv')
    address = self.uglySide.call(ritual)
    from . import QAudioDevice
    return QList[QAudioDevice]._cuteOwning(address)

  def backendName(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1String QtPipeWire::QAudioDevices::backendName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#backendName

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1String QtPipeWire::QAudioDevices::backendName() const
    ritual = 'ritual_ZNK10QtPipeWire13QAudioDevices11backendNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QtPipeWire13QAudioDevices11backendNameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  def hasCallbackApi(self) -> bool:
    """
    Calls Qt's 'bool QtPipeWire::QAudioDevices::hasCallbackApi() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#hasCallbackApi
    """
    #  bool QtPipeWire::QAudioDevices::hasCallbackApi() const
    ritual = 'ritual_ZNK10QtPipeWire13QAudioDevices14hasCallbackApiEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QtPipeWire13QAudioDevices14hasCallbackApiEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceDeviceList.SET
  def _setM_sourceDeviceList(self, value: QList[QAudioDevice]) -> None:
    """
    Writes Qt's data member 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::m_sourceDeviceList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if isinstance(value, (list, tuple)):
      value = QList[QAudioDevice](value)
    if not isinstance(value, QList[QAudioDevice]):
      raise TypeException('m_sourceDeviceList', value, QList[QAudioDevice])
    #  writes the data member QList<QAudioDevice>
    #      QtPipeWire::QAudioDevices::m_sourceDeviceList
    self.uglySide.call(
        'ritual_set_10QtPipeWire13QAudioDevices18m_sourceDeviceList',
        self._valueOf(value),
    )

  @m_sinkDeviceList.SET
  def _setM_sinkDeviceList(self, value: QList[QAudioDevice]) -> None:
    """
    Writes Qt's data member 'QList<QAudioDevice>
    QtPipeWire::QAudioDevices::m_sinkDeviceList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if isinstance(value, (list, tuple)):
      value = QList[QAudioDevice](value)
    if not isinstance(value, QList[QAudioDevice]):
      raise TypeException('m_sinkDeviceList', value, QList[QAudioDevice])
    #  writes the data member QList<QAudioDevice>
    #      QtPipeWire::QAudioDevices::m_sinkDeviceList
    self.uglySide.call(
        'ritual_set_10QtPipeWire13QAudioDevices16m_sinkDeviceList',
        self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtPipeWire::QAudioDevices::QAudioDevices()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QAudioDeviceMonitor'.
    """
    raise NotImplementedError(
        "'QtPipeWire.QAudioDevices.__init__' has no cute function yet. Qt's "
        "'QtPipeWire::QAudioDevices::QAudioDevices()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QAudioDeviceMonitor'.")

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

  @overload(QAudioDevice, QAudioFormat, QObject)
  @overload(QAudioDevice, QAudioFormat, NoneType)
  def createAudioSource(
      self,
      device: QAudioDevice,
      format: QAudioFormat,
      parent: Optional[QObject],
  ) -> Optional[QPlatformAudioSource]:
    """
    Calls Qt's 'QPlatformAudioSource
    *QtPipeWire::QAudioDevices::createAudioSource(const QAudioDevice &a0,
    const QAudioFormat &a1, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#createAudioSource

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformAudioSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioSource
    #      *QtPipeWire::QAudioDevices::createAudioSource(const QAudioDevice
    #      &a0, const QAudioFormat &a1, QObject *parent)
    address = self.uglySide.call(
        'ritual_ZN10QtPipeWire13QAudioDevices17createAudioSourceERK12QAudio'
        'DeviceRK12QAudioFormatP7QObject',
        self._valueOf(device), self._valueOf(format), self._addressOf(parent,
        'QObject'),
    )
    from . import QPlatformAudioSource
    return QPlatformAudioSource._cuteAt(address)

  @overload(QAudioDevice, QAudioFormat, QObject)
  @overload(QAudioDevice, QAudioFormat, NoneType)
  def createAudioSink(
      self,
      device: QAudioDevice,
      format: QAudioFormat,
      parent: Optional[QObject],
  ) -> Optional[QPlatformAudioSink]:
    """
    Calls Qt's 'QPlatformAudioSink
    *QtPipeWire::QAudioDevices::createAudioSink(const QAudioDevice &a0, const
    QAudioFormat &a1, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtpipewire-qaudiodevices.html#createAudioSink

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformAudioSink]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioSink *QtPipeWire::QAudioDevices::createAudioSink(const
    #      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
    address = self.uglySide.call(
        'ritual_ZN10QtPipeWire13QAudioDevices15createAudioSinkERK12QAudioDe'
        'viceRK12QAudioFormatP7QObject',
        self._valueOf(device), self._valueOf(format), self._addressOf(parent,
        'QObject'),
    )
    from . import QPlatformAudioSink
    return QPlatformAudioSink._cuteAt(address)

  @staticmethod
  def isSupported(*__, **_) -> Never:
    """
    Qt's 'bool QtPipeWire::QAudioDevices::isSupported()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QPipeWireInstance'.
    """
    raise NotImplementedError(
        "'QtPipeWire.QAudioDevices.isSupported' has no cute function yet. "
        "Qt's 'bool QtPipeWire::QAudioDevices::isSupported()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QPipeWireInstance'.")
