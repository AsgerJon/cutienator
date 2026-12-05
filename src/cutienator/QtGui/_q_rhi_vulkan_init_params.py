"""
QRhiVulkanInitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QRhiInitParams

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiVulkanInitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiVulkanInitParams: a plain Python object standing
  in front of one C++ QRhiVulkanInitParams.

  It is built on the cute 'QRhiInitParams', as Qt's QRhiVulkanInitParams is
  built on Qt's QRhiInitParams, and has everything that class has.

  C++ hands a QRhiVulkanInitParams around as a copy, so every C++
  QRhiVulkanInitParams behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiVulkanInitParams that has a ritual and that
  Python can call so far, 2 names in all: 'preferredInstanceExtensions',
  'preferredExtensionsForImportedDevice'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QRhiVulkanInitParams that
  Python can read are attributes, 3 in all: 'inst', 'window',
  'deviceExtensions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiVulkanInitParams::~QRhiVulkanInitParams()': the destructor:
    Python removes its C++ QRhiVulkanInitParams by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiVulkanInitParams is created at the first use, not by
    'QRhiVulkanInitParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkanInitParams back gives a copy the ritual
    made for Python, in a new cute QRhiVulkanInitParams.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def preferredInstanceExtensions() -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList
    QRhiVulkanInitParams::preferredInstanceExtensions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkaninitparams.html

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QRhiVulkanInitParams::preferredInstanceExtensions()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QRhiVulkanInitParams27preferredInstanceExtensionsEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def preferredExtensionsForImportedDevice() -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList
    QRhiVulkanInitParams::preferredExtensionsForImportedDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkaninitparams.html

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList
    #      QRhiVulkanInitParams::preferredExtensionsForImportedDevice()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN20QRhiVulkanInitParams36preferredExtensionsForImportedDev'
        'iceEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanInitParams'

  #  Qt's '~QRhiVulkanInitParams()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiVulkanInitParams behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRhiVulkanInitParamsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVulkanInitParams, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  inst = Field()
  window = Field()
  deviceExtensions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance * QRhiVulkanInitParams::inst'.
    """
    #  reads the data member QVulkanInstance * QRhiVulkanInitParams::inst
    address = self.uglySide.call('ritual_get_20QRhiVulkanInitParams4inst')
    from . import QVulkanInstance
    return QVulkanInstance._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QRhiVulkanInitParams::window'.
    """
    #  reads the data member QWindow * QRhiVulkanInitParams::window
    address = self.uglySide.call('ritual_get_20QRhiVulkanInitParams6window')
    from . import QWindow
    return QWindow._cuteAt(address)

  @deviceExtensions.GET
  def _getDeviceExtensions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QRhiVulkanInitParams::deviceExtensions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRhiVulkanInitParams. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArrayList
    #      QRhiVulkanInitParams::deviceExtensions
    address = self.uglySide.call(
        'ritual_get_20QRhiVulkanInitParams16deviceExtensions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.SET
  def _setInst(self, value: QVulkanInstance) -> None:
    """
    Writes Qt's data member 'QVulkanInstance * QRhiVulkanInitParams::inst'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVulkanInstance
    if not isinstance(value, (QVulkanInstance, NoneType)):
      raise TypeException('inst', value, QVulkanInstance, NoneType)
    #  writes the data member QVulkanInstance * QRhiVulkanInitParams::inst
    self.uglySide.call(
        'ritual_set_20QRhiVulkanInitParams4inst', self._addressOf(value),
    )

  @window.SET
  def _setWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QRhiVulkanInitParams::window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('window', value, QWindow, NoneType)
    #  writes the data member QWindow * QRhiVulkanInitParams::window
    self.uglySide.call(
        'ritual_set_20QRhiVulkanInitParams6window', self._addressOf(value),
    )

  @deviceExtensions.SET
  def _setDeviceExtensions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QRhiVulkanInitParams::deviceExtensions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('deviceExtensions', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QRhiVulkanInitParams::deviceExtensions
    self.uglySide.call(
        'ritual_set_20QRhiVulkanInitParams16deviceExtensions',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanInitParams:
    """
    Gives a new QRhiVulkanInitParams made by Qt's copy constructor: a C++
    QRhiVulkanInitParams of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiVulkanInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanInitParams:
    """As '__copy__': C++ copies a QRhiVulkanInitParams whole."""
    return QRhiVulkanInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanInitParams::QRhiVulkanInitParams()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkaninitparams.html#QRhiVulkanInitParams
    """
    #  QRhiVulkanInitParams::QRhiVulkanInitParams()
    self._noteCreation(QRhiVulkanInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QRhiVulkanInitParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVulkanInitParams) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanInitParams::QRhiVulkanInitParams(const QRhiVulkanInitParams
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkaninitparams.html#QRhiVulkanInitParams

    Parameters
    ----------

    other : QRhiVulkanInitParams
      Passed on as a value: Qt reads the C++ QRhiVulkanInitParams, which
      stays Python's own.
    """
    #  QRhiVulkanInitParams::QRhiVulkanInitParams(const QRhiVulkanInitParams
    #      &other)
    self._noteCreation(QRhiVulkanInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QRhiVulkanInitParamsC1ERKS_',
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
