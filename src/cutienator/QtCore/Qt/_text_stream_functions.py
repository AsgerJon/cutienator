"""
Qt's functions of the namespace 'Qt' put into a QTextStream, as 'Qt::endl',
which belong to no class: 24.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from .. import QTextStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional


class _Function(BaseObject, metaclass=MetaCute):
  """
  What stands behind the functions of this file. Each takes a QTextStream and
  gives it back, so a program writes it into the stream, as in C++:

    stream << Qt.hex << 255 << Qt.endl

  A QDebug takes them the same way.
  """

  @staticmethod
  def _run(name: str, stream: QTextStream) -> QTextStream:
    """Has Qt's function of that name work on the stream."""
    Rituals.callFrom(
        'QtCore', 'ritual_cute_text_stream_function',
        CuteMixin._lentAddressOf(stream), name.encode('ascii'),
    )
    return stream

  @staticmethod
  def _nameOf(function: Any) -> Optional[str]:
    """Gives the name of one of these functions, or None for anything else: a
    QDebug hands Qt's own function to the stream inside of it."""
    name = getattr(function, '__name__', None)
    if getattr(function, '__self__', None) is not _Function:
      return None
    return name

  @staticmethod
  @overload(QTextStream)
  def bin(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::bin(QTextStream &stream)': whole numbers are
    written in base 2 from here on, as 'stream.setIntegerBase(2)'. Put into a
    stream: 'stream << Qt.bin'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#bin

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::bin(QTextStream &stream)
    return _Function._run('bin', stream)

  @staticmethod
  @overload(QTextStream)
  def oct(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::oct(QTextStream &stream)': whole numbers are
    written in base 8 from here on, as 'stream.setIntegerBase(8)'. Put into a
    stream: 'stream << Qt.oct'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#oct

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::oct(QTextStream &stream)
    return _Function._run('oct', stream)

  @staticmethod
  @overload(QTextStream)
  def dec(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::dec(QTextStream &stream)': whole numbers are
    written in base 10 from here on, as 'stream.setIntegerBase(10)'. Put into
    a stream: 'stream << Qt.dec'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#dec

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::dec(QTextStream &stream)
    return _Function._run('dec', stream)

  @staticmethod
  @overload(QTextStream)
  def hex(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::hex(QTextStream &stream)': whole numbers are
    written in base 16 from here on, as 'stream.setIntegerBase(16)'. Put into
    a stream: 'stream << Qt.hex'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#hex

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::hex(QTextStream &stream)
    return _Function._run('hex', stream)

  @staticmethod
  @overload(QTextStream)
  def showbase(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::showbase(QTextStream &stream)': whole
    numbers are written with their base in front, as '0xff', from here on,
    'QTextStream.ShowBase' is put into its 'numberFlags()'. Put into a
    stream: 'stream << Qt.showbase'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#showbase

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::showbase(QTextStream &stream)
    return _Function._run('showbase', stream)

  @staticmethod
  @overload(QTextStream)
  def forcesign(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::forcesign(QTextStream &stream)': numbers
    above 0 are written with a '+' from here on, 'QTextStream.ForceSign' is
    put into its 'numberFlags()'. Put into a stream: 'stream <<
    Qt.forcesign'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#forcesign

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::forcesign(QTextStream &stream)
    return _Function._run('forcesign', stream)

  @staticmethod
  @overload(QTextStream)
  def forcepoint(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::forcepoint(QTextStream &stream)': numbers
    with a fraction are written with their point, also where nothing follows
    it, from here on, 'QTextStream.ForcePoint' is put into its
    'numberFlags()'. Put into a stream: 'stream << Qt.forcepoint'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#forcepoint

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::forcepoint(QTextStream &stream)
    return _Function._run('forcepoint', stream)

  @staticmethod
  @overload(QTextStream)
  def noshowbase(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::noshowbase(QTextStream &stream)': whole
    numbers are written without their base in front from here on, as in a new
    stream, 'QTextStream.ShowBase' is taken out of its 'numberFlags()'. Put
    into a stream: 'stream << Qt.noshowbase'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#noshowbase

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::noshowbase(QTextStream &stream)
    return _Function._run('noshowbase', stream)

  @staticmethod
  @overload(QTextStream)
  def noforcesign(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::noforcesign(QTextStream &stream)': numbers
    above 0 are written without a '+' from here on, as in a new stream,
    'QTextStream.ForceSign' is taken out of its 'numberFlags()'. Put into a
    stream: 'stream << Qt.noforcesign'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#noforcesign

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::noforcesign(QTextStream &stream)
    return _Function._run('noforcesign', stream)

  @staticmethod
  @overload(QTextStream)
  def noforcepoint(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::noforcepoint(QTextStream &stream)': a point
    nothing follows is left out from here on, as in a new stream,
    'QTextStream.ForcePoint' is taken out of its 'numberFlags()'. Put into a
    stream: 'stream << Qt.noforcepoint'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#noforcepoint

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::noforcepoint(QTextStream &stream)
    return _Function._run('noforcepoint', stream)

  @staticmethod
  @overload(QTextStream)
  def uppercasebase(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::uppercasebase(QTextStream &stream)': the
    base in front of a whole number is written in capitals, as '0Xff', from
    here on, 'QTextStream.UppercaseBase' is put into its 'numberFlags()'. Put
    into a stream: 'stream << Qt.uppercasebase'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#uppercasebase

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::uppercasebase(QTextStream &stream)
    return _Function._run('uppercasebase', stream)

  @staticmethod
  @overload(QTextStream)
  def uppercasedigits(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::uppercasedigits(QTextStream &stream)': the
    digits above 9 are written in capitals, as 'FF', from here on,
    'QTextStream.UppercaseDigits' is put into its 'numberFlags()'. Put into a
    stream: 'stream << Qt.uppercasedigits'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#uppercasedigits

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::uppercasedigits(QTextStream &stream)
    return _Function._run('uppercasedigits', stream)

  @staticmethod
  @overload(QTextStream)
  def lowercasebase(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::lowercasebase(QTextStream &stream)': the
    base in front of a whole number is written in small letters from here on,
    as in a new stream, 'QTextStream.UppercaseBase' is taken out of its
    'numberFlags()'. Put into a stream: 'stream << Qt.lowercasebase'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#lowercasebase

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::lowercasebase(QTextStream &stream)
    return _Function._run('lowercasebase', stream)

  @staticmethod
  @overload(QTextStream)
  def lowercasedigits(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::lowercasedigits(QTextStream &stream)': the
    digits above 9 are written in small letters from here on, as in a new
    stream, 'QTextStream.UppercaseDigits' is taken out of its
    'numberFlags()'. Put into a stream: 'stream << Qt.lowercasedigits'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#lowercasedigits

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::lowercasedigits(QTextStream &stream)
    return _Function._run('lowercasedigits', stream)

  @staticmethod
  @overload(QTextStream)
  def fixed(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::fixed(QTextStream &stream)': numbers with a
    fraction are written as '0.500000' from here on, as
    'stream.setRealNumberNotation(QTextStream.FixedNotation)'. Put into a
    stream: 'stream << Qt.fixed'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#fixed

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::fixed(QTextStream &stream)
    return _Function._run('fixed', stream)

  @staticmethod
  @overload(QTextStream)
  def scientific(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::scientific(QTextStream &stream)': numbers
    with a fraction are written as '5.000000e-01' from here on, as
    'stream.setRealNumberNotation(QTextStream.ScientificNotation)'. Put into
    a stream: 'stream << Qt.scientific'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#scientific

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::scientific(QTextStream &stream)
    return _Function._run('scientific', stream)

  @staticmethod
  @overload(QTextStream)
  def left(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::left(QTextStream &stream)': what is written
    stands at the left of its field from here on, as
    'stream.setFieldAlignment(QTextStream.AlignLeft)'. Put into a stream:
    'stream << Qt.left'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#left

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::left(QTextStream &stream)
    return _Function._run('left', stream)

  @staticmethod
  @overload(QTextStream)
  def right(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::right(QTextStream &stream)': what is written
    stands at the right of its field from here on, as
    'stream.setFieldAlignment(QTextStream.AlignRight)'. Put into a stream:
    'stream << Qt.right'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#right

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::right(QTextStream &stream)
    return _Function._run('right', stream)

  @staticmethod
  @overload(QTextStream)
  def center(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::center(QTextStream &stream)': what is
    written stands in the middle of its field from here on, as
    'stream.setFieldAlignment(QTextStream.AlignCenter)'. Put into a stream:
    'stream << Qt.center'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#center

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::center(QTextStream &stream)
    return _Function._run('center', stream)

  @staticmethod
  @overload(QTextStream)
  def endl(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::endl(QTextStream &stream)': ends the line
    and writes all the stream holds to its device. Put into a stream: 'stream
    << Qt.endl'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#endl

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::endl(QTextStream &stream)
    return _Function._run('endl', stream)

  @staticmethod
  @overload(QTextStream)
  def flush(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::flush(QTextStream &stream)': writes all the
    stream holds to its device, as 'stream.flush()'. Put into a stream:
    'stream << Qt.flush'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#flush

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::flush(QTextStream &stream)
    return _Function._run('flush', stream)

  @staticmethod
  @overload(QTextStream)
  def reset(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::reset(QTextStream &stream)': the stream
    writes numbers and fields as a new one does from here on, as
    'stream.reset()'. Put into a stream: 'stream << Qt.reset'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#reset

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::reset(QTextStream &stream)
    return _Function._run('reset', stream)

  @staticmethod
  @overload(QTextStream)
  def bom(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::bom(QTextStream &stream)': the stream begins
    with the byte order mark of its encoding, where nothing is written yet,
    as 'stream.setGenerateByteOrderMark(True)'. Put into a stream: 'stream <<
    Qt.bom'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#bom

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::bom(QTextStream &stream)
    return _Function._run('bom', stream)

  @staticmethod
  @overload(QTextStream)
  def ws(stream: QTextStream) -> QTextStream:
    """
    Calls Qt's 'QTextStream &Qt::ws(QTextStream &stream)': reads over the
    blanks and line ends the stream stands at, as 'stream.skipWhiteSpace()'.
    Put into a stream: 'stream >> Qt.ws'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#ws

    Parameters
    ----------

    stream : QTextStream
      Lent for the call.

    Returns
    -------

    QTextStream
      The same stream.
    """
    #  QTextStream &Qt::ws(QTextStream &stream)
    return _Function._run('ws', stream)

bin = _Function.bin
oct = _Function.oct
dec = _Function.dec
hex = _Function.hex
showbase = _Function.showbase
forcesign = _Function.forcesign
forcepoint = _Function.forcepoint
noshowbase = _Function.noshowbase
noforcesign = _Function.noforcesign
noforcepoint = _Function.noforcepoint
uppercasebase = _Function.uppercasebase
uppercasedigits = _Function.uppercasedigits
lowercasebase = _Function.lowercasebase
lowercasedigits = _Function.lowercasedigits
fixed = _Function.fixed
scientific = _Function.scientific
left = _Function.left
right = _Function.right
center = _Function.center
endl = _Function.endl
flush = _Function.flush
reset = _Function.reset
bom = _Function.bom
ws = _Function.ws
