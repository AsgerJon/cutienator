"""
QInputDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qinputdevice.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteDeviceList' and 'devices', written by hand on 2026-12-07 and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QList, QMetaObject, QRect
  from . import QInputDevicePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QInputDevicePrivate = WAIT['QInputDevicePrivate']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInputDevice(QObject):
  """
  The cute side of Qt's QInputDevice: a plain Python object standing in front
  of one C++ QInputDevice.

  It is built on the cute 'QObject', as Qt's QInputDevice is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QInputDevice that has a ritual and that Python can
  call so far, 16 names in all: 'metaObject', 'tr', 'd_func', 'name', 'type',
  'capabilities', 'hasCapability', 'systemId', 'seatName',
  'availableVirtualGeometry', 'seatNames', 'devices', 'primaryKeyboard',
  '__eq__', 'availableVirtualGeometryChanged', 'capabilitiesChanged'. It can
  be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QInputDevice::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QInputDevice::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QInputDevicePrivate *QInputDevice::d_func() const': takes in
    Python what 'QInputDevicePrivate *QInputDevice::d_func()' takes.
  - Qt's 'QInputDevice::~QInputDevice()': the destructor: Python never
    removes a C++ QInputDevice.

  What has no ritual
  ------------------

  6 of the 29 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QInputDevice is created at the first use, not by
    'QInputDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QInputDevice.
  - Qt tells when it has removed the C++ QInputDevice. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - 'devices' gives a cute 'QList[QInputDevice]', which is Qt's
    QList<const QInputDevice *>: its elements are the devices Qt keeps.
  """

  #  The enums Qt writes inside QInputDevice, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Capability(CuteFlags, scoped=True):
    """
    The flags enum 'QInputDevice::Capability' of Qt, with the 16 names Qt
    gives in it. Qt names the type of its combinations
    'QInputDevice::Capabilities'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    NULL = 0x0
    Position = 0x1
    Area = 0x2
    Pressure = 0x4
    Velocity = 0x8
    NormalizedPosition = 0x20
    MouseEmulation = 0x40
    PixelScroll = 0x80
    Scroll = 0x100
    Hover = 0x200
    Rotation = 0x400
    XTilt = 0x800
    YTilt = 0x1000
    TangentialPressure = 0x2000
    ZPosition = 0x4000
    All = 0x7fffffff

  Capabilities = Capability

  class DeviceType(CuteFlags, scoped=True):
    """
    The flags enum 'QInputDevice::DeviceType' of Qt, with the 9 names Qt
    gives in it. Qt names the type of its combinations
    'QInputDevice::DeviceTypes'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    Unknown = 0x0
    Mouse = 0x1
    TouchScreen = 0x2
    TouchPad = 0x4
    Puck = 0x8
    Stylus = 0x10
    Airbrush = 0x20
    Keyboard = 0x1000
    AllDevices = 0x7fffffff

  DeviceTypes = DeviceType

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QInputDevice::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QInputDevice::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDevice2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def seatNames() -> QStringList:
    """
    Calls Qt's 'QStringList QInputDevice::seatNames()'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#seatNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QInputDevice::seatNames()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDevice9seatNamesEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(str)
  def primaryKeyboard(seatName: str = '') -> Optional[QInputDevice]:
    """
    Calls Qt's 'const QInputDevice *QInputDevice::primaryKeyboard(const
    QString &seatName)'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#primaryKeyboard

    Parameters
    ----------

    seatName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Optional[QInputDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QInputDevice *QInputDevice::primaryKeyboard(const QString
    #      &seatName)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDevice15primaryKeyboardERK7QString',
        seatName,
    )
    return QInputDevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInputDevice'
  #  The signals Qt declares in QInputDevice, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('availableVirtualGeometryChanged', 'capabilitiesChanged')

  #  What C++ makes a QInputDevice of, unasked, where a QInputDevice is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QInputDevice is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QInputDevice Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QInputDevice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QInputDevice::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QInputDevice::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QInputDevice10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QInputDevice::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QInputDevice::name() const
    return self.uglySide.call('ritual_ZNK12QInputDevice4nameEv')

  def type(self) -> DeviceType:
    """
    Calls Qt's 'DeviceType QInputDevice::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#type

    Returns
    -------

    DeviceType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DeviceType(number)'
      gives.
    """
    #  DeviceType QInputDevice::type() const
    return QInputDevice.DeviceType(self.uglySide.call(
        'ritual_ZNK12QInputDevice4typeEv',
    ))

  def capabilities(self) -> Capabilities:
    """
    Calls Qt's 'Capabilities QInputDevice::capabilities() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#capabilities

    Returns
    -------

    Capabilities
      The value standing for the combination Qt gave back.
    """
    #  Capabilities QInputDevice::capabilities() const
    return QInputDevice.Capabilities(self.uglySide.call(
        'ritual_ZNK12QInputDevice12capabilitiesEv',
    ))

  @overload(Capability)
  def hasCapability(self, cap: Capability) -> bool:
    """
    Calls Qt's 'bool QInputDevice::hasCapability(Capability cap) const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#hasCapability

    Parameters
    ----------

    cap : Capability
      Passed on as its number.
    """
    #  bool QInputDevice::hasCapability(Capability cap) const
    return self.uglySide.call(
        'ritual_ZNK12QInputDevice13hasCapabilityENS_10CapabilityE',
        cap.value,
    )

  def systemId(self) -> int:
    """
    Calls Qt's 'qint64 QInputDevice::systemId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#systemId
    """
    #  qint64 QInputDevice::systemId() const
    return self.uglySide.call('ritual_ZNK12QInputDevice8systemIdEv')

  def seatName(self) -> str:
    """
    Calls Qt's 'QString QInputDevice::seatName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#seatName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QInputDevice::seatName() const
    return self.uglySide.call('ritual_ZNK12QInputDevice8seatNameEv')

  def availableVirtualGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QInputDevice::availableVirtualGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevice.html#availableVirtualGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QInputDevice::availableVirtualGeometry() const
    address = self.uglySide.call(
        'ritual_ZNK12QInputDevice24availableVirtualGeometryEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __eq__(self, other: QInputDevice) -> bool:
    """
    Calls Qt's 'bool QInputDevice::operator==(const QInputDevice &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#operator==

    Parameters
    ----------

    other : QInputDevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QInputDevice::operator==(const QInputDevice &other) const
    return self.uglySide.call(
        'ritual_ZNK12QInputDeviceeqERKS_', self._addressOf(other),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QInputDevice::QInputDevice(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#QInputDevice

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QInputDevice::QInputDevice(QObject *parent)
    self._noteCreation(QInputDevice, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDeviceC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(str, int, DeviceType)
  @overload(str, int, DeviceType, str)
  @overload(str, int, DeviceType, str, QObject)
  @overload(str, int, DeviceType, str, NoneType)
  def __init__(
      self,
      name: str,
      systemId: int,
      type: DeviceType,
      seatName: str = '',
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QInputDevice::QInputDevice(const QString
    &name, qint64 systemId, DeviceType type, const QString &seatName, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#QInputDevice

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    systemId : int
      Passed on as it is.

    type : DeviceType
      Passed on as its number.

    seatName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QInputDevice::QInputDevice(const QString &name, qint64 systemId,
    #      DeviceType type, const QString &seatName, QObject *parent)
    self._noteCreation(QInputDevice, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QInputDeviceC1ERK7QStringxNS_10DeviceTypeES2_P7QObject',
        name, systemId, type.value, seatName, self._addressOf(parent,
        'QObject'),
    ))

  @overload(QInputDevicePrivate, QObject)
  @overload(QInputDevicePrivate, NoneType)
  def __init__(
      self,
      d: QInputDevicePrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QInputDevice::QInputDevice(QInputDevicePrivate &d, QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#QInputDevice

    Parameters
    ----------

    d : QInputDevicePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QInputDevice::QInputDevice(QInputDevicePrivate &d, QObject *parent)
    self._noteCreation(QInputDevice, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDeviceC1ER19QInputDevicePrivateP7QObject',
        self._addressOf(d), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QInputDevicePrivate]:
    """
    Calls Qt's 'QInputDevicePrivate *QInputDevice::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#d_func

    Returns
    -------

    Optional[QInputDevicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputDevicePrivate *QInputDevice::d_func()
    address = self.uglySide.call('ritual_ZN12QInputDevice6d_funcEv')
    from . import QInputDevicePrivate
    return QInputDevicePrivate._cuteAt(address)

  @overload(QRect)
  def availableVirtualGeometryChanged(self, area: QRect) -> None:
    """
    Calls Qt's 'void QInputDevice::availableVirtualGeometryChanged(QRect
    area)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevice.html#availableVirtualGeometryChanged

    Parameters
    ----------

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QInputDevice::availableVirtualGeometryChanged(QRect area)
    self.uglySide.call(
        'ritual_ZN12QInputDevice31availableVirtualGeometryChangedE5QRect',
        self._valueOf(area),
    )

  @overload(Capabilities)
  def capabilitiesChanged(self, capabilities: Capabilities) -> None:
    """
    Calls Qt's 'void QInputDevice::capabilitiesChanged(Capabilities
    capabilities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevice.html#capabilitiesChanged

    Parameters
    ----------

    capabilities : Capabilities
      Passed on as its number.
    """
    #  void QInputDevice::capabilitiesChanged(Capabilities capabilities)
    self.uglySide.call(
        'ritual_ZN12QInputDevice19capabilitiesChangedE6QFlagsINS_10Capabili'
        'tyEE',
        capabilities.value,
    )

  @staticmethod
  def devices() -> QList[QInputDevice]:
    """
    Calls Qt's 'QList<const QInputDevice *> QInputDevice::devices()': every
    input device Qt knows of, its keyboards, mice, touch screens and
    tablets. Written by hand: the cute list 'QList[QInputDevice]' is Qt's
    QList<const QInputDevice *>, whose rituals are written by hand (see
    '_cuteDeviceList').

    Qt's own words: https://doc.qt.io/qt-6/qinputdevice.html#devices

    Returns
    -------

    QList[QInputDevice]
      A new cute list around the copy Qt gave back. Python owns the list,
      and Qt the devices it holds: each element is the cute object
      standing for one, as 'primaryKeyboard' gives it.
    """
    kind = QInputDevice._cuteDeviceList()
    #  QList<const QInputDevice *> QInputDevice::devices()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QInputDevice7devicesEv',
    )
    return kind._cuteOwning(address)

  @staticmethod
  def _cuteDeviceList() -> type:
    """
    Gives the cute 'QList[QInputDevice]', Qt's QList<const QInputDevice
    *>, completing it first with its rituals, written by hand on
    2026-12-07 in the ritual file of QInputDevice: RitualGenerator's
    ListExpert writes none for a list of objects Qt hands out as const.
    An element crosses as the address of the device. Called at the end of
    this file, and by 'devices', so that the list is complete wherever the
    end of the file is not there.
    """
    from ..QtCore import QList
    tag = 'const_QInputDevice_ptr'
    return QList.createSpecialization(
        QInputDevice, 'address',
        make='ritual_cute_list_make_%s' % tag,
        add='ritual_cute_list_add_%s' % tag,
        size='ritual_cute_list_size_%s' % tag,
        at='ritual_cute_list_at_%s' % tag,
        drop='ritual_drop_QInputDevice__QList_const_QInputDevice',
    )


#  Qt's 'QList<const QInputDevice *>': the list of QInputDevice, which
#  'QList[QInputDevice]' gives. It is completed here, by hand on 2026-12-07,
#  so that there is one as soon as there can be a QInputDevice.
QInputDevice._cuteDeviceList()
