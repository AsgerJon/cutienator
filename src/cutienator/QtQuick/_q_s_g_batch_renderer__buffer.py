"""
QSGBatchRenderer::Buffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Buffer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Buffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::Buffer: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Buffer.

  C++ hands a QSGBatchRenderer::Buffer around as a copy, so every C++
  QSGBatchRenderer::Buffer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::Buffer yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::Buffer that Python can read are attributes, 4 in all:
  'size', 'data', 'buf', 'nonDynamicChangeCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::Buffer::~Buffer()': the destructor: Python
    removes its C++ QSGBatchRenderer::Buffer by it, and has no other use for
    it.
  - Qt's 'writes the data member char * QSGBatchRenderer::Buffer::data': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Buffer is created at the first use, not by
    'QSGBatchRenderer::Buffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::Buffer back gives a copy the ritual
    made for Python, in a new cute QSGBatchRenderer::Buffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Buffer'

  #  Qt's '~QSGBatchRenderer::Buffer()'. Naming it makes this a value class:
  #  Python owns every C++ QSGBatchRenderer::Buffer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer6BufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Buffer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  size = Field()
  data = Field()
  buf = Field()
  nonDynamicChangeCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QSGBatchRenderer::Buffer::size'.
    """
    #  reads the data member quint32 QSGBatchRenderer::Buffer::size
    return self.uglySide.call('ritual_get_16QSGBatchRenderer6Buffer4size')

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QSGBatchRenderer::Buffer::data'.
    """
    #  reads the data member char * QSGBatchRenderer::Buffer::data
    return self.uglySide.call('ritual_get_16QSGBatchRenderer6Buffer4data')

  @buf.GET
  def _getBuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSGBatchRenderer::Buffer::buf'.
    """
    #  reads the data member QRhiBuffer * QSGBatchRenderer::Buffer::buf
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer6Buffer3buf')
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @nonDynamicChangeCount.GET
  def _getNonDynamicChangeCount(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBatchRenderer::Buffer::nonDynamicChangeCount'.
    """
    #  reads the data member uint
    #      QSGBatchRenderer::Buffer::nonDynamicChangeCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer6Buffer21nonDynamicChangeCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSGBatchRenderer::Buffer::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member quint32 QSGBatchRenderer::Buffer::size
    self.uglySide.call('ritual_set_16QSGBatchRenderer6Buffer4size', value)

  @buf.SET
  def _setBuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSGBatchRenderer::Buffer::buf'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('buf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSGBatchRenderer::Buffer::buf
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer6Buffer3buf', self._addressOf(value),
    )

  @nonDynamicChangeCount.SET
  def _setNonDynamicChangeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Buffer::nonDynamicChangeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nonDynamicChangeCount', value, int)
    #  writes the data member uint
    #      QSGBatchRenderer::Buffer::nonDynamicChangeCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer6Buffer21nonDynamicChangeCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Buffer:
    """
    Gives a new QSGBatchRenderer::Buffer made by Qt's copy constructor: a C++
    QSGBatchRenderer::Buffer of its own, which Python owns, holding what this
    one holds.
    """
    return Buffer(self)

  def __deepcopy__(self, memo: dict) -> Buffer:
    """As '__copy__': C++ copies a QSGBatchRenderer::Buffer whole."""
    return Buffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Buffer::Buffer()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-buffer.html#Buffer
    """
    #  QSGBatchRenderer::Buffer::Buffer()
    self._noteCreation(Buffer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer6BufferC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Buffer) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Buffer::Buffer(const
    QSGBatchRenderer::Buffer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-buffer.html#Buffer

    Parameters
    ----------

    other : Buffer
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::Buffer, which
      stays Python's own.
    """
    #  QSGBatchRenderer::Buffer::Buffer(const QSGBatchRenderer::Buffer
    #      &other)
    self._noteCreation(Buffer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer6BufferC1ERKS0_',
        self._valueOf(other),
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
