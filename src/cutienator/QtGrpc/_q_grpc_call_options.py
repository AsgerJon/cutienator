"""
QGrpcCallOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpccalloptions.h, Qt 6.12.0. Changes made here are lost.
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
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QDebug = WAIT['QDebug']


class QGrpcCallOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcCallOptions: a plain Python object standing in
  front of one C++ QGrpcCallOptions.

  C++ hands a QGrpcCallOptions around as a copy, so every C++
  QGrpcCallOptions behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGrpcCallOptions that has a ritual and that Python
  can call so far, 16 names in all: 'swap', 'deadlineTimeout',
  'setDeadlineTimeout', 'metadata', 'setMetadata', 'addMetadata',
  'filterServerMetadata', 'setFilterServerMetadata',
  'maximumReceiveMessageSize', 'setMaximumReceiveMessageSize',
  'requestCompression', 'setRequestCompression', '__eq__', '__ne__',
  '__rlshift__', 'd_func'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcCallOptions::~QGrpcCallOptions()': the destructor: Python
    removes its C++ QGrpcCallOptions by it, and has no other use for it.
  - Qt's 'QGrpcCallOptions &QGrpcCallOptions::operator=(const
    QGrpcCallOptions &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QGrpcCallOptions::QGrpcCallOptions(QGrpcCallOptions &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcCallOptions &QGrpcCallOptions::operator=(QGrpcCallOptions
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QGrpcCallOptions::operator QVariant() const': an operator
    Python has no name for.
  - Qt's 'QGrpcCallOptions &QGrpcCallOptions::setMetadata(QHash<QByteArray,
    QByteArray> &&metadata)': takes a type Python has no way to hand over
    yet.
  - Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setMetadata(QMultiHash<QByteArray, QByteArray>
    &&metadata)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setMetadata(std::initializer_list<std::
    pair<QByteArray, QByteArray>> list)': takes a type Python has no way to
    hand over yet.
  - Qt's 'const QGrpcCallOptionsPrivate *QGrpcCallOptions::d_func() const':
    takes in Python what 'QGrpcCallOptionsPrivate
    *QGrpcCallOptions::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 33 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QGrpcCallOptions is created at the first use, not by
    'QGrpcCallOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGrpcCallOptions back gives a copy the ritual made
    for Python, in a new cute QGrpcCallOptions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcCallOptions'

  #  Qt's '~QGrpcCallOptions()'. Naming it makes this a value class: Python
  #  owns every C++ QGrpcCallOptions behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QGrpcCallOptionsD1Ev'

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
    QGrpcCallOptions::deadlineTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#deadlineTimeout

    Returns
    -------

    Optional[int]
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says. None where Qt gave back
      none.
    """
    #  std::optional<std::chrono::milliseconds>
    #      QGrpcCallOptions::deadlineTimeout() const
    address = self.uglySide.call(
        'ritual_ZNK16QGrpcCallOptions15deadlineTimeoutEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload()
  def metadata(self) -> QHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QHash<QByteArray, QByteArray>
    &QGrpcCallOptions::metadata() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#metadata

    Returns
    -------

    QHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QByteArray, QByteArray> &QGrpcCallOptions::metadata()
    #      const
    address = self.uglySide.call('ritual_ZNKR16QGrpcCallOptions8metadataEv')
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteOwning(address)

  @overload(WAIT['QtGrpc.MultiValue_t'])
  def metadata(
      self,
      tag: QtGrpc.MultiValue_t,
  ) -> QMultiHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcCallOptions::metadata(QtGrpc::MultiValue_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#metadata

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
    #      &QGrpcCallOptions::metadata(QtGrpc::MultiValue_t a0) const
    address = self.uglySide.call(
        'ritual_ZNKR16QGrpcCallOptions8metadataEN6QtGrpc12MultiValue_tE',
        self._valueOf(tag),
    )
    from ..QtCore import QByteArray
    return QMultiHash[QByteArray, QByteArray]._cuteOwning(address)

  def filterServerMetadata(self) -> Optional[bool]:
    """
    Calls Qt's 'std::optional<bool> QGrpcCallOptions::filterServerMetadata()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#filterServerMetadata

    Returns
    -------

    Optional[bool]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<bool> QGrpcCallOptions::filterServerMetadata() const
    address = self.uglySide.call(
        'ritual_ZNK16QGrpcCallOptions20filterServerMetadataEv',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  def maximumReceiveMessageSize(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64>
    QGrpcCallOptions::maximumReceiveMessageSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#maximumReceiveMessageSize

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QGrpcCallOptions::maximumReceiveMessageSize()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QGrpcCallOptions25maximumReceiveMessageSizeEv',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def requestCompression(self) -> Optional[QtGrpc.CompressionAlgorithm]:
    """
    Calls Qt's 'std::optional<QtGrpc::CompressionAlgorithm>
    QGrpcCallOptions::requestCompression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#requestCompression

    Returns
    -------

    Optional[QtGrpc.CompressionAlgorithm]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGrpc.CompressionAlgorithm(number)' gives. None where Qt gave back
      none.
    """
    #  std::optional<QtGrpc::CompressionAlgorithm>
    #      QGrpcCallOptions::requestCompression() const
    address = self.uglySide.call(
        'ritual_ZNK16QGrpcCallOptions18requestCompressionEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QtGrpc.CompressionAlgorithm(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setDeadlineTimeout(self, timeout: int) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setDeadlineTimeout(std::chrono::milliseconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#setDeadlineTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions
    #      &QGrpcCallOptions::setDeadlineTimeout(std::chrono::milliseconds
    #      timeout)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions18setDeadlineTimeoutENSt6chrono8duratio'
        'nIlSt5ratioILl1ELl1000EEEE',
        timeout,
    )
    return QGrpcCallOptions._cuteAt(address)

  @overload(QHash[QByteArray, QByteArray])
  def setMetadata(
      self,
      metadata: QHash[QByteArray, QByteArray],
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions &QGrpcCallOptions::setMetadata(const
    QHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#setMetadata

    Parameters
    ----------

    metadata : QHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions &QGrpcCallOptions::setMetadata(const
    #      QHash<QByteArray, QByteArray> &metadata)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions11setMetadataERK5QHashI10QByteArrayS1_E',
        self._valueOf(metadata),
    )
    return QGrpcCallOptions._cuteAt(address)

  @overload(QMultiHash[QByteArray, QByteArray])
  def setMetadata(
      self,
      metadata: QMultiHash[QByteArray, QByteArray],
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions &QGrpcCallOptions::setMetadata(const
    QMultiHash<QByteArray, QByteArray> &metadata)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#setMetadata

    Parameters
    ----------

    metadata : QMultiHash[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions &QGrpcCallOptions::setMetadata(const
    #      QMultiHash<QByteArray, QByteArray> &metadata)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions11setMetadataERK10QMultiHashI10QByteArr'
        'ayS1_E',
        self._valueOf(metadata),
    )
    return QGrpcCallOptions._cuteAt(address)

  @overload(bool)
  def setFilterServerMetadata(
      self,
      value: bool,
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setFilterServerMetadata(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#setFilterServerMetadata

    Parameters
    ----------

    value : bool
      Passed on as it is.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions &QGrpcCallOptions::setFilterServerMetadata(bool
    #      value)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions23setFilterServerMetadataEb', value,
    )
    return QGrpcCallOptions._cuteAt(address)

  @overload(int)
  def setMaximumReceiveMessageSize(
      self,
      size: int,
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setMaximumReceiveMessageSize(quint64 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#setMaximumReceiveMessageSize

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions
    #      &QGrpcCallOptions::setMaximumReceiveMessageSize(quint64 size)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions28setMaximumReceiveMessageSizeEy', size,
    )
    return QGrpcCallOptions._cuteAt(address)

  @overload(QtGrpc.CompressionAlgorithm)
  def setRequestCompression(
      self,
      algorithm: QtGrpc.CompressionAlgorithm,
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::setRequestCompression(QtGrpc::CompressionAlgorithm
    algorithm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#setRequestCompression

    Parameters
    ----------

    algorithm : QtGrpc.CompressionAlgorithm
      Passed on as its number.

    Returns
    -------

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions &QGrpcCallOptions::setRequestCompression(QtGrpc::
    #      CompressionAlgorithm algorithm)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions21setRequestCompressionEN6QtGrpc20Compr'
        'essionAlgorithmE',
        algorithm.value,
    )
    return QGrpcCallOptions._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGrpcCallOptions:
    """
    Gives a new QGrpcCallOptions made by Qt's copy constructor: a C++
    QGrpcCallOptions of its own, which Python owns, holding what this one
    holds.
    """
    return QGrpcCallOptions(self)

  def __deepcopy__(self, memo: dict) -> QGrpcCallOptions:
    """As '__copy__': C++ copies a QGrpcCallOptions whole."""
    return QGrpcCallOptions(self)

  @overload(THIS)
  def __eq__(self, rhs: QGrpcCallOptions) -> bool:
    """
    Calls Qt's 'bool operator==(const QGrpcCallOptions &lhs, const
    QGrpcCallOptions &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#operator==

    Parameters
    ----------

    rhs : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.
    """
    #  bool operator==(const QGrpcCallOptions &lhs, const QGrpcCallOptions
    #      &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZeqRK16QGrpcCallOptionsS1_',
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
  def __ne__(self, rhs: QGrpcCallOptions) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGrpcCallOptions &lhs, const
    QGrpcCallOptions &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#operator!=

    Parameters
    ----------

    rhs : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.
    """
    #  bool operator!=(const QGrpcCallOptions &lhs, const QGrpcCallOptions
    #      &rhs)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZneRK16QGrpcCallOptionsS1_',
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
    Calls Qt's 'QDebug operator<<(QDebug debug, const QGrpcCallOptions
    &callOpts)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#operator<<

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
    #  QDebug operator<<(QDebug debug, const QGrpcCallOptions &callOpts)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_Zls6QDebugRK16QGrpcCallOptions',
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
    Notes what was given, for Qt's 'QGrpcCallOptions::QGrpcCallOptions()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#QGrpcCallOptions
    """
    #  QGrpcCallOptions::QGrpcCallOptions()
    self._noteCreation(QGrpcCallOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN16QGrpcCallOptionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGrpcCallOptions) -> None:
    """
    Notes what was given, for Qt's 'QGrpcCallOptions::QGrpcCallOptions(const
    QGrpcCallOptions &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccalloptions.html#QGrpcCallOptions

    Parameters
    ----------

    other : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.
    """
    #  QGrpcCallOptions::QGrpcCallOptions(const QGrpcCallOptions &other)
    self._noteCreation(QGrpcCallOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN16QGrpcCallOptionsC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QGrpcCallOptions) -> None:
    """
    Calls Qt's 'void QGrpcCallOptions::swap(QGrpcCallOptions &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#swap

    Parameters
    ----------

    other : QGrpcCallOptions
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcCallOptions::swap(QGrpcCallOptions &other)
    self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions4swapERS_', self._addressOf(other),
    )

  @overload(QByteArrayView, QByteArrayView)
  def addMetadata(
      self,
      key: QByteArrayView,
      value: QByteArrayView,
  ) -> Optional[QGrpcCallOptions]:
    """
    Calls Qt's 'QGrpcCallOptions
    &QGrpcCallOptions::addMetadata(QByteArrayView key, QByteArrayView
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#addMetadata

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

    Optional[QGrpcCallOptions]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QGrpcCallOptions &QGrpcCallOptions::addMetadata(QByteArrayView key,
    #      QByteArrayView value)
    address = self.uglySide.call(
        'ritual_ZN16QGrpcCallOptions11addMetadataE14QByteArrayViewS0_',
        self._valueOf(key), self._valueOf(value),
    )
    return QGrpcCallOptions._cuteAt(address)

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QGrpcCallOptionsPrivate *QGrpcCallOptions::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpccalloptions.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QGrpcCallOptionsPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QGrpcCallOptionsPrivate *QGrpcCallOptions::d_func()
    return self.uglySide.call('ritual_ZN16QGrpcCallOptions6d_funcEv')
