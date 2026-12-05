"""
QGrpcChannelOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcchanneloptions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QMultiHash
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView, QDebug
  from ..QtNetwork import QSslConfiguration
  from . import QGrpcSerializationFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QDebug = WAIT['QDebug']
  QGrpcSerializationFormat = WAIT['QGrpcSerializationFormat']
  QSslConfiguration = WAIT['QSslConfiguration']


class QGrpcChannelOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcChannelOptions: a plain Python object standing
  in front of one C++ QGrpcChannelOptions.

  C++ hands a QGrpcChannelOptions around as a copy, so every C++
  QGrpcChannelOptions behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGrpcChannelOptions that has a ritual and that
  Python can call so far, 23 names in all: 'swap', 'deadlineTimeout',
  'setDeadlineTimeout', 'metadata', 'setMetadata', 'addMetadata',
  'filterServerMetadata', 'setFilterServerMetadata',
  'maximumReceiveMessageSize', 'setMaximumReceiveMessageSize',
  'requestCompression', 'setRequestCompression',
  'supportedCompressionAlgorithms', 'acceptedCompressionAlgorithms',
  'setAcceptedCompressionAlgorithms', 'serializationFormat',
  'setSerializationFormat', 'sslConfiguration', 'setSslConfiguration',
  '__eq__', '__ne__', '__rlshift__', 'd_func'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcChannelOptions::~QGrpcChannelOptions()': the destructor:
    Python removes its C++ QGrpcChannelOptions by it, and has no other use
    for it.
  - Qt's 'QGrpcChannelOptions &QGrpcChannelOptions::operator=(const
    QGrpcChannelOptions &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QGrpcChannelOptions::QGrpcChannelOptions(QGrpcChannelOptions
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::operator=(QGrpcChannelOptions &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QGrpcChannelOptions::operator QVariant() const': an
    operator Python has no name for.
  - Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setMetadata(QHash<QByteArray, QByteArray>
    &&metadata)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setMetadata(QMultiHash<QByteArray, QByteArray>
    &&metadata)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setMetadata(std::initializer_list<std::
    pair<QByteArray, QByteArray>> list)': takes a type Python has no way to
    hand over yet.
  - Qt's 'const QGrpcChannelOptionsPrivate *QGrpcChannelOptions::d_func()
    const': takes in Python what 'QGrpcChannelOptionsPrivate
    *QGrpcChannelOptions::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 40 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QGrpcChannelOptions is created at the first use, not by
    'QGrpcChannelOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGrpcChannelOptions back gives a copy the ritual made
    for Python, in a new cute QGrpcChannelOptions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def supportedCompressionAlgorithms() -> QtGrpc.CompressionAlgorithms:
    """
    Calls Qt's 'QtGrpc::CompressionAlgorithms
    QGrpcChannelOptions::supportedCompressionAlgorithms()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html

    Returns
    -------

    QtGrpc.CompressionAlgorithms
      The value standing for the combination Qt gave back.
    """
    #  QtGrpc::CompressionAlgorithms
    #      QGrpcChannelOptions::supportedCompressionAlgorithms()
    return QtGrpc.CompressionAlgorithms(Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN19QGrpcChannelOptions30supportedCompressionAlgorithmsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcChannelOptions'

  #  Qt's '~QGrpcChannelOptions()'. Naming it makes this a value class:
  #  Python owns every C++ QGrpcChannelOptions behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QGrpcChannelOptionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def deadlineTimeout(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<std::chrono::milliseconds>
    QGrpcChannelOptions::deadlineTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#deadlineTimeout

    Returns
    -------

    Optional[int]
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says. None where Qt gave back
      none.
    """
    #  std::optional<std::chrono::milliseconds>
    #      QGrpcChannelOptions::deadlineTimeout() const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions15deadlineTimeoutEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload()
  def metadata(self) -> QHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QHash<QByteArray, QByteArray>
    &QGrpcChannelOptions::metadata() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcchanneloptions.html#metadata

    Returns
    -------

    QHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QByteArray, QByteArray> &QGrpcChannelOptions::metadata()
    #      const
    address = self.uglySide.call(
        'ritual_ZNKR19QGrpcChannelOptions8metadataEv',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteOwning(address)

  @overload(WAIT['QtGrpc.MultiValue_t'])
  def metadata(
      self,
      tag: QtGrpc.MultiValue_t,
  ) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcChannelOptions::metadata(QtGrpc::MultiValue_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcchanneloptions.html#metadata

    Parameters
    ----------

    tag : QtGrpc.MultiValue_t
      Passed on as a value: Qt reads the C++ QtGrpc::MultiValue_t, which
      stays Python's own.

    Returns
    -------

    QMultiHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QMultiHash<QByteArray, QByteArray>
    #      &QGrpcChannelOptions::metadata(QtGrpc::MultiValue_t a0) const
    address = self.uglySide.call(
        'ritual_ZNKR19QGrpcChannelOptions8metadataEN6QtGrpc12MultiValue_tE',
        self._valueOf(tag),
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def filterServerMetadata(self) -> Optional[bool]:
    """
    Calls Qt's 'std::optional<bool>
    QGrpcChannelOptions::filterServerMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#filterServerMetadata

    Returns
    -------

    Optional[bool]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<bool> QGrpcChannelOptions::filterServerMetadata() const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions20filterServerMetadataEv',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  def maximumReceiveMessageSize(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64>
    QGrpcChannelOptions::maximumReceiveMessageSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#maximumReceiveMessageSize

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64>
    #      QGrpcChannelOptions::maximumReceiveMessageSize() const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions25maximumReceiveMessageSizeEv',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def requestCompression(self) -> Optional[QtGrpc.CompressionAlgorithm]:
    """
    Calls Qt's 'std::optional<QtGrpc::CompressionAlgorithm>
    QGrpcChannelOptions::requestCompression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#requestCompression

    Returns
    -------

    Optional[QtGrpc.CompressionAlgorithm]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGrpc.CompressionAlgorithm(number)' gives. None where Qt gave back
      none.
    """
    #  std::optional<QtGrpc::CompressionAlgorithm>
    #      QGrpcChannelOptions::requestCompression() const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions18requestCompressionEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QtGrpc.CompressionAlgorithm(found)

  def acceptedCompressionAlgorithms(self) -> QtGrpc.CompressionAlgorithms:
    """
    Calls Qt's 'QtGrpc::CompressionAlgorithms
    QGrpcChannelOptions::acceptedCompressionAlgorithms() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html

    Returns
    -------

    QtGrpc.CompressionAlgorithms
      The value standing for the combination Qt gave back.
    """
    #  QtGrpc::CompressionAlgorithms
    #      QGrpcChannelOptions::acceptedCompressionAlgorithms() const
    return QtGrpc.CompressionAlgorithms(self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions29acceptedCompressionAlgorithmsEv',
    ))

  def serializationFormat(self) -> QGrpcSerializationFormat:
    """
    Calls Qt's 'QGrpcSerializationFormat
    QGrpcChannelOptions::serializationFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#serializationFormat

    Returns
    -------

    QGrpcSerializationFormat
      A new cute QGrpcSerializationFormat around the copy Qt gave back.
      Python owns it.
    """
    #  QGrpcSerializationFormat QGrpcChannelOptions::serializationFormat()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions19serializationFormatEv',
    )
    from . import QGrpcSerializationFormat
    return QGrpcSerializationFormat._cuteOwning(address)

  def sslConfiguration(self) -> Optional[QSslConfiguration]:
    """
    Calls Qt's 'std::optional<QSslConfiguration>
    QGrpcChannelOptions::sslConfiguration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#sslConfiguration

    Returns
    -------

    Optional[QSslConfiguration]
      A new cute QSslConfiguration around the copy Qt gave back. Python owns
      it. None where Qt gave back none.
    """
    #  std::optional<QSslConfiguration>
    #      QGrpcChannelOptions::sslConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK19QGrpcChannelOptions16sslConfigurationEv',
    )
    if address is None:
      return None
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setDeadlineTimeout(
      self,
      timeout: int,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setDeadlineTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setDeadlineTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setDeadlineTimeout(std::chrono::milliseconds
    #      timeout)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions18setDeadlineTimeoutENSt6chrono8dura'
        'tionIlSt5ratioILl1ELl1000EEEE',
        timeout,
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QHash[QByteArray, QByteArray])
  def setMetadata(
      self,
      metadata: QHash[QByteArray, QByteArray],
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions &QGrpcChannelOptions::setMetadata(const
    QHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setMetadata

    Parameters
    ----------

    metadata : QHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::setMetadata(const
    #      QHash<QByteArray, QByteArray> &metadata)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions11setMetadataERK5QHashI10QByteArrayS'
        '1_E',
        self._valueOf(metadata),
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QMultiHash[QByteArray, QByteArray])
  def setMetadata(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions &QGrpcChannelOptions::setMetadata(const
    QMultiHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setMetadata

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::setMetadata(const
    #      QMultiHash<QByteArray, QByteArray> &metadata)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions11setMetadataERK10QMultiHashI10QByte'
        'ArrayS1_E',
        self._valueOf(metadata),
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(bool)
  def setFilterServerMetadata(
      self,
      value: bool,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setFilterServerMetadata(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setFilterServerMetadata

    Parameters
    ----------

    value : bool
      Passed on as it is.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::setFilterServerMetadata(bool
    #      value)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions23setFilterServerMetadataEb', value,
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(int)
  def setMaximumReceiveMessageSize(
      self,
      size: int,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setMaximumReceiveMessageSize(quint64 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setMaximumReceiveMessageSize(quint64 size)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions28setMaximumReceiveMessageSizeEy',
        size,
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QtGrpc.CompressionAlgorithm)
  def setRequestCompression(
      self,
      algorithm: QtGrpc.CompressionAlgorithm,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setRequestCompression(QtGrpc::CompressionAlgorithm
    algorithm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setRequestCompression

    Parameters
    ----------

    algorithm : QtGrpc.CompressionAlgorithm
      Passed on as its number.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setRequestCompression(QtGrpc::
    #      CompressionAlgorithm algorithm)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions21setRequestCompressionEN6QtGrpc20Co'
        'mpressionAlgorithmE',
        algorithm.value,
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QtGrpc.CompressionAlgorithms)
  def setAcceptedCompressionAlgorithms(
      self,
      algorithms: QtGrpc.CompressionAlgorithms,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setAcceptedCompressionAlgorithms(QtGrpc::
    CompressionAlgorithms algorithms)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html

    Parameters
    ----------

    algorithms : QtGrpc.CompressionAlgorithms
      Passed on as its number.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setAcceptedCompressionAlgorithms(QtGrpc::
    #      CompressionAlgorithms algorithms)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions32setAcceptedCompressionAlgorithmsE6'
        'QFlagsIN6QtGrpc20CompressionAlgorithmEE',
        algorithms.value,
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QGrpcSerializationFormat)
  def setSerializationFormat(
      self,
      format: QGrpcSerializationFormat,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setSerializationFormat(const
    QGrpcSerializationFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setSerializationFormat

    Parameters
    ----------

    format : QGrpcSerializationFormat
      Passed on as a value: Qt reads the C++ QGrpcSerializationFormat, which
      stays Python's own.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::setSerializationFormat(const
    #      QGrpcSerializationFormat &format)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions22setSerializationFormatERK24QGrpcSe'
        'rializationFormat',
        self._valueOf(format),
    )
    return QGrpcChannelOptions._cuteAt(address)

  @overload(QSslConfiguration)
  def setSslConfiguration(
      self,
      sslConfiguration: QSslConfiguration,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::setSslConfiguration(const QSslConfiguration
    &sslConfiguration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#setSslConfiguration

    Parameters
    ----------

    sslConfiguration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::setSslConfiguration(const
    #      QSslConfiguration &sslConfiguration)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions19setSslConfigurationERK17QSslConfig'
        'uration',
        self._valueOf(sslConfiguration),
    )
    return QGrpcChannelOptions._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGrpcChannelOptions:
    """
    Gives a new QGrpcChannelOptions made by Qt's copy constructor: a C++
    QGrpcChannelOptions of its own, which Python owns, holding what this one
    holds.
    """
    return QGrpcChannelOptions(self)

  def __deepcopy__(self, memo: dict) -> QGrpcChannelOptions:
    """As '__copy__': C++ copies a QGrpcChannelOptions whole."""
    return QGrpcChannelOptions(self)

  @overload(THIS)
  def __eq__(self, rhs: QGrpcChannelOptions) -> bool:
    """
    Calls Qt's 'bool operator==(const QGrpcChannelOptions &lhs, const
    QGrpcChannelOptions &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#operator==

    Parameters
    ----------

    rhs : QGrpcChannelOptions
      Passed on as a value: Qt reads the C++ QGrpcChannelOptions, which stays
      Python's own.
    """
    #  bool operator==(const QGrpcChannelOptions &lhs, const
    #      QGrpcChannelOptions &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZeqRK19QGrpcChannelOptionsS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QGrpcChannelOptions) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGrpcChannelOptions &lhs, const
    QGrpcChannelOptions &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#operator!=

    Parameters
    ----------

    rhs : QGrpcChannelOptions
      Passed on as a value: Qt reads the C++ QGrpcChannelOptions, which stays
      Python's own.
    """
    #  bool operator!=(const QGrpcChannelOptions &lhs, const
    #      QGrpcChannelOptions &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZneRK19QGrpcChannelOptionsS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, debug: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug debug, const QGrpcChannelOptions
    &chOpts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#operator<<

    Parameters
    ----------

    debug : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug debug, const QGrpcChannelOptions &chOpts)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_Zls6QDebugRK19QGrpcChannelOptions',
        CuteMixin._valueOf(debug), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    'QGrpcChannelOptions::QGrpcChannelOptions()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#QGrpcChannelOptions
    """
    #  QGrpcChannelOptions::QGrpcChannelOptions()
    self._noteCreation(QGrpcChannelOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN19QGrpcChannelOptionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGrpcChannelOptions) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcChannelOptions::QGrpcChannelOptions(const QGrpcChannelOptions
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#QGrpcChannelOptions

    Parameters
    ----------

    other : QGrpcChannelOptions
      Passed on as a value: Qt reads the C++ QGrpcChannelOptions, which stays
      Python's own.
    """
    #  QGrpcChannelOptions::QGrpcChannelOptions(const QGrpcChannelOptions
    #      &other)
    self._noteCreation(QGrpcChannelOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN19QGrpcChannelOptionsC1ERKS_',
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

  @overload(THIS)
  def swap(self, other: QGrpcChannelOptions) -> None:
    """
    Calls Qt's 'void QGrpcChannelOptions::swap(QGrpcChannelOptions &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcchanneloptions.html#swap

    Parameters
    ----------

    other : QGrpcChannelOptions
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcChannelOptions::swap(QGrpcChannelOptions &other)
    self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions4swapERS_', self._addressOf(other),
    )

  @overload(QByteArrayView, QByteArrayView)
  def addMetadata(
      self,
      key: QByteArrayView,
      value: QByteArrayView,
  ) -> Optional[QGrpcChannelOptions]:
    """
    Calls Qt's 'QGrpcChannelOptions
    &QGrpcChannelOptions::addMetadata(QByteArrayView key, QByteArrayView
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcchanneloptions.html#addMetadata

    Parameters
    ----------

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QGrpcChannelOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcChannelOptions &QGrpcChannelOptions::addMetadata(QByteArrayView
    #      key, QByteArrayView value)
    address = self.uglySide.call(
        'ritual_ZN19QGrpcChannelOptions11addMetadataE14QByteArrayViewS0_',
        self._valueOf(key), self._valueOf(value),
    )
    return QGrpcChannelOptions._cuteAt(address)

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QGrpcChannelOptionsPrivate *QGrpcChannelOptions::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcchanneloptions.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QGrpcChannelOptionsPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QGrpcChannelOptionsPrivate *QGrpcChannelOptions::d_func()
    return self.uglySide.call('ritual_ZN19QGrpcChannelOptions6d_funcEv')
