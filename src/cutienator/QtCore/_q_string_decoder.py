"""
QStringDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter.h, Qt 6.12.0. Changes made here are lost, save
#  'decode', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QStringConverter, QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  call so far, 5 names in all: 'requiredSpace', 'appendToBuffer',
  'invalidateAndReturnNull', 'decodeAsStringImpl', 'decodeAsString'. It can
  be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'FinalizeResultQChar QStringDecoder::finalize(QChar *out, qsizetype
    maxlen)': gives a type Python has no way to take yet.
  - Qt's 'FinalizeResult QStringDecoder::finalize(char16_t *out, qsizetype
    maxlen)': gives a type Python has no way to take yet.
  - Qt's 'FinalizeResult QStringDecoder::finalize()': gives a type Python has
    no way to take yet.
  - Qt's 'QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView
    data)': gives a type Python has no way to take yet.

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
  - Python never removes the C++ QStringDecoder.
  - Each name of Qt's QStringDecoder that has no cute function yet,
    'decoderForHtml', 'finalize', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's 'decode', which gives a struct template, 'EncodedData', that has
    no cute class, is written by hand: 'decoder.decode(ba)' takes bytes, a
    QByteArray or a QByteArrayView and gives the text, a str, as C++ gets
    it by taking Qt's result as a QString. It is Qt's own line in Python,
    on 'decodeAsString', and has no ritual of its own. A str is refused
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
  __qt_class__ = 'QStringDecoder'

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

  @overload(QChar, QByteArrayView)
  @overload(NoneType, QByteArrayView)
  def appendToBuffer(
      self,
      out: Optional[QChar],
      ba: QByteArrayView,
  ) -> Optional[QChar]:
    """
    Calls Qt's 'QChar *QStringDecoder::appendToBuffer(QChar *out,
    QByteArrayView ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#appendToBuffer

    Parameters
    ----------

    out : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ba : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChar *QStringDecoder::appendToBuffer(QChar *out, QByteArrayView ba)
    address = self.uglySide.call(
        'ritual_ZN14QStringDecoder14appendToBufferEP5QChar14QByteArrayView',
        self._addressOf(out), self._valueOf(ba),
    )
    from . import QChar
    return QChar._cuteAt(address)

  def invalidateAndReturnNull(self) -> str:
    """
    Calls Qt's 'QString QStringDecoder::invalidateAndReturnNull()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringdecoder.html#invalidateAndReturnNull

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QStringDecoder::invalidateAndReturnNull()
    return self.uglySide.call(
        'ritual_ZN14QStringDecoder23invalidateAndReturnNullEv',
    )

  @overload(QByteArrayView)
  def decodeAsStringImpl(self, in_: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QStringDecoder::decodeAsStringImpl(QByteArrayView
    in)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringdecoder.html#decodeAsStringImpl

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QStringDecoder::decodeAsStringImpl(QByteArrayView in)
    return self.uglySide.call(
        'ritual_ZN14QStringDecoder18decodeAsStringImplE14QByteArrayView',
        self._valueOf(in_),
    )

  @overload(QByteArrayView)
  def decodeAsString(self, in_: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QStringDecoder::decodeAsString(QByteArrayView in)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decodeAsString

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QStringDecoder::decodeAsString(QByteArrayView in)
    return self.uglySide.call(
        'ritual_ZN14QStringDecoder14decodeAsStringE14QByteArrayView',
        self._valueOf(in_),
    )

  @overload(QByteArrayView)
  def decode(self, ba: QByteArrayView) -> str:
    """
    Decodes bytes into text, as Qt's 'EncodedData<QByteArrayView>
    QStringDecoder::decode(QByteArrayView ba)' taken as a QString: 'text =
    decoder.decode(view)'. Written by hand, in Python as Qt's own line, on
    'decodeAsString'.

    Qt's own words: https://doc.qt.io/qt-6/qstringdecoder.html#decode

    What comes back
    ---------------

    Qt gives an 'EncodedData', a struct template that has no cute class:
    it holds the decoder and the bytes, and decodes them only when C++
    takes it as a QString, by 'decodeAsString'. Python has nothing that
    waits, so the bytes are decoded at the call, by 'decodeAsString' as
    well, and the text comes back as a str. As in C++, the decoder keeps
    what a letter cut short at the end needs, for the next call.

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
    #  QStringDecoder::EncodedData<QByteArrayView>::operator QString() const
    return self.decodeAsString(ba)

  @overload(bytes)
  @overload(WAIT['QByteArray'])
  def decode(self, ba: object) -> str:
    """
    Decodes bytes into text, as Qt's 'EncodedData<const QByteArray &>
    QStringDecoder::decode(const QByteArray &ba)' taken as a QString: 'text
    = decoder.decode(b"abc")'. Written by hand, in Python as Qt's own
    line, on 'decodeAsString'; see 'decode' with a QByteArrayView for what
    comes back.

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
    #      const
    return self.decodeAsString(view)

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
  def decoderForHtml(*__, **_) -> Never:
    """
    Qt's 'QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView
    data)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringDecoder.decoderForHtml' has no cute function yet. Qt's "
        "'QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView "
        "data)': gives a type Python has no way to take yet.")

  @staticmethod
  def finalize(*__, **_) -> Never:
    """
    - Qt's 'FinalizeResultQChar QStringDecoder::finalize(QChar *out,
      qsizetype maxlen)': gives a type Python has no way to take yet.
    - Qt's 'FinalizeResult QStringDecoder::finalize(char16_t *out, qsizetype
      maxlen)': gives a type Python has no way to take yet.
    - Qt's 'FinalizeResult QStringDecoder::finalize()': gives a type Python
      has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringDecoder.finalize' has no cute function yet. Qt's "
        "'FinalizeResultQChar QStringDecoder::finalize(QChar *out, "
        "qsizetype maxlen)': gives a type Python has no way to take yet. "
        "Qt's 'FinalizeResult QStringDecoder::finalize(char16_t *out, "
        "qsizetype maxlen)': gives a type Python has no way to take yet. "
        "Qt's 'FinalizeResult QStringDecoder::finalize()': gives a type "
        "Python has no way to take yet.")
