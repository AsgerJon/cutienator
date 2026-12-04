"""
QGrpcCommonOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/6.12.0/QtGrpc/private/qgrpccommonoptions_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGrpcCommonOptions to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']


class QGrpcCommonOptions(QSharedData):
  """
  The cute side of Qt's QGrpcCommonOptions: a plain Python object standing in
  front of one C++ QGrpcCommonOptions.

  It is built on the cute 'QSharedData', as Qt's QGrpcCommonOptions is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QGrpcCommonOptions around as a copy, so every C++
  QGrpcCommonOptions behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGrpcCommonOptions that has a ritual and that Python
  can call so far, 9 names in all: 'deadlineTimeout', 'setDeadlineTimeout',
  'containsMetadata', 'filterServerMetadata', 'setFilterServerMetadata',
  'maximumReceiveMessageSize', 'setMaximumReceiveMessageSize',
  'requestCompression', 'setRequestCompression'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QGrpcCommonOptions that
  Python can read are attributes, 4 in all: 'm_timeout',
  'm_filterServerMetadata', 'm_maximumReceiveMessageSize',
  'm_requestCompression'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcCommonOptions::~QGrpcCommonOptions()': the destructor: Python
    removes its C++ QGrpcCommonOptions by it, and has no other use for it.
  - Qt's 'const QHash<QByteArray, QByteArray> &QGrpcCommonOptions::metadata()
    const': gives 'QHash<QByteArray, QByteArray>', which has no cute class
    yet.
  - Qt's 'void QGrpcCommonOptions::setMetadata(const QHash<QByteArray,
    QByteArray> &md)': names 'QHash<QByteArray, QByteArray>', which has no
    cute class yet.
  - Qt's 'void QGrpcCommonOptions::setMetadata(QHash<QByteArray, QByteArray>
    &&md)': takes a type Python has no way to hand over yet.
  - Qt's 'const QMultiHash<QByteArray, QByteArray>
    &QGrpcCommonOptions::metadata(QtGrpc::MultiValue_t a0) const': gives
    'QMultiHash<QByteArray, QByteArray>', which has no cute class yet.
  - Qt's 'void QGrpcCommonOptions::setMetadata(const QMultiHash<QByteArray,
    QByteArray> &md)': names 'QMultiHash<QByteArray, QByteArray>', which has
    no cute class yet.
  - Qt's 'void QGrpcCommonOptions::setMetadata(QMultiHash<QByteArray,
    QByteArray> &&md)': takes a type Python has no way to hand over yet.
  - Qt's 'void QGrpcCommonOptions::addMetadata(QByteArray &&key, QByteArray
    &&value)': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<std::chrono::milliseconds>
    QGrpcCommonOptions::m_timeout': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member std::optional<bool>
    QGrpcCommonOptions::m_filterServerMetadata': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<quint64>
    QGrpcCommonOptions::m_maximumReceiveMessageSize': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QtGrpc::CompressionAlgorithm>
    QGrpcCommonOptions::m_requestCompression': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QGrpcCommonOptions is created at the first use, not by
    'QGrpcCommonOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGrpcCommonOptions back gives a copy the ritual made
    for Python, in a new cute QGrpcCommonOptions.
  - Each name of Qt's QGrpcCommonOptions that has no cute function yet,
    'addMetadata', 'metadata', 'setMetadata', holds a function that raises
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
  __qt_class__ = 'QGrpcCommonOptions'

  #  Qt's '~QGrpcCommonOptions()'. Naming it makes this a value class: Python
  #  owns every C++ QGrpcCommonOptions behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGrpcCommonOptionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGrpcCommonOptions, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_timeout = Field()
  m_filterServerMetadata = Field()
  m_maximumReceiveMessageSize = Field()
  m_requestCompression = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timeout.GET
  def _getM_timeout(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<std::chrono::milliseconds>
    QGrpcCommonOptions::m_timeout'.
    """
    #  reads the data member std::optional<std::chrono::milliseconds>
    #      QGrpcCommonOptions::m_timeout
    address = self.uglySide.call('ritual_get_18QGrpcCommonOptions9m_timeout')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @m_filterServerMetadata.GET
  def _getM_filterServerMetadata(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QGrpcCommonOptions::m_filterServerMetadata'.
    """
    #  reads the data member std::optional<bool>
    #      QGrpcCommonOptions::m_filterServerMetadata
    address = self.uglySide.call(
        'ritual_get_18QGrpcCommonOptions22m_filterServerMetadata',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  @m_maximumReceiveMessageSize.GET
  def _getM_maximumReceiveMessageSize(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<quint64>
    QGrpcCommonOptions::m_maximumReceiveMessageSize'.
    """
    #  reads the data member std::optional<quint64>
    #      QGrpcCommonOptions::m_maximumReceiveMessageSize
    address = self.uglySide.call(
        'ritual_get_18QGrpcCommonOptions27m_maximumReceiveMessageSize',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @m_requestCompression.GET
  def _getM_requestCompression(
      self,
  ) -> Optional[QtGrpc.CompressionAlgorithm]:
    """
    Reads Qt's data member 'std::optional<QtGrpc::CompressionAlgorithm>
    QGrpcCommonOptions::m_requestCompression'.
    """
    #  reads the data member std::optional<QtGrpc::CompressionAlgorithm>
    #      QGrpcCommonOptions::m_requestCompression
    address = self.uglySide.call(
        'ritual_get_18QGrpcCommonOptions20m_requestCompression',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QtGrpc.CompressionAlgorithm(found)

  def deadlineTimeout(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<std::chrono::milliseconds>
    QGrpcCommonOptions::deadlineTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#deadlineTimeout

    Returns
    -------

    Optional[int]
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says. None where Qt gave back
      none.
    """
    #  std::optional<std::chrono::milliseconds>
    #      QGrpcCommonOptions::deadlineTimeout() const
    address = self.uglySide.call(
        'ritual_ZNK18QGrpcCommonOptions15deadlineTimeoutEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload(QByteArrayView, QByteArrayView)
  def containsMetadata(
      self,
      key: QByteArrayView,
      value: QByteArrayView,
  ) -> bool:
    """
    Calls Qt's 'bool QGrpcCommonOptions::containsMetadata(QByteArrayView key,
    QByteArrayView value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#containsMetadata

    Parameters
    ----------

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QGrpcCommonOptions::containsMetadata(QByteArrayView key,
    #      QByteArrayView value) const
    return self.uglySide.call(
        'ritual_ZNK18QGrpcCommonOptions16containsMetadataE14QByteArrayViewS'
        '0_',
        self._valueOf(key), self._valueOf(value),
    )

  def filterServerMetadata(self) -> Optional[bool]:
    """
    Calls Qt's 'std::optional<bool>
    QGrpcCommonOptions::filterServerMetadata() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#filterServerMetadata

    Returns
    -------

    Optional[bool]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<bool> QGrpcCommonOptions::filterServerMetadata() const
    address = self.uglySide.call(
        'ritual_ZNK18QGrpcCommonOptions20filterServerMetadataEv',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  def maximumReceiveMessageSize(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64>
    QGrpcCommonOptions::maximumReceiveMessageSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#maximumReceiveMessageSize

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QGrpcCommonOptions::maximumReceiveMessageSize()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QGrpcCommonOptions25maximumReceiveMessageSizeEv',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def requestCompression(self) -> Optional[QtGrpc.CompressionAlgorithm]:
    """
    Calls Qt's 'std::optional<QtGrpc::CompressionAlgorithm>
    QGrpcCommonOptions::requestCompression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#requestCompression

    Returns
    -------

    Optional[QtGrpc.CompressionAlgorithm]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGrpc.CompressionAlgorithm(number)' gives. None where Qt gave back
      none.
    """
    #  std::optional<QtGrpc::CompressionAlgorithm>
    #      QGrpcCommonOptions::requestCompression() const
    address = self.uglySide.call(
        'ritual_ZNK18QGrpcCommonOptions18requestCompressionEv',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QtGrpc.CompressionAlgorithm(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setDeadlineTimeout(self, t: int) -> None:
    """
    Calls Qt's 'void
    QGrpcCommonOptions::setDeadlineTimeout(std::chrono::milliseconds t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#setDeadlineTimeout

    Parameters
    ----------

    t : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QGrpcCommonOptions::setDeadlineTimeout(std::chrono::milliseconds
    #      t)
    self.uglySide.call(
        'ritual_ZN18QGrpcCommonOptions18setDeadlineTimeoutENSt6chrono8durat'
        'ionIlSt5ratioILl1ELl1000EEEE',
        t,
    )

  @overload(bool)
  def setFilterServerMetadata(self, value: bool) -> None:
    """
    Calls Qt's 'void QGrpcCommonOptions::setFilterServerMetadata(bool
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#setFilterServerMetadata

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QGrpcCommonOptions::setFilterServerMetadata(bool value)
    self.uglySide.call(
        'ritual_ZN18QGrpcCommonOptions23setFilterServerMetadataEb', value,
    )

  @overload(int)
  def setMaximumReceiveMessageSize(self, size: int) -> None:
    """
    Calls Qt's 'void QGrpcCommonOptions::setMaximumReceiveMessageSize(quint64
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QGrpcCommonOptions::setMaximumReceiveMessageSize(quint64 size)
    self.uglySide.call(
        'ritual_ZN18QGrpcCommonOptions28setMaximumReceiveMessageSizeEy',
        size,
    )

  @overload(QtGrpc.CompressionAlgorithm)
  def setRequestCompression(
      self,
      algorithm: QtGrpc.CompressionAlgorithm,
  ) -> None:
    """
    Calls Qt's 'void
    QGrpcCommonOptions::setRequestCompression(QtGrpc::CompressionAlgorithm
    algorithm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#setRequestCompression

    Parameters
    ----------

    algorithm : QtGrpc.CompressionAlgorithm
      Passed on as its number.
    """
    #  void QGrpcCommonOptions::setRequestCompression(QtGrpc::
    #      CompressionAlgorithm algorithm)
    self.uglySide.call(
        'ritual_ZN18QGrpcCommonOptions21setRequestCompressionEN6QtGrpc20Com'
        'pressionAlgorithmE',
        algorithm.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGrpcCommonOptions:
    """
    Gives a new QGrpcCommonOptions made by Qt's copy constructor: a C++
    QGrpcCommonOptions of its own, which Python owns, holding what this one
    holds.
    """
    return QGrpcCommonOptions(self)

  def __deepcopy__(self, memo: dict) -> QGrpcCommonOptions:
    """As '__copy__': C++ copies a QGrpcCommonOptions whole."""
    return QGrpcCommonOptions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcCommonOptions::QGrpcCommonOptions()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#QGrpcCommonOptions
    """
    #  QGrpcCommonOptions::QGrpcCommonOptions()
    self._noteCreation(QGrpcCommonOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN18QGrpcCommonOptionsC1Ev'))

  @overload(THIS)
  def __init__(self, other: QGrpcCommonOptions) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcCommonOptions::QGrpcCommonOptions(const QGrpcCommonOptions
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpccommonoptions.html#QGrpcCommonOptions

    Parameters
    ----------

    other : QGrpcCommonOptions
      Passed on as a value: Qt reads the C++ QGrpcCommonOptions, which stays
      Python's own.
    """
    #  QGrpcCommonOptions::QGrpcCommonOptions(const QGrpcCommonOptions
    #      &other)
    self._noteCreation(QGrpcCommonOptions, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN18QGrpcCommonOptionsC1ERKS_',
        self._valueOf(other)))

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

  @staticmethod
  def addMetadata(*__, **_) -> Never:
    """
    Qt's 'void QGrpcCommonOptions::addMetadata(QByteArray &&key, QByteArray
    &&value)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcCommonOptions.addMetadata' has no cute function yet. Qt's "
        "'void QGrpcCommonOptions::addMetadata(QByteArray &&key, QByteArray "
        "&&value)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def metadata(*__, **_) -> Never:
    """
    - Qt's 'const QHash<QByteArray, QByteArray>
      &QGrpcCommonOptions::metadata() const': gives 'QHash<QByteArray,
      QByteArray>', which has no cute class yet.
    - Qt's 'const QMultiHash<QByteArray, QByteArray>
      &QGrpcCommonOptions::metadata(QtGrpc::MultiValue_t a0) const': gives
      'QMultiHash<QByteArray, QByteArray>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGrpcCommonOptions.metadata' has no cute function yet. Qt's "
        "'const QHash<QByteArray, QByteArray> "
        "&QGrpcCommonOptions::metadata() const': gives 'QHash<QByteArray, "
        "QByteArray>', which has no cute class yet. Qt's 'const "
        "QMultiHash<QByteArray, QByteArray> "
        "&QGrpcCommonOptions::metadata(QtGrpc::MultiValue_t a0) const': "
        "gives 'QMultiHash<QByteArray, QByteArray>', which has no cute "
        "class yet.")

  @staticmethod
  def setMetadata(*__, **_) -> Never:
    """
    - Qt's 'void QGrpcCommonOptions::setMetadata(const QHash<QByteArray,
      QByteArray> &md)': names 'QHash<QByteArray, QByteArray>', which has no
      cute class yet.
    - Qt's 'void QGrpcCommonOptions::setMetadata(QHash<QByteArray,
      QByteArray> &&md)': takes a type Python has no way to hand over yet.
    - Qt's 'void QGrpcCommonOptions::setMetadata(const QMultiHash<QByteArray,
      QByteArray> &md)': names 'QMultiHash<QByteArray, QByteArray>', which
      has no cute class yet.
    - Qt's 'void QGrpcCommonOptions::setMetadata(QMultiHash<QByteArray,
      QByteArray> &&md)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcCommonOptions.setMetadata' has no cute function yet. Qt's "
        "'void QGrpcCommonOptions::setMetadata(const QHash<QByteArray, "
        "QByteArray> &md)': names 'QHash<QByteArray, QByteArray>', which "
        "has no cute class yet. Qt's 'void "
        "QGrpcCommonOptions::setMetadata(QHash<QByteArray, QByteArray> "
        "&&md)': takes a type Python has no way to hand over yet. Qt's "
        "'void QGrpcCommonOptions::setMetadata(const QMultiHash<QByteArray, "
        "QByteArray> &md)': names 'QMultiHash<QByteArray, QByteArray>', "
        "which has no cute class yet. Qt's 'void "
        "QGrpcCommonOptions::setMetadata(QMultiHash<QByteArray, QByteArray> "
        "&&md)': takes a type Python has no way to hand over yet.")
