"""
QStringEncoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter.h, Qt 6.12.0. Changes made here are lost, save
#  'encode', written by hand on 2026-12-06, and 'finalize', written by hand
#  on 2026-12-12, and 'appendToBuffer', written by hand on 2026-12-18, and
#  '__delete_ritual__', written by hand on 2026-12-26, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QStringConverter, QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QByteArray
  from typing import Never, Optional, Tuple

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
  call so far, 4 names in all: 'requiredSpace', 'appendToBuffer', 'encode',
  'finalize'. It can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FinalizeResult QStringEncoder::finalize(char *out, qsizetype
    maxlen)' and 'FinalizeResult QStringEncoder::finalize()': give a struct
    template, 'QStringConverter::FinalizeResultChar<char>', that has no cute
    class: 'finalize' is written by hand, on a ritual written by hand.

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
  - The C++ QStringEncoder of one a program made is Python's own: it is
    removed when the cute object goes, as C++ removes it at the end of a
    block.
  - Qt's 'finalize', both, are written by hand: the struct Qt gives, which
    has no cute class, comes back as a tuple of its three members in Qt's
    order, '(next, invalidChars, error)'; see 'finalize'.
  - Qt's 'encode', which gives a struct template, 'DecodedData', that has
    no cute class, is written by hand: 'encoder.encode(text)' takes a str
    and gives the bytes, a QByteArray, as C++ gets them by taking Qt's
    result as a QByteArray, by a ritual written by hand on Qt's public
    'encode'. Bytes are refused with 'TypeError'.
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

  #  Qt's '~QStringEncoder()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ one behind a cute one a program
  #  made, and removes it by this ritual when the cute object goes. By hand
  #  on 2026-12-26 (the ledger's P381).
  __delete_ritual__ = 'ritual_ZN14QStringEncoderD1Ev'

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
      bytearray, a writable memoryview or an array.array, of at least as many
      bytes as 'requiredSpace' gives for the letters of the text: Qt writes
      up to so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is refused.

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than 'requiredSpace' says the text may
      take, which Qt writes up to, or None is given.
    """
    #  char *QStringEncoder::appendToBuffer(char *out, QStringView in)
    out = self._memoryOf(out, ctypes.c_char, True)
    self._memoryHolds(
        out, self.requiredSpace(len(in_.encode('utf-16-le')) // 2), 1,
        'QStringEncoder::appendToBuffer')
    return self.uglySide.call(
        'ritual_ZN14QStringEncoder14appendToBufferEPc11QStringView',
        out[0], in_,
    )

  @overload(str)
  def encode(self, in_: str) -> QByteArray:
    """
    Encodes text into bytes, as Qt's 'DecodedData<const QString &>
    QStringEncoder::encode(const QString &str)' and
    'DecodedData<QStringView> QStringEncoder::encode(QStringView in)'
    taken as a QByteArray: 'data = encoder.encode("abc")'. Written by
    hand, on a ritual written by hand that takes what Qt's 'encode' gives
    as a QByteArray.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#encode

    What comes back
    ---------------

    Qt gives a 'DecodedData', a struct template that has no cute class:
    it holds the encoder and the text, and encodes it only when C++ takes
    it as a QByteArray. Python has nothing that waits, so the ritual takes
    it as a QByteArray at the call, and the bytes come back as a cute
    QByteArray. As in C++, the encoder keeps what half a letter at the end
    needs, for the next call.

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QStringEncoder::DecodedData<QStringView>::operator QByteArray() const,
    #      by a ritual written by hand
    from . import QByteArray
    address = self.uglySide.call('ritual_cute_string_encoder_encode', in_)
    return QByteArray._cuteOwning(address)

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

  @overload()
  def finalize(
      self,
  ) -> Tuple[Optional[int], int, QStringConverter.FinalizeResultError]:
    """
    Calls Qt's 'FinalizeResult QStringEncoder::finalize()', which is Qt's
    'finalize(nullptr, 0)': tells the encoder that no more text comes, and
    sets it back to where it began, dropping what half a letter at the end
    it kept. Written by hand on 2026-12-12; see the other 'finalize'.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#finalize

    Returns
    -------

    Tuple[Optional[int], int, QStringConverter.FinalizeResultError]
      Qt's FinalizeResult as '(next, invalidChars, error)': 'next' is
      None, as no memory was given; 'invalidChars' counts the letters Qt
      could not encode, those it kept included; 'error' is
      'InvalidCharacters' where that count is not 0, else 'NoError'.
    """
    #  FinalizeResult QStringEncoder::finalize()
    #      { return finalize(nullptr, 0); }
    return self._finalizeInto(None, 0)

  @overload(object, int)
  def finalize(
      self,
      out: object,
      maxlen: int,
  ) -> Tuple[Optional[int], int, QStringConverter.FinalizeResultError]:
    """
    Calls Qt's 'FinalizeResult QStringEncoder::finalize(char *out,
    qsizetype maxlen)': tells the encoder that no more text comes, and has
    Qt write into 'out', at most 'maxlen' bytes, what it kept of the text
    so far: a replacement for each letter it could not finish, or what a
    stateful encoding needs to end. Written by hand on 2026-12-12, on the
    ritual written by hand 'ritual_cute_string_encoder_finalize', which
    hands back the three members of what Qt gives one by one.

    Where all that was written, where 'out' is None, or where there was
    nothing to write, Qt sets the encoder back to where it began. Where
    'maxlen' is too small, Qt writes nothing, says 'NotEnoughSpace', and
    keeps what it holds for another 'finalize'.

    Qt's own words: https://doc.qt.io/qt-6/qstringencoder.html#finalize

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes. An int is taken as an address and passed on as it
      is, and None as no address.

    maxlen : int
      The most bytes Qt may write at 'out'.

    Returns
    -------

    Tuple[Optional[int], int, QStringConverter.FinalizeResultError]
      Qt's FinalizeResult, 'QStringConverter::FinalizeResultChar<char>', a
      struct template that has no cute class, as its three members in
      Qt's order, '(next, invalidChars, error)': 'next' is the address
      after the last byte Qt wrote, as a number, None where 'out' was
      None; 'invalidChars' counts the letters Qt could not encode;
      'error' is 'NoError', 'InvalidCharacters' or 'NotEnoughSpace'.

    Raises
    ------

    ValueError
      'maxlen' is negative, or larger than the memory 'out' is. Nothing
      reaches C++ then.

    TypeException
      'maxlen' is a bool, which is no number of bytes, though Python takes
      it as an int.

    TypeError
      'out' is no memory Qt can write; see '_memoryOf'.
    """
    #  FinalizeResult QStringEncoder::finalize(char *out, qsizetype maxlen)
    return self._finalizeInto(out, maxlen)

  def _finalizeInto(
      self,
      out: object,
      maxlen: int,
  ) -> Tuple[Optional[int], int, QStringConverter.FinalizeResultError]:
    """Calls Qt's 'finalize(out, maxlen)' through the ritual written by
    hand, after refusing what would have Qt write past the memory, and
    gives the three members of what Qt gives. A bool for 'maxlen' is
    refused, though Python takes it as an int. Written by hand on
    2026-12-12."""
    if isinstance(maxlen, bool):
      raise TypeException('maxlen', maxlen, int)
    if maxlen < 0:
      infoSpec = """Qt's 'QStringEncoder::finalize' writes at most
      'maxlen' bytes, and %d is no number of bytes."""
      raise ValueError(' '.join((infoSpec % maxlen).split()))
    memory = self._memoryOf(out, ctypes.c_char, True)
    if memory[1] is not None and maxlen > ctypes.sizeof(memory[1]):
      infoSpec = """Qt's 'QStringEncoder::finalize' may write 'maxlen',
      %d bytes, and the memory given holds %d."""
      info = infoSpec % (maxlen, ctypes.sizeof(memory[1]))
      raise ValueError(' '.join(info.split()))
    invalidChars = ctypes.c_int16(0)
    error = ctypes.c_uint8(0)
    #  QStringEncoder::FinalizeResult QStringEncoder::finalize(char *out,
    #      qsizetype maxlen), by a ritual written by hand
    after = self.uglySide.call(
        'ritual_cute_string_encoder_finalize',
        memory[0], maxlen, ctypes.addressof(invalidChars),
        ctypes.addressof(error),
    )
    return (
        after, invalidChars.value,
        QStringConverter.FinalizeResultError(error.value))
