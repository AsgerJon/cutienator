"""
QStringEncoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter.h, Qt 6.12.0. Changes made here are lost, save
#  'encode', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import QStringConverter, QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStringEncoder(QStringConverter):
  """
  The cute side of Qt's QStringEncoder: a plain Python object standing in
  front of one C++ QStringEncoder.

  It is built on the cute 'QStringConverter', as Qt's QStringEncoder is built
  on Qt's QStringConverter, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStringEncoder that has a ritual and that Python can
  call so far, 5 names in all: 'requiredSpace', 'appendToBuffer',
  'invalidateAndReturnNull', 'encodeAsByteArrayImpl', 'encodeAsByteArray'. It
  can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FinalizeResult QStringEncoder::finalize(char *out, qsizetype
    maxlen)': gives a type Python has no way to take yet.
  - Qt's 'FinalizeResult QStringEncoder::finalize()': gives a type Python has
    no way to take yet.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 2 a template; 2 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QStringEncoder is created at the first use, not by
    'QStringEncoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStringEncoder.
  - Each name of Qt's QStringEncoder that has no cute function yet,
    'finalize', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's 'encode', which gives a struct template, 'DecodedData', that has
    no cute class, is written by hand: 'encoder.encode(text)' takes a str
    and gives the bytes, a QByteArray, as C++ gets them by taking Qt's
    result as a QByteArray. It is Qt's own line in Python, on
    'encodeAsByteArray', and has no ritual of its own. Bytes are refused
    with 'TypeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringEncoder'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def requiredSpace(self, inputLength: int) -> int:
    """
    Calls Qt's 'qsizetype QStringEncoder::requiredSpace(qsizetype
    inputLength) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#requiredSpace

    Parameters
    ----------

    inputLength : int
      Passed on as it is.
    """
    #  qsizetype QStringEncoder::requiredSpace(qsizetype inputLength) const
    return self.uglySide.call(
        'ritual_ZNK14QStringEncoder13requiredSpaceEx', inputLength,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringConverter.Interface)
  @overload(NoneType)
  def __init__(self, i: Optional[QStringConverter.Interface]) -> None:
    """
    Notes what was given, for Qt's 'QStringEncoder::QStringEncoder(const
    Interface *i)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#QStringEncoder

    Parameters
    ----------

    i : Optional[QStringConverter.Interface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QStringEncoder::QStringEncoder(const Interface *i)
    self._noteCreation(QStringEncoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringEncoderC1EPKN16QStringConverter9InterfaceE',
        self._addressOf(i),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStringEncoder::QStringEncoder()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#QStringEncoder
    """
    #  QStringEncoder::QStringEncoder()
    self._noteCreation(QStringEncoder, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QStringEncoderC1Ev',
    ))

  @overload(QStringConverter.Encoding)
  @overload(QStringConverter.Encoding, QStringConverterBase.Flags)
  def __init__(
      self,
      encoding: QStringConverter.Encoding,
      flags: QStringConverterBase.Flags = QStringConverterBase.Flags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's 'QStringEncoder::QStringEncoder(Encoding
    encoding, Flags flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#QStringEncoder

    Parameters
    ----------

    encoding : QStringConverter.Encoding
      Passed on as its number.

    flags : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      QStringConverterBase.Flags.Default.
    """
    #  QStringEncoder::QStringEncoder(Encoding encoding, Flags flags)
    self._noteCreation(QStringEncoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringEncoderC1EN16QStringConverter8EncodingE6QFlagsIN'
        '20QStringConverterBase4FlagEE',
        encoding.value, flags.value,
    ))

  @overload(str)
  @overload(str, QStringConverterBase.Flags)
  def __init__(
      self,
      name: str,
      flags: QStringConverterBase.Flags = QStringConverterBase.Flags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QStringEncoder::QStringEncoder(QAnyStringView name, Flags flags)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#QStringEncoder

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    flags : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      QStringConverterBase.Flags.Default.
    """
    #  QStringEncoder::QStringEncoder(QAnyStringView name, Flags flags)
    self._noteCreation(QStringEncoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringEncoderC1E14QAnyStringView6QFlagsIN20QStringConv'
        'erterBase4FlagEE',
        name, flags.value,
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

  @overload(object, str)
  def appendToBuffer(self, out: object, in_: str) -> Optional[int]:
    """
    Calls Qt's 'char *QStringEncoder::appendToBuffer(char *out, QStringView
    in)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#appendToBuffer

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QStringEncoder::appendToBuffer(char *out, QStringView in)
    out = self._memoryOf(out, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN14QStringEncoder14appendToBufferEPc11QStringView',
        out[0], in_,
    )

  def invalidateAndReturnNull(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringEncoder::invalidateAndReturnNull()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringencoder.html#invalidateAndReturnNull

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringEncoder::invalidateAndReturnNull()
    address = self.uglySide.call(
        'ritual_ZN14QStringEncoder23invalidateAndReturnNullEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str)
  def encodeAsByteArrayImpl(self, in_: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringEncoder::encodeAsByteArrayImpl(QStringView
    in)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringencoder.html#encodeAsByteArrayImpl

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringEncoder::encodeAsByteArrayImpl(QStringView in)
    address = self.uglySide.call(
        'ritual_ZN14QStringEncoder21encodeAsByteArrayImplE11QStringView',
        in_,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str)
  def encodeAsByteArray(self, in_: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QStringEncoder::encodeAsByteArray(QStringView
    in)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringencoder.html#encodeAsByteArray

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QStringEncoder::encodeAsByteArray(QStringView in)
    address = self.uglySide.call(
        'ritual_ZN14QStringEncoder17encodeAsByteArrayE11QStringView', in_,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str)
  def encode(self, in_: str) -> QByteArray:
    """
    Encodes text into bytes, as Qt's 'DecodedData<const QString &>
    QStringEncoder::encode(const QString &str)' and
    'DecodedData<QStringView> QStringEncoder::encode(QStringView in)'
    taken as a QByteArray: 'data = encoder.encode("abc")'. Written by
    hand, in Python as Qt's own line, on 'encodeAsByteArray'.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#encode

    What comes back
    ---------------

    Qt gives a 'DecodedData', a struct template that has no cute class:
    it holds the encoder and the text, and encodes it only when C++ takes
    it as a QByteArray, by 'encodeAsByteArray'. Python has nothing that
    waits, so the text is encoded at the call, by 'encodeAsByteArray' as
    well, and the bytes come back as a cute QByteArray. As in C++, the
    encoder keeps what half a letter at the end needs, for the next call.

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QStringEncoder::DecodedData<QStringView>::operator QByteArray() const
    return self.encodeAsByteArray(in_)

  @overload(bytes)
  @overload(bytearray)
  def encode(self, in_: object) -> Never:
    """
    Refuses bytes: Qt's 'QStringEncoder::encode' takes text, and bytes are
    encoded already. Written by hand, as a signature of its own: left to
    itself, worktoy hands bytes on as the text they say in UTF-8.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """Qt's 'QStringEncoder::encode' takes text, a str, not a
    '%s', which holds bytes already."""
    raise TypeError(' '.join((infoSpec % type(in_).__name__).split()))

  @staticmethod
  def finalize(*__, **_) -> Never:
    """
    - Qt's 'FinalizeResult QStringEncoder::finalize(char *out, qsizetype
      maxlen)': gives a type Python has no way to take yet.
    - Qt's 'FinalizeResult QStringEncoder::finalize()': gives a type Python
      has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringEncoder.finalize' has no cute function yet. Qt's "
        "'FinalizeResult QStringEncoder::finalize(char *out, qsizetype "
        "maxlen)': gives a type Python has no way to take yet. Qt's "
        "'FinalizeResult QStringEncoder::finalize()': gives a type Python "
        "has no way to take yet.")
