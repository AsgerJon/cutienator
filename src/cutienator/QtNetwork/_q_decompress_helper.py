"""
QDecompressHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdecompresshelper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QDecompressHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView
  from . import QByteDataBuffer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QByteDataBuffer = WAIT['QByteDataBuffer']


class QDecompressHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDecompressHelper: a plain Python object standing in
  front of one C++ QDecompressHelper.

  What exists
  -----------

  Every function of Qt's QDecompressHelper that has a ritual and that Python
  can call so far, 21 names in all: 'setEncoding', 'isCountingBytes',
  'setCountingBytesEnabled', 'uncompressedSize', 'hasData', 'feed', 'read',
  'isValid', 'clear', 'setDecompressedSafetyCheckThreshold',
  'isSupportedEncoding', 'acceptedEncoding', 'errorString',
  'isPotentialArchiveBomb', 'hasDataInternal', 'readInternal',
  'countInternal', 'encodedBytesAvailable', 'readZLib', 'readBrotli',
  'readZstandard'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QDecompressHelper that Python can read are attributes,
  14 in all: 'compressedDataBuffer', 'decompressedDataBuffer',
  'MaxDecompressedDataBufferSize', 'decoderHasData', 'countDecompressed',
  'errorStr', 'archiveBombCheckThreshold', 'totalUncompressedBytes',
  'totalCompressedBytes', 'totalBytesRead', 'contentEncoding',
  'decoderPointer', 'brotliUnconsumedDataPtr', 'brotliUnconsumedAmount'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDecompressHelper::~QDecompressHelper()': the destructor: Python
    never removes a C++ QDecompressHelper.
  - Qt's 'void QDecompressHelper::feed(QByteArray &&data)': takes a type
    Python has no way to hand over yet.
  - Qt's 'void QDecompressHelper::feed(QByteDataBuffer &&buffer)': takes a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void * QDecompressHelper::decoderPointer': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const uint8_t *
    QDecompressHelper::brotliUnconsumedDataPtr': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QDecompressHelper is created at the first use, not by
    'QDecompressHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDecompressHelper.
  """

  #  The enums Qt writes inside QDecompressHelper, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ContentEncoding(CuteNum):
    """
    The enum 'QDecompressHelper::ContentEncoding' of Qt, with the 5 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Deflate = Kee[int](1)
    GZip = Kee[int](2)
    Brotli = Kee[int](3)
    Zstandard = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView)
  def isSupportedEncoding(encoding: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::isSupportedEncoding(QByteArrayView
    encoding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#isSupportedEncoding

    Parameters
    ----------

    encoding : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QDecompressHelper::isSupportedEncoding(QByteArrayView encoding)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QDecompressHelper19isSupportedEncodingE14QByteArrayView',
        CuteMixin._valueOf(encoding))

  @staticmethod
  def acceptedEncoding() -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QDecompressHelper::acceptedEncoding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#acceptedEncoding

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QDecompressHelper::acceptedEncoding()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QDecompressHelper16acceptedEncodingEv')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDecompressHelper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDecompressHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  compressedDataBuffer = Field()
  decompressedDataBuffer = Field()
  MaxDecompressedDataBufferSize = Field()
  decoderHasData = Field()
  countDecompressed = Field()
  errorStr = Field()
  archiveBombCheckThreshold = Field()
  totalUncompressedBytes = Field()
  totalCompressedBytes = Field()
  totalBytesRead = Field()
  contentEncoding = Field()
  decoderPointer = Field()
  brotliUnconsumedDataPtr = Field()
  brotliUnconsumedAmount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @compressedDataBuffer.GET
  def _getCompressedDataBuffer(self) -> QByteDataBuffer:
    """
    Reads Qt's data member 'QByteDataBuffer
    QDecompressHelper::compressedDataBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDecompressHelper. It keeps this object alive while it is held.
    """
    #  reads the data member QByteDataBuffer
    #      QDecompressHelper::compressedDataBuffer
    address = self.uglySide.call(
        'ritual_get_17QDecompressHelper20compressedDataBuffer',
    )
    from . import QByteDataBuffer
    return QByteDataBuffer._cuteInside(address, self)

  @decompressedDataBuffer.GET
  def _getDecompressedDataBuffer(self) -> QByteDataBuffer:
    """
    Reads Qt's data member 'QByteDataBuffer
    QDecompressHelper::decompressedDataBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDecompressHelper. It keeps this object alive while it is held.
    """
    #  reads the data member QByteDataBuffer
    #      QDecompressHelper::decompressedDataBuffer
    address = self.uglySide.call(
        'ritual_get_17QDecompressHelper22decompressedDataBuffer',
    )
    from . import QByteDataBuffer
    return QByteDataBuffer._cuteInside(address, self)

  @MaxDecompressedDataBufferSize.GET
  def _getMaxDecompressedDataBufferSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QDecompressHelper::MaxDecompressedDataBufferSize'.
    """
    #  reads the data member const qsizetype
    #      QDecompressHelper::MaxDecompressedDataBufferSize
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper29MaxDecompressedDataBufferSize',
    )

  @decoderHasData.GET
  def _getDecoderHasData(self) -> bool:
    """
    Reads Qt's data member 'bool QDecompressHelper::decoderHasData'.
    """
    #  reads the data member bool QDecompressHelper::decoderHasData
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper14decoderHasData',
    )

  @countDecompressed.GET
  def _getCountDecompressed(self) -> bool:
    """
    Reads Qt's data member 'bool QDecompressHelper::countDecompressed'.
    """
    #  reads the data member bool QDecompressHelper::countDecompressed
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper17countDecompressed',
    )

  @errorStr.GET
  def _getErrorStr(self) -> str:
    """
    Reads Qt's data member 'QString QDecompressHelper::errorStr'.
    """
    #  reads the data member QString QDecompressHelper::errorStr
    return self.uglySide.call('ritual_get_17QDecompressHelper8errorStr')

  @archiveBombCheckThreshold.GET
  def _getArchiveBombCheckThreshold(self) -> int:
    """
    Reads Qt's data member 'qint64
    QDecompressHelper::archiveBombCheckThreshold'.
    """
    #  reads the data member qint64
    #      QDecompressHelper::archiveBombCheckThreshold
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper25archiveBombCheckThreshold',
    )

  @totalUncompressedBytes.GET
  def _getTotalUncompressedBytes(self) -> int:
    """
    Reads Qt's data member 'qint64
    QDecompressHelper::totalUncompressedBytes'.
    """
    #  reads the data member qint64 QDecompressHelper::totalUncompressedBytes
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper22totalUncompressedBytes',
    )

  @totalCompressedBytes.GET
  def _getTotalCompressedBytes(self) -> int:
    """
    Reads Qt's data member 'qint64 QDecompressHelper::totalCompressedBytes'.
    """
    #  reads the data member qint64 QDecompressHelper::totalCompressedBytes
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper20totalCompressedBytes',
    )

  @totalBytesRead.GET
  def _getTotalBytesRead(self) -> int:
    """
    Reads Qt's data member 'qint64 QDecompressHelper::totalBytesRead'.
    """
    #  reads the data member qint64 QDecompressHelper::totalBytesRead
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper14totalBytesRead',
    )

  @contentEncoding.GET
  def _getContentEncoding(self) -> ContentEncoding:
    """
    Reads Qt's data member 'QDecompressHelper::ContentEncoding
    QDecompressHelper::contentEncoding'.
    """
    #  reads the data member ContentEncoding
    #      QDecompressHelper::contentEncoding
    return QDecompressHelper.ContentEncoding(self.uglySide.call(
        'ritual_get_17QDecompressHelper15contentEncoding',
    ))

  @decoderPointer.GET
  def _getDecoderPointer(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QDecompressHelper::decoderPointer'.
    """
    #  reads the data member void * QDecompressHelper::decoderPointer
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper14decoderPointer',
    )

  @brotliUnconsumedDataPtr.GET
  def _getBrotliUnconsumedDataPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'const uint8_t *
    QDecompressHelper::brotliUnconsumedDataPtr'.
    """
    #  reads the data member const uint8_t *
    #      QDecompressHelper::brotliUnconsumedDataPtr
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper23brotliUnconsumedDataPtr',
    )

  @brotliUnconsumedAmount.GET
  def _getBrotliUnconsumedAmount(self) -> int:
    """
    Reads Qt's data member 'size_t
    QDecompressHelper::brotliUnconsumedAmount'.
    """
    #  reads the data member size_t QDecompressHelper::brotliUnconsumedAmount
    return self.uglySide.call(
        'ritual_get_17QDecompressHelper22brotliUnconsumedAmount',
    )

  def isCountingBytes(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::isCountingBytes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#isCountingBytes
    """
    #  bool QDecompressHelper::isCountingBytes() const
    return self.uglySide.call(
        'ritual_ZNK17QDecompressHelper15isCountingBytesEv',
    )

  def uncompressedSize(self) -> int:
    """
    Calls Qt's 'qint64 QDecompressHelper::uncompressedSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#uncompressedSize
    """
    #  qint64 QDecompressHelper::uncompressedSize() const
    return self.uglySide.call(
        'ritual_ZNK17QDecompressHelper16uncompressedSizeEv',
    )

  def hasData(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::hasData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#hasData
    """
    #  bool QDecompressHelper::hasData() const
    return self.uglySide.call('ritual_ZNK17QDecompressHelper7hasDataEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#isValid
    """
    #  bool QDecompressHelper::isValid() const
    return self.uglySide.call('ritual_ZNK17QDecompressHelper7isValidEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QDecompressHelper::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDecompressHelper::errorString() const
    return self.uglySide.call('ritual_ZNK17QDecompressHelper11errorStringEv')

  def isPotentialArchiveBomb(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::isPotentialArchiveBomb() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#isPotentialArchiveBomb
    """
    #  bool QDecompressHelper::isPotentialArchiveBomb() const
    return self.uglySide.call(
        'ritual_ZNK17QDecompressHelper22isPotentialArchiveBombEv',
    )

  def hasDataInternal(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::hasDataInternal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#hasDataInternal
    """
    #  bool QDecompressHelper::hasDataInternal() const
    return self.uglySide.call(
        'ritual_ZNK17QDecompressHelper15hasDataInternalEv',
    )

  def encodedBytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QDecompressHelper::encodedBytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#encodedBytesAvailable
    """
    #  qint64 QDecompressHelper::encodedBytesAvailable() const
    return self.uglySide.call(
        'ritual_ZNK17QDecompressHelper21encodedBytesAvailableEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @compressedDataBuffer.SET
  def _setCompressedDataBuffer(self, value: QByteDataBuffer) -> None:
    """
    Writes Qt's data member 'QByteDataBuffer
    QDecompressHelper::compressedDataBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QByteDataBuffer
    if not isinstance(value, QByteDataBuffer):
      raise TypeException('compressedDataBuffer', value, QByteDataBuffer)
    #  writes the data member QByteDataBuffer
    #      QDecompressHelper::compressedDataBuffer
    self.uglySide.call(
        'ritual_set_17QDecompressHelper20compressedDataBuffer',
        self._valueOf(value),
    )

  @decompressedDataBuffer.SET
  def _setDecompressedDataBuffer(self, value: QByteDataBuffer) -> None:
    """
    Writes Qt's data member 'QByteDataBuffer
    QDecompressHelper::decompressedDataBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QByteDataBuffer
    if not isinstance(value, QByteDataBuffer):
      raise TypeException('decompressedDataBuffer', value, QByteDataBuffer)
    #  writes the data member QByteDataBuffer
    #      QDecompressHelper::decompressedDataBuffer
    self.uglySide.call(
        'ritual_set_17QDecompressHelper22decompressedDataBuffer',
        self._valueOf(value),
    )

  @decoderHasData.SET
  def _setDecoderHasData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDecompressHelper::decoderHasData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('decoderHasData', value, bool)
    #  writes the data member bool QDecompressHelper::decoderHasData
    self.uglySide.call(
        'ritual_set_17QDecompressHelper14decoderHasData', value,
    )

  @countDecompressed.SET
  def _setCountDecompressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDecompressHelper::countDecompressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('countDecompressed', value, bool)
    #  writes the data member bool QDecompressHelper::countDecompressed
    self.uglySide.call(
        'ritual_set_17QDecompressHelper17countDecompressed', value,
    )

  @errorStr.SET
  def _setErrorStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDecompressHelper::errorStr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorStr', value, str)
    #  writes the data member QString QDecompressHelper::errorStr
    self.uglySide.call('ritual_set_17QDecompressHelper8errorStr', value)

  @archiveBombCheckThreshold.SET
  def _setArchiveBombCheckThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QDecompressHelper::archiveBombCheckThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('archiveBombCheckThreshold', value, int)
    #  writes the data member qint64
    #      QDecompressHelper::archiveBombCheckThreshold
    self.uglySide.call(
        'ritual_set_17QDecompressHelper25archiveBombCheckThreshold', value,
    )

  @totalUncompressedBytes.SET
  def _setTotalUncompressedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QDecompressHelper::totalUncompressedBytes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalUncompressedBytes', value, int)
    #  writes the data member qint64
    #      QDecompressHelper::totalUncompressedBytes
    self.uglySide.call(
        'ritual_set_17QDecompressHelper22totalUncompressedBytes', value,
    )

  @totalCompressedBytes.SET
  def _setTotalCompressedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QDecompressHelper::totalCompressedBytes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalCompressedBytes', value, int)
    #  writes the data member qint64 QDecompressHelper::totalCompressedBytes
    self.uglySide.call(
        'ritual_set_17QDecompressHelper20totalCompressedBytes', value,
    )

  @totalBytesRead.SET
  def _setTotalBytesRead(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QDecompressHelper::totalBytesRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalBytesRead', value, int)
    #  writes the data member qint64 QDecompressHelper::totalBytesRead
    self.uglySide.call(
        'ritual_set_17QDecompressHelper14totalBytesRead', value,
    )

  @contentEncoding.SET
  def _setContentEncoding(self, value: ContentEncoding) -> None:
    """
    Writes Qt's data member 'QDecompressHelper::ContentEncoding
    QDecompressHelper::contentEncoding'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QDecompressHelper.ContentEncoding):
      raise TypeException(
          'contentEncoding', value, QDecompressHelper.ContentEncoding)
    #  writes the data member ContentEncoding
    #      QDecompressHelper::contentEncoding
    self.uglySide.call(
        'ritual_set_17QDecompressHelper15contentEncoding', value.value,
    )

  @brotliUnconsumedAmount.SET
  def _setBrotliUnconsumedAmount(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QDecompressHelper::brotliUnconsumedAmount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('brotliUnconsumedAmount', value, int)
    #  writes the data member size_t
    #      QDecompressHelper::brotliUnconsumedAmount
    self.uglySide.call(
        'ritual_set_17QDecompressHelper22brotliUnconsumedAmount', value,
    )

  @overload(QByteArrayView)
  def setEncoding(self, contentEncoding: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::setEncoding(QByteArrayView
    contentEncoding)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#setEncoding

    Parameters
    ----------

    contentEncoding : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QDecompressHelper::setEncoding(QByteArrayView contentEncoding)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper11setEncodingE14QByteArrayView',
        self._valueOf(contentEncoding),
    )

  @overload(ContentEncoding)
  def setEncoding(self, ce: ContentEncoding) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::setEncoding(ContentEncoding ce)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#setEncoding

    Parameters
    ----------

    ce : ContentEncoding
      Passed on as its number.
    """
    #  bool QDecompressHelper::setEncoding(ContentEncoding ce)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper11setEncodingENS_15ContentEncodingE',
        ce.value,
    )

  @overload(bool)
  def setCountingBytesEnabled(self, shouldCount: bool) -> None:
    """
    Calls Qt's 'void QDecompressHelper::setCountingBytesEnabled(bool
    shouldCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#setCountingBytesEnabled

    Parameters
    ----------

    shouldCount : bool
      Passed on as it is.
    """
    #  void QDecompressHelper::setCountingBytesEnabled(bool shouldCount)
    self.uglySide.call(
        'ritual_ZN17QDecompressHelper23setCountingBytesEnabledEb',
        shouldCount,
    )

  @overload(int)
  def setDecompressedSafetyCheckThreshold(self, threshold: int) -> None:
    """
    Calls Qt's 'void
    QDecompressHelper::setDecompressedSafetyCheckThreshold(qint64
    threshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html

    Parameters
    ----------

    threshold : int
      Passed on as it is.
    """
    #  void QDecompressHelper::setDecompressedSafetyCheckThreshold(qint64
    #      threshold)
    self.uglySide.call(
        'ritual_ZN17QDecompressHelper35setDecompressedSafetyCheckThresholdE'
        'x',
        threshold,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDecompressHelper::QDecompressHelper()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#QDecompressHelper
    """
    #  QDecompressHelper::QDecompressHelper()
    self._noteCreation(QDecompressHelper, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QDecompressHelperC1Ev'))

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

  @overload(QByteArray)
  def feed(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QDecompressHelper::feed(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#feed

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QDecompressHelper::feed(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN17QDecompressHelper4feedERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteDataBuffer)
  def feed(self, buffer: QByteDataBuffer) -> None:
    """
    Calls Qt's 'void QDecompressHelper::feed(const QByteDataBuffer &buffer)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#feed

    Parameters
    ----------

    buffer : QByteDataBuffer
      Passed on as a value: Qt reads the C++ QByteDataBuffer, which stays
      Python's own.
    """
    #  void QDecompressHelper::feed(const QByteDataBuffer &buffer)
    self.uglySide.call(
        'ritual_ZN17QDecompressHelper4feedERK15QByteDataBuffer',
        self._valueOf(buffer),
    )

  @overload(object, int)
  def read(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qsizetype QDecompressHelper::read(char *data, qsizetype
    maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#read

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qsizetype QDecompressHelper::read(char *data, qsizetype maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper4readEPcx', data[0], maxSize,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QDecompressHelper::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#clear
    """
    #  void QDecompressHelper::clear()
    self.uglySide.call('ritual_ZN17QDecompressHelper5clearEv')

  @overload(object, int)
  def readInternal(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qsizetype QDecompressHelper::readInternal(char *data,
    qsizetype maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#readInternal

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qsizetype QDecompressHelper::readInternal(char *data, qsizetype
    #      maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper12readInternalEPcx', data[0], maxSize,
    )

  @overload()
  def countInternal(self) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::countInternal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#countInternal
    """
    #  bool QDecompressHelper::countInternal()
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper13countInternalEv',
    )

  @overload(QByteArray)
  def countInternal(self, data: QByteArray) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::countInternal(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#countInternal

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QDecompressHelper::countInternal(const QByteArray &data)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper13countInternalERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteDataBuffer)
  def countInternal(self, buffer: QByteDataBuffer) -> bool:
    """
    Calls Qt's 'bool QDecompressHelper::countInternal(const QByteDataBuffer
    &buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#countInternal

    Parameters
    ----------

    buffer : QByteDataBuffer
      Passed on as a value: Qt reads the C++ QByteDataBuffer, which stays
      Python's own.
    """
    #  bool QDecompressHelper::countInternal(const QByteDataBuffer &buffer)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper13countInternalERK15QByteDataBuffer',
        self._valueOf(buffer),
    )

  @overload(object, int)
  def readZLib(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qsizetype QDecompressHelper::readZLib(char *data, qsizetype
    maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#readZLib

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qsizetype QDecompressHelper::readZLib(char *data, qsizetype maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper8readZLibEPcx', data[0], maxSize,
    )

  @overload(object, int)
  def readBrotli(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qsizetype QDecompressHelper::readBrotli(char *data, qsizetype
    maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qdecompresshelper.html#readBrotli

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qsizetype QDecompressHelper::readBrotli(char *data, qsizetype maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper10readBrotliEPcx', data[0], maxSize,
    )

  @overload(object, int)
  def readZstandard(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qsizetype QDecompressHelper::readZstandard(char *data,
    qsizetype maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdecompresshelper.html#readZstandard

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qsizetype QDecompressHelper::readZstandard(char *data, qsizetype
    #      maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN17QDecompressHelper13readZstandardEPcx', data[0], maxSize,
    )
