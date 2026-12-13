"""
QTextDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qtextcodec.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QString
  from . import QTextCodec
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QString = WAIT['QString']
  QTextCodec = WAIT['QTextCodec']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextDecoder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextDecoder: a plain Python object standing in front
  of one C++ QTextDecoder.

  Nothing of Qt takes a QTextDecoder over once a program made it, so the C++
  QTextDecoder behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QTextDecoder that has a ritual and that Python can
  call so far, 3 names in all: 'toUnicode', 'hasFailure', 'needsMoreData'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextDecoder::~QTextDecoder()': the destructor: Python removes its
    C++ QTextDecoder by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QTextDecoder is created by 'QTextDecoder(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QTextDecoder a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextDecoder'

  #  Qt's '~QTextDecoder()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QTextDecoder behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN12QTextDecoderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasFailure(self) -> bool:
    """
    Calls Qt's 'bool QTextDecoder::hasFailure() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#hasFailure
    """
    #  bool QTextDecoder::hasFailure() const
    return self.uglySide.call('ritual_ZNK12QTextDecoder10hasFailureEv')

  def needsMoreData(self) -> bool:
    """
    Calls Qt's 'bool QTextDecoder::needsMoreData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#needsMoreData
    """
    #  bool QTextDecoder::needsMoreData() const
    return self.uglySide.call('ritual_ZNK12QTextDecoder13needsMoreDataEv')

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

  @overload(QTextCodec)
  @overload(NoneType)
  def __init__(self, codec: Optional[QTextCodec]) -> None:
    """
    Calls Qt's 'QTextDecoder::QTextDecoder(const QTextCodec *codec)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#QTextDecoder

    Parameters
    ----------

    codec : Optional[QTextCodec]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextDecoder::QTextDecoder(const QTextCodec *codec)
    self._noteCreation(QTextDecoder, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN12QTextDecoderC1EPK10QTextCodec',
        self._addressOf(codec),
    ))
    self._getUglySide()

  @overload(QTextCodec, QStringConverterBase.Flags)
  @overload(NoneType, QStringConverterBase.Flags)
  def __init__(
      self,
      codec: Optional[QTextCodec],
      flags: QStringConverterBase.Flags,
  ) -> None:
    """
    Calls Qt's 'QTextDecoder::QTextDecoder(const QTextCodec *codec,
    QTextCodec::ConversionFlags flags)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#QTextDecoder

    Parameters
    ----------

    codec : Optional[QTextCodec]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QStringConverterBase.Flags
      Passed on as its number.
    """
    #  QTextDecoder::QTextDecoder(const QTextCodec *codec,
    #      QTextCodec::ConversionFlags flags)
    self._noteCreation(QTextDecoder, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN12QTextDecoderC1EPK10QTextCodec6QFlagsIN20QStringConverte'
        'rBase4FlagEE',
        self._addressOf(codec), flags.value,
    ))
    self._getUglySide()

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

  @overload(bytes)
  def toUnicode(self, chars: bytes) -> str:
    """
    Calls Qt's 'QString QTextDecoder::toUnicode(const char *chars, int len)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#toUnicode

    Parameters
    ----------

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextDecoder::toUnicode(const char *chars, int len)
    return self.uglySide.call(
        'ritual_ZN12QTextDecoder9toUnicodeEPKci', chars, len(chars),
    )

  @overload(QByteArray)
  def toUnicode(self, ba: QByteArray) -> str:
    """
    Calls Qt's 'QString QTextDecoder::toUnicode(const QByteArray &ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#toUnicode

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextDecoder::toUnicode(const QByteArray &ba)
    return self.uglySide.call(
        'ritual_ZN12QTextDecoder9toUnicodeERK10QByteArray',
        self._valueOf(ba),
    )

  @overload(QString, bytes)
  @overload(NoneType, bytes)
  def toUnicode(self, target: Optional[QString], chars: bytes) -> None:
    """
    Calls Qt's 'void QTextDecoder::toUnicode(QString *target, const char
    *chars, int len)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextdecoder.html#toUnicode

    Parameters
    ----------

    target : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QTextDecoder::toUnicode(QString *target, const char *chars, int
    #      len)
    self.uglySide.call(
        'ritual_ZN12QTextDecoder9toUnicodeEP7QStringPKci',
        self._addressOf(target), chars, len(chars),
    )
