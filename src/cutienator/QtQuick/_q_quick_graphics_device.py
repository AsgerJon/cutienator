"""
QQuickGraphicsDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qquickgraphicsdevice.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext, QRhi, QRhiAdapter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QRhi = WAIT['QRhi']
  QRhiAdapter = WAIT['QRhiAdapter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphicsDevice(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickGraphicsDevice: a plain Python object standing
  in front of one C++ QQuickGraphicsDevice.

  C++ hands a QQuickGraphicsDevice around as a copy, so every C++
  QQuickGraphicsDevice behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickGraphicsDevice that has a ritual and that
  Python can call so far, 8 names in all: 'isNull', 'fromOpenGLContext',
  'fromDeviceAndCommandQueue', 'fromPhysicalDevice', 'fromDeviceObjects',
  'fromRhi', 'fromRhiAdapter', 'detach'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickGraphicsDevice that
  Python can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickGraphicsDevice::~QQuickGraphicsDevice()': the destructor:
    Python removes its C++ QQuickGraphicsDevice by it, and has no other use
    for it.
  - Qt's 'QQuickGraphicsDevice &QQuickGraphicsDevice::operator=(const
    QQuickGraphicsDevice &other)': assignment: Python binds a name and has no
    operator for it.

  What to expect
  --------------

  - The C++ QQuickGraphicsDevice is created at the first use, not by
    'QQuickGraphicsDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickGraphicsDevice back gives a copy the ritual
    made for Python, in a new cute QQuickGraphicsDevice.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def fromOpenGLContext(
      context: Optional[QOpenGLContext],
  ) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice
    QQuickGraphicsDevice::fromOpenGLContext(QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#fromOpenGLContext

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice
    #      QQuickGraphicsDevice::fromOpenGLContext(QOpenGLContext *context)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickGraphicsDevice17fromOpenGLContextEP14QOpenGLConte'
        'xt',
        CuteMixin._addressOf(context),
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  @staticmethod
  @overload(int, int)
  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def fromDeviceAndCommandQueue(
      device: Optional[int],
      commandQueue: Optional[int],
  ) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice
    QQuickGraphicsDevice::fromDeviceAndCommandQueue(MTLDevice *device,
    MTLCommandQueue *commandQueue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html

    Parameters
    ----------

    device : Optional[int]
      The address of a 'MTLDevice', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    commandQueue : Optional[int]
      The address of a 'MTLCommandQueue', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice
    #      QQuickGraphicsDevice::fromDeviceAndCommandQueue(MTLDevice *device,
    #      MTLCommandQueue *commandQueue)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickGraphicsDevice25fromDeviceAndCommandQueueEP9MTLDe'
        'viceP15MTLCommandQueue',
        device, commandQueue,
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def fromPhysicalDevice(
      physicalDevice: Optional[int],
  ) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice
    QQuickGraphicsDevice::fromPhysicalDevice(VkPhysicalDevice
    physicalDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#fromPhysicalDevice

    Parameters
    ----------

    physicalDevice : Optional[int]
      The address of a 'struct VkPhysicalDevice_T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice
    #      QQuickGraphicsDevice::fromPhysicalDevice(VkPhysicalDevice
    #      physicalDevice)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickGraphicsDevice18fromPhysicalDeviceEP18VkPhysicalD'
        'evice_T',
        physicalDevice,
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  @staticmethod
  @overload(int, int, int)
  @overload(int, NoneType, int)
  @overload(NoneType, int, int)
  @overload(NoneType, NoneType, int)
  @overload(int, int, int, int)
  @overload(int, NoneType, int, int)
  @overload(NoneType, int, int, int)
  @overload(NoneType, NoneType, int, int)
  def fromDeviceObjects(
      physicalDevice: Optional[int],
      device: Optional[int],
      queueFamilyIndex: int,
      queueIndex: int = 0,
  ) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice
    QQuickGraphicsDevice::fromDeviceObjects(VkPhysicalDevice physicalDevice,
    VkDevice device, int queueFamilyIndex, int queueIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#fromDeviceObjects

    Parameters
    ----------

    physicalDevice : Optional[int]
      The address of a 'struct VkPhysicalDevice_T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    device : Optional[int]
      The address of a 'struct VkDevice_T', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    queueFamilyIndex : int
      Passed on as it is.

    queueIndex : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice
    #      QQuickGraphicsDevice::fromDeviceObjects(VkPhysicalDevice
    #      physicalDevice, VkDevice device, int queueFamilyIndex, int
    #      queueIndex)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickGraphicsDevice17fromDeviceObjectsEP18VkPhysicalDe'
        'vice_TP10VkDevice_Tii',
        physicalDevice, device, queueFamilyIndex, queueIndex,
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  @staticmethod
  @overload(QRhi)
  @overload(NoneType)
  def fromRhi(rhi: Optional[QRhi]) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice QQuickGraphicsDevice::fromRhi(QRhi
    *rhi)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphicsdevice.html#fromRhi

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice QQuickGraphicsDevice::fromRhi(QRhi *rhi)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickGraphicsDevice7fromRhiEP4QRhi',
        CuteMixin._addressOf(rhi),
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  @staticmethod
  @overload(QRhiAdapter)
  @overload(NoneType)
  def fromRhiAdapter(adapter: Optional[QRhiAdapter]) -> QQuickGraphicsDevice:
    """
    Calls Qt's 'QQuickGraphicsDevice
    QQuickGraphicsDevice::fromRhiAdapter(QRhiAdapter *adapter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#fromRhiAdapter

    Parameters
    ----------

    adapter : Optional[QRhiAdapter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickGraphicsDevice
      A new cute QQuickGraphicsDevice around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGraphicsDevice QQuickGraphicsDevice::fromRhiAdapter(QRhiAdapter
    #      *adapter)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickGraphicsDevice14fromRhiAdapterEP11QRhiAdapter',
        CuteMixin._addressOf(adapter),
    )
    return QQuickGraphicsDevice._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphicsDevice'

  #  Qt's '~QQuickGraphicsDevice()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickGraphicsDevice behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQuickGraphicsDeviceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphicsDevice, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QQuickGraphicsDevicePrivate]:
    """
    Reads Qt's data member 'QQuickGraphicsDevicePrivate *
    QQuickGraphicsDevice::d'.
    """
    #  reads the data member QQuickGraphicsDevicePrivate *
    #      QQuickGraphicsDevice::d
    address = self.uglySide.call('ritual_get_20QQuickGraphicsDevice1d')
    from . import QQuickGraphicsDevicePrivate
    return QQuickGraphicsDevicePrivate._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphicsDevice::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphicsdevice.html#isNull
    """
    #  bool QQuickGraphicsDevice::isNull() const
    return self.uglySide.call('ritual_ZNK20QQuickGraphicsDevice6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QQuickGraphicsDevicePrivate) -> None:
    """
    Writes Qt's data member 'QQuickGraphicsDevicePrivate *
    QQuickGraphicsDevice::d'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickGraphicsDevicePrivate
    if not isinstance(value, (QQuickGraphicsDevicePrivate, NoneType)):
      raise TypeException('d', value, QQuickGraphicsDevicePrivate, NoneType)
    #  writes the data member QQuickGraphicsDevicePrivate *
    #      QQuickGraphicsDevice::d
    self.uglySide.call(
        'ritual_set_20QQuickGraphicsDevice1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickGraphicsDevice:
    """
    Gives a new QQuickGraphicsDevice made by Qt's copy constructor: a C++
    QQuickGraphicsDevice of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickGraphicsDevice(self)

  def __deepcopy__(self, memo: dict) -> QQuickGraphicsDevice:
    """As '__copy__': C++ copies a QQuickGraphicsDevice whole."""
    return QQuickGraphicsDevice(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphicsDevice::QQuickGraphicsDevice()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#QQuickGraphicsDevice
    """
    #  QQuickGraphicsDevice::QQuickGraphicsDevice()
    self._noteCreation(QQuickGraphicsDevice, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickGraphicsDeviceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickGraphicsDevice) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphicsDevice::QQuickGraphicsDevice(const QQuickGraphicsDevice
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphicsdevice.html#QQuickGraphicsDevice

    Parameters
    ----------

    other : QQuickGraphicsDevice
      Passed on as a value: Qt reads the C++ QQuickGraphicsDevice, which
      stays Python's own.
    """
    #  QQuickGraphicsDevice::QQuickGraphicsDevice(const QQuickGraphicsDevice
    #      &other)
    self._noteCreation(QQuickGraphicsDevice, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickGraphicsDeviceC1ERKS_',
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

  def detach(self) -> None:
    """
    Calls Qt's 'void QQuickGraphicsDevice::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphicsdevice.html#detach
    """
    #  void QQuickGraphicsDevice::detach()
    self.uglySide.call('ritual_ZN20QQuickGraphicsDevice6detachEv')
