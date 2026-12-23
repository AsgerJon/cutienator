"""
QStringDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter.h, Qt 6.12.0. Changes made here are lost, save
#  'decode', written by hand on 2026-12-06, and 'decoderForHtml', 'finalize',
#  written by hand on 2026-12-12, and 'appendToBuffer', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QStringConverter, QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArrayView, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStringDecoder(QStringConverter):
  """
  The cute side of Qt's QStringDecoder: a plain Python object standing in
  front of one C++ QStringDecoder.

  It is built on the cute 'QStringConverter', as Qt's QStringDecoder is built
  on Qt's QStringConverter, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStringDecoder that has a ritual and that Python can
  call so far, 5 names in all: 'requiredSpace', 'appendToBuffer', 'decode',
  'decoderForHtml', 'finalize'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FinalizeResultQChar QStringDecoder::finalize(QChar *out, qsizetype
    maxlen)', 'FinalizeResult QStringDecoder::finalize(char16_t *out,
    qsizetype maxlen)' and 'FinalizeResult QStringDecoder::finalize()':
    give a struct template, 'QStringConverter::FinalizeResultChar<Char>',
    that has no cute class: 'finalize' is written by hand, on a ritual
    written by hand. The form taking 'char16_t *' is taken in Python by
    the one taking 'QChar *', which Qt runs on it.

  What has no ritual
  ------------------

  5 of the 18 functions Qt declares: 2 a template; 2 the compiler refuses its
  ritual as it would be written here; 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QStringDecoder is created at the first use, not by
    'QStringDecoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes a C++ QStringDecoder made by 'QStringDecoder(...)'.
    One 'decoderForHtml' gives is Python's own, removed when the cute
    object goes.
  - Qt's 'decoderForHtml' is written by hand: it takes the bytes as
    'decode' takes them, and gives the decoder Qt made, as C++ moves it
    out, into a cute QStringDecoder Python owns.
  - Qt's 'finalize' is written by hand: what Qt gives, a
    'QStringConverter::FinalizeResultChar<Char>', a struct template with
    no cute class, is the tuple of its three members, '(next,
    invalidChars, error)', as 'QStringEncoder.finalize' gives it.
  - Qt's 'decode', which gives a struct template, 'EncodedData', that has
    no cute class, is written by hand: 'decoder.decode(ba)' takes bytes, a
    QByteArray or a QByteArrayView and gives the text, a str, as C++ gets
    it by taking Qt's result as a QString, by a ritual written by hand on
    Qt's public 'decode'. A str is refused with 'TypeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringDecoder'

  #  Python never removes a C++ QStringDecoder. The ritual of the class it is
  #  built on removes an object of that class alone, and is not inherited.
  __delete_ritual__ = None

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
    Calls Qt's 'qsizetype QStringDecoder::requiredSpace(qsizetype
    inputLength) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#requiredSpace

    Parameters
    ----------

    inputLength : int
      Passed on as it is.
    """
    #  qsizetype QStringDecoder::requiredSpace(qsizetype inputLength) const
    return self.uglySide.call(
        'ritual_ZNK14QStringDecoder13requiredSpaceEx', inputLength,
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
    Notes what was given, for Qt's 'QStringDecoder::QStringDecoder(const
    Interface *i)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#QStringDecoder

    Parameters
    ----------

    i : Optional[QStringConverter.Interface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QStringDecoder::QStringDecoder(const Interface *i)
    self._noteCreation(QStringDecoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringDecoderC1EPKN16QStringConverter9InterfaceE',
        self._addressOf(i),
    ))

  @overload(QStringConverter.Encoding)
  @overload(QStringConverter.Encoding, QStringConverterBase.Flags)
  def __init__(
      self,
      encoding: QStringConverter.Encoding,
      flags: QStringConverterBase.Flags = QStringConverterBase.Flags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's 'QStringDecoder::QStringDecoder(Encoding
    encoding, Flags flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#QStringDecoder

    Parameters
    ----------

    encoding : QStringConverter.Encoding
      Passed on as its number.

    flags : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      QStringConverterBase.Flags.Default.
    """
    #  QStringDecoder::QStringDecoder(Encoding encoding, Flags flags)
    self._noteCreation(QStringDecoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringDecoderC1EN16QStringConverter8EncodingE6QFlagsIN'
        '20QStringConverterBase4FlagEE',
        encoding.value, flags.value,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStringDecoder::QStringDecoder()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#QStringDecoder
    """
    #  QStringDecoder::QStringDecoder()
    self._noteCreation(QStringDecoder, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QStringDecoderC1Ev',
    ))

  @overload(str)
  @overload(str, QStringConverterBase.Flags)
  def __init__(
      self,
      name: str,
      f: QStringConverterBase.Flags = QStringConverterBase.Flags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QStringDecoder::QStringDecoder(QAnyStringView name, Flags f)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#QStringDecoder

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    f : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      QStringConverterBase.Flags.Default.
    """
    #  QStringDecoder::QStringDecoder(QAnyStringView name, Flags f)
    self._noteCreation(QStringDecoder, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringDecoderC1E14QAnyStringView6QFlagsIN20QStringConv'
        'erterBase4FlagEE',
        name, f.value,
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

  @overload(object, QByteArrayView)
  def appendToBuffer(
      self,
      out: object,
      ba: QByteArrayView,
  ) -> Optional[int]:
    """
    Calls Qt's 'QChar *QStringDecoder::appendToBuffer(QChar *out,
    QByteArrayView ba)': decodes the bytes and writes the letters of UTF-16,
    two bytes each, into memory of the program:

      room = array.array('H', [0] * decoder.requiredSpace(len(data)))
      after = decoder.appendToBuffer(room, data)
      many = (after - room.buffer_info()[0]) // 2

    Written by hand on 2026-12-22: one QChar was taken for the memory, and Qt
    wrote past its end. 'decode' gives the text itself.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#appendToBuffer

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as an
      array.array, a bytearray or a writable memoryview, of at least two
      bytes for each letter 'requiredSpace' gives for the bytes: Qt writes up
      to so many there without a look, and a smaller one is refused. Qt is
      handed where it begins.

    ba : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address after the last letter Qt wrote, a 'QChar *', as a number.

    Raises
    ------

    TypeError
      'out' is no memory that can be written. A number is none: Qt would
      write at whatever address it is.

    ValueError
      The memory holds fewer letters than 'requiredSpace' says the bytes may
      take, which Qt writes up to, or None is given.
    """
    #  QChar *QStringDecoder::appendToBuffer(QChar *out, QByteArrayView ba)
    if isinstance(out, int):
      raise TypeException('out', out, bytearray, memoryview)
    out = self._memoryOf(out, None, True)
    self._memoryHolds(
        out, self.requiredSpace(ba.size()), 2,
        'QStringDecoder::appendToBuffer')
    return self.uglySide.call(
        'ritual_ZN14QStringDecoder14appendToBufferEP5QChar14QByteArrayView',
        out[0], self._valueOf(ba),
    )

  @overload(QByteArrayView)
  def decode(self, ba: QByteArrayView) -> str:
    """
    Decodes bytes into text, as Qt's 'EncodedData<QByteArrayView>
    QStringDecoder::decode(QByteArrayView ba)' taken as a QString: 'text =
    decoder.decode(view)'. Written by hand, on a ritual written by hand
    that takes what Qt's 'decode' gives as a QString.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decode

    What comes back
    ---------------

    Qt gives an 'EncodedData', a struct template that has no cute class:
    it holds the decoder and the bytes, and decodes them only when C++
    takes it as a QString. Python has nothing that waits, so the ritual
    takes it as a QString at the call, and the text comes back as a str.
    As in C++, the decoder keeps what a letter cut short at the end needs,
    for the next call.

    Parameters
    ----------

    ba : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringDecoder::EncodedData<QByteArrayView>::operator QString() const,
    #      by a ritual written by hand
    return self.uglySide.call(
        'ritual_cute_string_decoder_decode', self._valueOf(ba))

  @overload(bytes)
  @overload(WAIT['QByteArray'])
  def decode(self, ba: object) -> str:
    """
    Decodes bytes into text, as Qt's 'EncodedData<const QByteArray &>
    QStringDecoder::decode(const QByteArray &ba)' taken as a QString: 'text
    = decoder.decode(b"abc")'. Written by hand, on the ritual of 'decode'
    with a QByteArrayView; see there for what comes back.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decode

    Parameters
    ----------

    ba : object
      The bytes: Python's bytes or a cute QByteArray. Qt reads them where
      they are, through a QByteArrayView made for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    from . import QByteArrayView
    if isinstance(ba, bytes):
      view = QByteArrayView.fromArray(ba)
    else:
      #  QByteArrayView::QByteArrayView<QByteArray, true>(const QByteArray
      #      &ba)
      view = QByteArrayView._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_ZN14QByteArrayViewC1I10QByteArrayLb1EEERKT_',
          self._valueOf(ba),
      ))
    #  QStringDecoder::EncodedData<const QByteArray &>::operator QString()
    #      const, by a ritual written by hand
    return self.uglySide.call(
        'ritual_cute_string_decoder_decode', self._valueOf(view))

  @overload(str)
  def decode(self, ba: str) -> Never:
    """
    Refuses a str: Qt's 'QStringDecoder::decode' takes bytes, and a str is
    text already. Written by hand, as a signature of its own: left to
    itself, worktoy hands a str on as its bytes in UTF-8.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """Qt's 'QStringDecoder::decode' takes bytes, a QByteArray
    or a QByteArrayView, not a str, which is text already."""
    raise TypeError(' '.join(infoSpec.split()))

  @staticmethod
  @overload(QByteArrayView)
  def decoderForHtml(data: QByteArrayView) -> QStringDecoder:
    """
    Calls Qt's 'QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView
    data)': a decoder for the encoding the HTML in 'data' says it is in,
    by a byte order mark at its start or the charset of its meta tag, and
    for UTF-8 where it says none. A decoder that is not valid, 'isValid'
    False, is of an encoding Qt names and cannot decode. Written by hand:
    Qt gives the decoder by value, and C++ can only move one; the ritual
    moves it into one of its own making, which Python owns and removes by
    'ritual_drop_QStringDecoder__QStringDecoder' when the cute object goes.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decoderForHtml

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own, only while the call runs.

    Returns
    -------

    QStringDecoder
      A new cute QStringDecoder around the decoder Qt gave back. Python
      owns it.
    """
    #  QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView data)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QStringDecoder14decoderForHtmlE14QByteArrayView',
        QStringDecoder._valueOf(data),
    )
    decoder = QStringDecoder._cuteAnew(address)
    #  Python owns this one: the class names no '__delete_ritual__', as a
    #  C++ QStringDecoder made by 'QStringDecoder(...)' is never removed.
    decoder.uglySide.setDeleteRitual(
        'ritual_drop_QStringDecoder__QStringDecoder')
    return decoder

  @staticmethod
  @overload(bytes)
  @overload(WAIT['QByteArray'])
  def decoderForHtml(data: object) -> QStringDecoder:
    """
    Calls Qt's 'QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView
    data)' with bytes, as 'decode' takes them:
    'QStringDecoder.decoderForHtml(b"<meta charset=latin1>")'. Written by
    hand, on the ritual of 'decoderForHtml' with a QByteArrayView; see
    there for what comes back.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decoderForHtml

    Parameters
    ----------

    data : object
      The bytes: Python's bytes or a cute QByteArray. Qt reads them where
      they are, through a QByteArrayView made for the call.

    Returns
    -------

    QStringDecoder
      A new cute QStringDecoder around the decoder Qt gave back. Python
      owns it.
    """
    from . import QByteArrayView
    if isinstance(data, bytes):
      view = QByteArrayView.fromArray(data)
    else:
      #  QByteArrayView::QByteArrayView<QByteArray, true>(const QByteArray
      #      &ba)
      view = QByteArrayView._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_ZN14QByteArrayViewC1I10QByteArrayLb1EEERKT_',
          QStringDecoder._valueOf(data),
      ))
    return QStringDecoder.decoderForHtml(view)

  @staticmethod
  @overload(str)
  def decoderForHtml(data: str) -> Never:
    """
    Refuses a str: Qt's 'QStringDecoder::decoderForHtml' reads bytes, to
    find the encoding they are in, and a str is text already. Written by
    hand on 2026-12-12, as a signature of its own, as 'decode' refuses
    one: left to itself, worktoy hands a str on as its bytes in UTF-8.

    Raises
    ------

    TypeException
      Always: 'data' is a str, where bytes, a QByteArray or a
      QByteArrayView is taken.
    """
    from . import QByteArray, QByteArrayView
    raise TypeException('data', data, bytes, QByteArray, QByteArrayView)

  @overload()
  def finalize(
      self,
  ) -> Tuple[None, int, QStringConverter.FinalizeResultError]:
    """
    Calls Qt's 'FinalizeResult QStringDecoder::finalize()', which is Qt's
    'finalize(nullptr, 0)': tells the decoder that no more bytes come,
    and sets it back to where it began, dropping what it kept of a letter
    cut short at the end. Written by hand on 2026-12-12; see the other
    'finalize'.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#finalize

    Returns
    -------

    Tuple[None, int, QStringConverter.FinalizeResultError]
      Qt's FinalizeResult as '(next, invalidChars, error)': 'next' is
      None, as no memory was given; 'invalidChars' counts the bytes Qt
      could not decode, those it kept included; 'error' is
      'InvalidCharacters' where that count is not 0, else 'NoError'.
    """
    #  FinalizeResult QStringDecoder::finalize()
    #      { return finalize(static_cast<char16_t *>(nullptr), 0); }
    return self._finalizeInto(None, 0)

  @overload(QChar, int)
  @overload(NoneType, int)
  def finalize(
      self,
      out: Optional[QChar],
      maxlen: int,
  ) -> Tuple[Optional[QChar], int, QStringConverter.FinalizeResultError]:
    """
    Calls Qt's 'FinalizeResultQChar QStringDecoder::finalize(QChar *out,
    qsizetype maxlen)': tells the decoder that no more bytes come, and has
    Qt write at 'out', at most 'maxlen' letters of UTF-16, what it kept of
    the bytes so far: a replacement for a letter cut short at the end.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_string_decoder_finalize', which runs Qt's 'finalize'
    taking 'char16_t *', as Qt's own form taking 'QChar *' does, and
    hands back the three members of what Qt gives one by one. 'out' is
    taken as 'appendToBuffer' takes it: the QChar where Qt writes, as
    'text.data()' gives the first of a QString.

    Where all that was written, where 'out' is None, or where there was
    nothing to write, Qt sets the decoder back to where it began. Where
    'maxlen' is too small, Qt writes nothing, says 'NotEnoughSpace', and
    keeps what it holds for another 'finalize'. As in C++, Qt writes at
    'out' as many letters as it says, which the memory there must hold.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#finalize

    Parameters
    ----------

    out : Optional[QChar]
      Passed on as the address of its C++ object, where Qt writes. None
      is passed on as no address.

    maxlen : int
      The most letters of UTF-16 Qt may write at 'out'.

    Returns
    -------

    Tuple[Optional[QChar], int, QStringConverter.FinalizeResultError]
      Qt's FinalizeResultQChar, 'QStringConverter::FinalizeResultChar<
      QChar>', a struct template that has no cute class, as its three
      members in Qt's order, '(next, invalidChars, error)': 'next' is the
      cute QChar standing for the letter after the last one Qt wrote, None
      where 'out' was None; 'invalidChars' counts the bytes Qt could not
      decode; 'error' is 'NoError', 'InvalidCharacters' or
      'NotEnoughSpace'.

    Raises
    ------

    ValueError
      'maxlen' is negative. Nothing reaches C++ then.

    ValueError
      'maxlen' is above 1 where 'out' is one QChar a program made: Qt writes
      up to so many letters from there on.
    """
    #  FinalizeResultQChar QStringDecoder::finalize(QChar *out, qsizetype
    #      maxlen)
    self._oneThere(out, maxlen, 'QStringDecoder::finalize', True)
    if maxlen < 0:
      infoSpec = """Qt's 'QStringDecoder::finalize' writes at most
      'maxlen' letters, and %d is no number of letters."""
      raise ValueError(' '.join((infoSpec % maxlen).split()))
    after, invalidChars, error = self._finalizeInto(
        self._addressOf(out), maxlen)
    from . import QChar
    return QChar._cuteAt(after), invalidChars, error

  def _finalizeInto(
      self,
      out: Optional[int],
      maxlen: int,
  ) -> Tuple[Optional[int], int, QStringConverter.FinalizeResultError]:
    """Calls Qt's 'finalize(out, maxlen)' taking 'char16_t *' through the
    ritual written by hand, 'out' as an address or None, and gives the
    three members of what Qt gives, 'next' as an address or None. Written
    by hand on 2026-12-12."""
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing this in.
    import ctypes
    invalidChars = ctypes.c_int16(0)
    error = ctypes.c_uint8(0)
    #  FinalizeResult QStringDecoder::finalize(char16_t *out, qsizetype
    #      maxlen), by a ritual written by hand
    after = self.uglySide.call(
        'ritual_cute_string_decoder_finalize',
        out, maxlen, ctypes.addressof(invalidChars),
        ctypes.addressof(error),
    )
    return (
        after, invalidChars.value,
        QStringConverter.FinalizeResultError(error.value))
