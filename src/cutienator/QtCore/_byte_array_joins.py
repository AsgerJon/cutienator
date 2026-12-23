"""
What a list of QByteArray of Qt has beyond any other list.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of its own in Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT, char
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Union

  from . import QByteArray, QByteArrayView
else:
  #  The cute classes this file names and is not built on; see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']


class ByteArrayJoins(QList):
  """
  What 'QList[QByteArray]', Qt's QByteArrayList, is built on. Qt's class
  template 'QList' gives its specialization for QByteArray three functions
  more, by 'QListSpecialMethods<QByteArray>', all of them 'join':

    lines = QByteArrayList([b'ab', b'cd'])
    lines.join(), lines.join(b', '), lines.join(0)

  'QList._createNamedSpecialization' builds the specialization on this
  class. A program has no use for it by itself: it is a list of nothing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(char)
  @overload(QByteArray)
  @overload(QByteArrayView)
  def join(
      self,
      sep: Union[str, int, bytes, QByteArray, QByteArrayView] = b'',
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArrayList::join(QByteArrayView sep) const',
    and does by it what its forms for a QByteArray and for a 'char' do: all
    arrays of the list as one, with the separator between each two.

    Qt's own words: https://doc.qt.io/qt-6/qbytearraylist.html#join

    Parameters
    ----------

    sep : Union[str, int, bytes, QByteArray, QByteArrayView]
      What stands between two of them: bytes of any sort, one 'char' as a
      number from 0 to 255 or a letter of Latin-1, or a longer text, for its
      bytes in UTF-8. May be left out, as in Qt: it is then nothing.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'sep' is a number that is no byte, or a letter Latin-1 does not have.

    MemoryError
      The system has no room for so many bytes: C++ would end the program.
    """
    if isinstance(sep, str) and len(sep) != 1:
      sep = self._bytesOf(sep)
    elif isinstance(sep, (str, int)):
      sep = char.byteOf('sep', sep)
    sep = bytes(sep)
    self._roomFor(self.uglySide.call(
        'ritual_cute_byte_array_list_join_size', len(sep),
    ), 1, 'QByteArrayList::join')
    #  QByteArray QByteArrayList::join(QByteArrayView sep) const
    address = self.uglySide.call(
        'ritual_cute_byte_array_list_join', sep, len(sep),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)
