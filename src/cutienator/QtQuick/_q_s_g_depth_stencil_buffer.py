"""
QSGDepthStencilBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultrendercontext_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDepthStencilBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiRenderBuffer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderBuffer = WAIT['QRhiRenderBuffer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDepthStencilBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGDepthStencilBuffer: a plain Python object standing
  in front of one C++ QSGDepthStencilBuffer.

  C++ hands a QSGDepthStencilBuffer around as a copy, so every C++
  QSGDepthStencilBuffer behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGDepthStencilBuffer yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QSGDepthStencilBuffer
  that Python can read are attributes, 2 in all: 'ds', 'rc'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDepthStencilBuffer::~QSGDepthStencilBuffer()': the destructor:
    Python removes its C++ QSGDepthStencilBuffer by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGDepthStencilBuffer is created at the first use, not by
    'QSGDepthStencilBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGDepthStencilBuffer back gives a copy the ritual
    made for Python, in a new cute QSGDepthStencilBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDepthStencilBuffer'

  #  What C++ makes a QSGDepthStencilBuffer of, unasked, where a
  #  QSGDepthStencilBuffer is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSGDepthStencilBuffer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiRenderBuffer',)

  #  Qt's '~QSGDepthStencilBuffer()'. Naming it makes this a value class:
  #  Python owns every C++ QSGDepthStencilBuffer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSGDepthStencilBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDepthStencilBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ds = Field()
  rc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ds.GET
  def _getDs(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer * QSGDepthStencilBuffer::ds'.
    """
    #  reads the data member QRhiRenderBuffer * QSGDepthStencilBuffer::ds
    address = self.uglySide.call('ritual_get_21QSGDepthStencilBuffer2ds')
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @rc.GET
  def _getRc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGDepthStencilBuffer::rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGDepthStencilBuffer::rc
    address = self.uglySide.call('ritual_get_21QSGDepthStencilBuffer2rc')
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ds.SET
  def _setDs(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer * QSGDepthStencilBuffer::ds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException('ds', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer * QSGDepthStencilBuffer::ds
    self.uglySide.call(
        'ritual_set_21QSGDepthStencilBuffer2ds', self._addressOf(value),
    )

  @rc.SET
  def _setRc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGDepthStencilBuffer::rc'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGDepthStencilBuffer::rc
    self.uglySide.call(
        'ritual_set_21QSGDepthStencilBuffer2rc', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGDepthStencilBuffer:
    """
    Gives a new QSGDepthStencilBuffer made by Qt's copy constructor: a C++
    QSGDepthStencilBuffer of its own, which Python owns, holding what this
    one holds.
    """
    return QSGDepthStencilBuffer(self)

  def __deepcopy__(self, memo: dict) -> QSGDepthStencilBuffer:
    """As '__copy__': C++ copies a QSGDepthStencilBuffer whole."""
    return QSGDepthStencilBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGDepthStencilBuffer::QSGDepthStencilBuffer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdepthstencilbuffer.html#QSGDepthStencilBuffer
    """
    #  QSGDepthStencilBuffer::QSGDepthStencilBuffer()
    self._noteCreation(QSGDepthStencilBuffer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGDepthStencilBufferC1Ev',
    ))

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def __init__(self, ds: Optional[QRhiRenderBuffer]) -> None:
    """
    Notes what was given, for Qt's
    'QSGDepthStencilBuffer::QSGDepthStencilBuffer(QRhiRenderBuffer *ds)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdepthstencilbuffer.html#QSGDepthStencilBuffer

    Parameters
    ----------

    ds : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGDepthStencilBuffer::QSGDepthStencilBuffer(QRhiRenderBuffer *ds)
    self._noteCreation(QSGDepthStencilBuffer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGDepthStencilBufferC1EP16QRhiRenderBuffer',
        self._addressOf(ds),
    ))

  @overload(THIS)
  def __init__(self, other: QSGDepthStencilBuffer) -> None:
    """
    Notes what was given, for Qt's
    'QSGDepthStencilBuffer::QSGDepthStencilBuffer(const QSGDepthStencilBuffer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdepthstencilbuffer.html#QSGDepthStencilBuffer

    Parameters
    ----------

    other : QSGDepthStencilBuffer
      Passed on as a value: Qt reads the C++ QSGDepthStencilBuffer, which
      stays Python's own.
    """
    #  QSGDepthStencilBuffer::QSGDepthStencilBuffer(const
    #      QSGDepthStencilBuffer &other)
    self._noteCreation(QSGDepthStencilBuffer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGDepthStencilBufferC1ERKS_',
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
