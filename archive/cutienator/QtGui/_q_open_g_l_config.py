"""
QOpenGLConfig binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopengl_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QOpenGLConfig to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QJsonDocument, QVersionNumber
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonDocument = WAIT['QJsonDocument']
  QVersionNumber = WAIT['QVersionNumber']


class QOpenGLConfig(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLConfig: a plain Python object standing in
  front of one C++ QOpenGLConfig.

  C++ hands a QOpenGLConfig around as a copy, so every C++ QOpenGLConfig
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLConfig that has a ritual and that Python can
  call so far, 1 name in all: 'gpuFeatures'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLConfig::~QOpenGLConfig()': the destructor: Python removes
    its C++ QOpenGLConfig by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLConfig is created at the first use, not by
    'QOpenGLConfig(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLConfig back gives a copy the ritual made for
    Python, in a new cute QOpenGLConfig.
  """

  #  The classes Qt writes inside QOpenGLConfig, each a class in here as in
  #  C++.

  class Gpu(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLConfig::Gpu: a plain Python object standing
    in front of one C++ QOpenGLConfig::Gpu.

    C++ hands a QOpenGLConfig::Gpu around as a copy, so every C++
    QOpenGLConfig::Gpu behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QOpenGLConfig::Gpu that has a ritual and that
    Python can call so far, 5 names in all: 'isValid', 'equals',
    'fromDevice', 'fromGLVendor', 'fromContext'. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QOpenGLConfig::Gpu
    that Python can read are attributes, 5 in all: 'vendorId', 'deviceId',
    'driverVersion', 'driverDescription', 'glVendor'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLConfig::Gpu::~Gpu()': the destructor: Python removes its
      C++ QOpenGLConfig::Gpu by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QOpenGLConfig::Gpu is created at the first use, not by
      'QOpenGLConfig::Gpu(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLConfig::Gpu back gives a copy the ritual
      made for Python, in a new cute QOpenGLConfig::Gpu.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QVersionNumber = WAIT['QVersionNumber']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(int, int, QVersionNumber, QByteArray)
    def fromDevice(
        vendorId: int,
        deviceId: int,
        driverVersion: QVersionNumber,
        driverDescription: QByteArray,
    ) -> QOpenGLConfig.Gpu:
      """
      Calls Qt's 'Gpu QOpenGLConfig::Gpu::fromDevice(uint vendorId, uint
      deviceId, QVersionNumber driverVersion, const QByteArray
      &driverDescription)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglconfig-gpu.html#fromDevice

      Parameters
      ----------

      vendorId : int
        Passed on as it is.

      deviceId : int
        Passed on as it is.

      driverVersion : QVersionNumber
        Passed on as a value: Qt reads the C++ QVersionNumber, which stays
        Python's own.

      driverDescription : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      Returns
      -------

      QOpenGLConfig.Gpu
        A new cute QOpenGLConfig::Gpu around the copy Qt gave back. Python
        owns it.
      """
      #  Gpu QOpenGLConfig::Gpu::fromDevice(uint vendorId, uint deviceId,
      #      QVersionNumber driverVersion, const QByteArray
      #      &driverDescription)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN13QOpenGLConfig3Gpu10fromDeviceEjj14QVersionNumberRK10Q'
          'ByteArray',
          vendorId, deviceId, CuteMixin._valueOf(driverVersion),
          CuteMixin._valueOf(driverDescription),
      )
      return QOpenGLConfig.Gpu._cuteOwning(address)

    @staticmethod
    @overload(QByteArray)
    def fromGLVendor(glVendor: QByteArray) -> QOpenGLConfig.Gpu:
      """
      Calls Qt's 'Gpu QOpenGLConfig::Gpu::fromGLVendor(const QByteArray
      &glVendor)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglconfig-gpu.html#fromGLVendor

      Parameters
      ----------

      glVendor : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      Returns
      -------

      QOpenGLConfig.Gpu
        A new cute QOpenGLConfig::Gpu around the copy Qt gave back. Python
        owns it.
      """
      #  Gpu QOpenGLConfig::Gpu::fromGLVendor(const QByteArray &glVendor)
      address = Rituals.callFrom(
          'QtGui',
          'ritual_ZN13QOpenGLConfig3Gpu12fromGLVendorERK10QByteArray',
          CuteMixin._valueOf(glVendor),
      )
      return QOpenGLConfig.Gpu._cuteOwning(address)

    @staticmethod
    def fromContext() -> QOpenGLConfig.Gpu:
      """
      Calls Qt's 'Gpu QOpenGLConfig::Gpu::fromContext()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglconfig-gpu.html#fromContext

      Returns
      -------

      QOpenGLConfig.Gpu
        A new cute QOpenGLConfig::Gpu around the copy Qt gave back. Python
        owns it.
      """
      #  Gpu QOpenGLConfig::Gpu::fromContext()
      address = Rituals.callFrom(
          'QtGui', 'ritual_ZN13QOpenGLConfig3Gpu11fromContextEv',
      )
      return QOpenGLConfig.Gpu._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLConfig::Gpu'

    #  Qt's '~QOpenGLConfig::Gpu()'. Naming it makes this a value class:
    #  Python owns every C++ QOpenGLConfig::Gpu behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QOpenGLConfig3GpuD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLConfig::Gpu, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    vendorId = Field()
    deviceId = Field()
    driverVersion = Field()
    driverDescription = Field()
    glVendor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vendorId.GET
    def _getVendorId(self) -> int:
      """
      Reads Qt's data member 'uint QOpenGLConfig::Gpu::vendorId'.
      """
      #  reads the data member uint QOpenGLConfig::Gpu::vendorId
      return self.uglySide.call('ritual_get_13QOpenGLConfig3Gpu8vendorId')

    @deviceId.GET
    def _getDeviceId(self) -> int:
      """
      Reads Qt's data member 'uint QOpenGLConfig::Gpu::deviceId'.
      """
      #  reads the data member uint QOpenGLConfig::Gpu::deviceId
      return self.uglySide.call('ritual_get_13QOpenGLConfig3Gpu8deviceId')

    @driverVersion.GET
    def _getDriverVersion(self) -> QVersionNumber:
      """
      Reads Qt's data member 'QVersionNumber
      QOpenGLConfig::Gpu::driverVersion' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QOpenGLConfig::Gpu. It keeps this object alive while it is held.
      """
      #  reads the data member QVersionNumber
      #      QOpenGLConfig::Gpu::driverVersion
      address = self.uglySide.call(
          'ritual_get_13QOpenGLConfig3Gpu13driverVersion',
      )
      from ..QtCore import QVersionNumber
      return QVersionNumber._cuteInside(address, self)

    @driverDescription.GET
    def _getDriverDescription(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QOpenGLConfig::Gpu::driverDescription' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QOpenGLConfig::Gpu. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QOpenGLConfig::Gpu::driverDescription
      address = self.uglySide.call(
          'ritual_get_13QOpenGLConfig3Gpu17driverDescription',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @glVendor.GET
    def _getGlVendor(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QOpenGLConfig::Gpu::glVendor' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QOpenGLConfig::Gpu. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray QOpenGLConfig::Gpu::glVendor
      address = self.uglySide.call('ritual_get_13QOpenGLConfig3Gpu8glVendor')
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QOpenGLConfig::Gpu::isValid() const'.

      Qt's own words: https://doc.qt.io/qt-6/qopenglconfig-gpu.html#isValid
      """
      #  bool QOpenGLConfig::Gpu::isValid() const
      return self.uglySide.call('ritual_ZNK13QOpenGLConfig3Gpu7isValidEv')

    @overload(THIS)
    def equals(self, other: QOpenGLConfig.Gpu) -> bool:
      """
      Calls Qt's 'bool QOpenGLConfig::Gpu::equals(const Gpu &other) const'.

      Qt's own words: https://doc.qt.io/qt-6/qopenglconfig-gpu.html#equals

      Parameters
      ----------

      other : QOpenGLConfig.Gpu
        Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which
        stays Python's own.
      """
      #  bool QOpenGLConfig::Gpu::equals(const Gpu &other) const
      return self.uglySide.call(
          'ritual_ZNK13QOpenGLConfig3Gpu6equalsERKS0_', self._valueOf(other),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vendorId.SET
    def _setVendorId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QOpenGLConfig::Gpu::vendorId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vendorId', value, int)
      #  writes the data member uint QOpenGLConfig::Gpu::vendorId
      self.uglySide.call('ritual_set_13QOpenGLConfig3Gpu8vendorId', value)

    @deviceId.SET
    def _setDeviceId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QOpenGLConfig::Gpu::deviceId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('deviceId', value, int)
      #  writes the data member uint QOpenGLConfig::Gpu::deviceId
      self.uglySide.call('ritual_set_13QOpenGLConfig3Gpu8deviceId', value)

    @driverVersion.SET
    def _setDriverVersion(self, value: QVersionNumber) -> None:
      """
      Writes Qt's data member 'QVersionNumber
      QOpenGLConfig::Gpu::driverVersion'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QVersionNumber
      if not isinstance(value, QVersionNumber):
        raise TypeException('driverVersion', value, QVersionNumber)
      #  writes the data member QVersionNumber
      #      QOpenGLConfig::Gpu::driverVersion
      self.uglySide.call(
          'ritual_set_13QOpenGLConfig3Gpu13driverVersion',
          self._valueOf(value),
      )

    @driverDescription.SET
    def _setDriverDescription(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QOpenGLConfig::Gpu::driverDescription'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('driverDescription', value, QByteArray)
      #  writes the data member QByteArray
      #      QOpenGLConfig::Gpu::driverDescription
      self.uglySide.call(
          'ritual_set_13QOpenGLConfig3Gpu17driverDescription',
          self._valueOf(value),
      )

    @glVendor.SET
    def _setGlVendor(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QOpenGLConfig::Gpu::glVendor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('glVendor', value, QByteArray)
      #  writes the data member QByteArray QOpenGLConfig::Gpu::glVendor
      self.uglySide.call(
          'ritual_set_13QOpenGLConfig3Gpu8glVendor', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Gpu:
      """
      Gives a new QOpenGLConfig::Gpu made by Qt's copy constructor: a C++
      QOpenGLConfig::Gpu of its own, which Python owns, holding what this one
      holds.
      """
      return QOpenGLConfig.Gpu(self)

    def __deepcopy__(self, memo: dict) -> Gpu:
      """As '__copy__': C++ copies a QOpenGLConfig::Gpu whole."""
      return QOpenGLConfig.Gpu(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QOpenGLConfig::Gpu::Gpu()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qopenglconfig-gpu.html#Gpu
      """
      #  QOpenGLConfig::Gpu::Gpu()
      self._noteCreation(QOpenGLConfig.Gpu, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QOpenGLConfig3GpuC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QOpenGLConfig.Gpu) -> None:
      """
      Notes what was given, for Qt's 'QOpenGLConfig::Gpu::Gpu(const
      QOpenGLConfig::Gpu &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qopenglconfig-gpu.html#Gpu

      Parameters
      ----------

      other : QOpenGLConfig.Gpu
        Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which
        stays Python's own.
      """
      #  QOpenGLConfig::Gpu::Gpu(const QOpenGLConfig::Gpu &other)
      self._noteCreation(QOpenGLConfig.Gpu, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QOpenGLConfig3GpuC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Gpu, str, QVersionNumber, str, QJsonDocument)
  def gpuFeatures(
      gpu: Gpu,
      osName: str,
      kernelVersion: QVersionNumber,
      osVersion: str,
      doc: QJsonDocument,
  ) -> QSet[str]:
    """
    Calls Qt's 'QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu,
    const QString &osName, const QVersionNumber &kernelVersion, const QString
    &osVersion, const QJsonDocument &doc)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#gpuFeatures

    Parameters
    ----------

    gpu : Gpu
      Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which stays
      Python's own.

    osName : str
      Passed on as it is: a QString is made of it for the call.

    kernelVersion : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.

    osVersion : str
      Passed on as it is: a QString is made of it for the call.

    doc : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu, const QString
    #      &osName, const QVersionNumber &kernelVersion, const QString
    #      &osVersion, const QJsonDocument &doc)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QOpenGLConfig11gpuFeaturesERKNS_3GpuERK7QStringRK14QVer'
        'sionNumberS5_RK13QJsonDocument',
        CuteMixin._valueOf(gpu), osName, CuteMixin._valueOf(kernelVersion),
        osVersion, CuteMixin._valueOf(doc),
    )
    return QSet[str]._cuteOwning(address)

  @staticmethod
  @overload(Gpu, str, QVersionNumber, str, str)
  def gpuFeatures(
      gpu: Gpu,
      osName: str,
      kernelVersion: QVersionNumber,
      osVersion: str,
      fileName: str,
  ) -> QSet[str]:
    """
    Calls Qt's 'QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu,
    const QString &osName, const QVersionNumber &kernelVersion, const QString
    &osVersion, const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#gpuFeatures

    Parameters
    ----------

    gpu : Gpu
      Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which stays
      Python's own.

    osName : str
      Passed on as it is: a QString is made of it for the call.

    kernelVersion : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.

    osVersion : str
      Passed on as it is: a QString is made of it for the call.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu, const QString
    #      &osName, const QVersionNumber &kernelVersion, const QString
    #      &osVersion, const QString &fileName)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QOpenGLConfig11gpuFeaturesERKNS_3GpuERK7QStringRK14QVer'
        'sionNumberS5_S5_',
        CuteMixin._valueOf(gpu), osName, CuteMixin._valueOf(kernelVersion),
        osVersion, fileName,
    )
    return QSet[str]._cuteOwning(address)

  @staticmethod
  @overload(Gpu, QJsonDocument)
  def gpuFeatures(gpu: Gpu, doc: QJsonDocument) -> QSet[str]:
    """
    Calls Qt's 'QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu,
    const QJsonDocument &doc)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#gpuFeatures

    Parameters
    ----------

    gpu : Gpu
      Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which stays
      Python's own.

    doc : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu, const
    #      QJsonDocument &doc)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QOpenGLConfig11gpuFeaturesERKNS_3GpuERK13QJsonDocument',
        CuteMixin._valueOf(gpu), CuteMixin._valueOf(doc),
    )
    return QSet[str]._cuteOwning(address)

  @staticmethod
  @overload(Gpu, str)
  def gpuFeatures(gpu: Gpu, fileName: str) -> QSet[str]:
    """
    Calls Qt's 'QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu,
    const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#gpuFeatures

    Parameters
    ----------

    gpu : Gpu
      Passed on as a value: Qt reads the C++ QOpenGLConfig::Gpu, which stays
      Python's own.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QString> QOpenGLConfig::gpuFeatures(const Gpu &gpu, const QString
    #      &fileName)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QOpenGLConfig11gpuFeaturesERKNS_3GpuERK7QString',
        CuteMixin._valueOf(gpu), fileName,
    )
    return QSet[str]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLConfig'

  #  Qt's '~QOpenGLConfig()'. Naming it makes this a value class: Python owns
  #  every C++ QOpenGLConfig behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QOpenGLConfigD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLConfig:
    """
    Gives a new QOpenGLConfig made by Qt's copy constructor: a C++
    QOpenGLConfig of its own, which Python owns, holding what this one holds.
    """
    return QOpenGLConfig(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLConfig:
    """As '__copy__': C++ copies a QOpenGLConfig whole."""
    return QOpenGLConfig(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLConfig::QOpenGLConfig()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#QOpenGLConfig
    """
    #  QOpenGLConfig::QOpenGLConfig()
    self._noteCreation(QOpenGLConfig, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QOpenGLConfigC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLConfig) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLConfig::QOpenGLConfig(const
    QOpenGLConfig &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglconfig.html#QOpenGLConfig

    Parameters
    ----------

    other : QOpenGLConfig
      Passed on as a value: Qt reads the C++ QOpenGLConfig, which stays
      Python's own.
    """
    #  QOpenGLConfig::QOpenGLConfig(const QOpenGLConfig &other)
    self._noteCreation(QOpenGLConfig, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QOpenGLConfigC1ERKS_', self._valueOf(other),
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
