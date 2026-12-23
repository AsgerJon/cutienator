"""
QRhiReadbackResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiReadbackResult in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
import itertools
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import BytesLike, CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QByteArray, QSize
from . import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, Optional, Tuple


class QRhiReadbackResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiReadbackResult: what Qt's rendering layer writes
  into as it reads a texture or a buffer back, from the memory of the
  graphics card to that of the program. A program makes one, sets
  'completed' to the function it wants called, and hands it to
  'QRhiResourceUpdateBatch.readBackTexture' or 'readBackBuffer':

    result = QRhiReadbackResult()
    result.completed = lambda: print(result.pixelSize, result.data)
    batch.readBackTexture(QRhiReadbackDescription(texture), result)

  A struct of C++ with data members alone. C++ copies one whole, so every
  C++ object behind a cute one is Python's own: it is removed, by the ritual
  named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 4 in all, named here with
  what each holds in one just made: 'completed' (None), 'format'
  ('QRhiTexture.Format.UnknownFormat'), 'pixelSize' (a QSize that is not
  valid), 'data' (no bytes); see the section 'NAMESPACE'. It can be made
  from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Qt does not write at once: first the batch is handed to a command
    buffer, and then the graphics card has to come to it. Qt has written
    when it calls 'completed', at the latest after 'QRhi.finish()' or once
    'QRhi.ResourceLimit.MaxAsyncReadbackFrames' frames were drawn and
    another begun.
  - A program need not keep the result until then: cutienator holds it from
    'readBackTexture' or 'readBackBuffer' on until Qt has written, or until
    the batch is given back unused by 'release()'.
  - 'completed' is called with nothing, on the thread the QRhi works on.
    What it raises is raised where Python next comes back from Qt, as with
    every function Qt calls.
  - 'data' is raw bytes, row after row, as the graphics card has them: those
    of a texture of 'Format.RGBA8' are the pixels of a QImage of
    'Format_RGBA8888'. Reading a buffer sets 'data' alone.
  - 'data' and 'pixelSize' stand for the member itself: a change made
    through one changes this result. 'bytes(result.data.data())' is a copy
    of the bytes.
  - Qt writes no '==' for the struct: two cute objects are equal where they
    are one object, as Python has it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiReadbackResult'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_readback_result_drop'

  #  Fallback Variables

  #  Private Variables
  #  The function the program set as 'completed'. The C++ member is a
  #  functor of cutienator, which comes back here; see '_cuteReadbacks'.
  __completed_function__ = None

  #  Public Variables
  #  The data members of the struct, each read and written where the C++
  #  object is.
  completed = Field()
  format = Field()
  pixelSize = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @completed.GET
  def _getCompleted(self) -> Optional[Callable]:
    """
    Gives the function of Python the program set for Qt's data member
    'std::function<void()> QRhiReadbackResult::completed', or None.
    """
    return self.__completed_function__

  @format.GET
  def _getFormat(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format QRhiReadbackResult::format':
    the format of the texture that was read.
    """
    #  reads the data member QRhiTexture::Format QRhiReadbackResult::format
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_cute_rhi_readback_result_format',
    ))

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QRhiReadbackResult::pixelSize' in place:
    how many pixels were read, across and down. What it gives stands for the
    member itself, and a change made through it changes this result. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSize QRhiReadbackResult::pixelSize
    address = self.uglySide.call(
        'ritual_cute_rhi_readback_result_pixel_size')
    return QSize._cuteInside(address, self)

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRhiReadbackResult::data' in place:
    the bytes that were read. What it gives stands for the member itself,
    and a change made through it changes this result. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QRhiReadbackResult::data
    address = self.uglySide.call('ritual_cute_rhi_readback_result_data')
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @completed.SET
  def _setCompleted(self, value: Optional[Callable]) -> None:
    """
    Sets the function Qt calls once it has written; None for none. It may be
    set until Qt calls it. What cannot be called is refused with
    'TypeException'.
    """
    if value is not None and not callable(value):
      raise TypeException('completed', value, Callable, type(None))
    self.__completed_function__ = value

  @format.SET
  def _setFormat(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format
    QRhiReadbackResult::format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('format', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format QRhiReadbackResult::format
    self.uglySide.call(
        'ritual_cute_rhi_readback_result_set_format',
        self._namedNumber('format', value),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QRhiReadbackResult::pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QRhiReadbackResult::pixelSize
    self.uglySide.call(
        'ritual_cute_rhi_readback_result_set_pixel_size',
        self._valueOf(value),
    )

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiReadbackResult::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QRhiReadbackResult::data
    self.uglySide.call(
        'ritual_cute_rhi_readback_result_set_data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiReadbackResult:
    """
    Gives a new QRhiReadbackResult made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiReadbackResult(self)

  def __deepcopy__(self, memo: dict) -> QRhiReadbackResult:
    """As '__copy__': C++ copies a QRhiReadbackResult whole."""
    return QRhiReadbackResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackResult::QRhiReadbackResult()', which is called at the first
    use: no function, no format, no size and no bytes.
    """
    #  QRhiReadbackResult::QRhiReadbackResult()
    self._noteCreation(
        QRhiReadbackResult, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_readback_result_new',
            self._calledBack(),
        ))

  @overload(THIS)
  def __init__(self, other: QRhiReadbackResult) -> None:
    """
    Calls C++'s copy constructor of QRhiReadbackResult at once, as C++ does:
    it reads what it is handed as it is now, the function of 'other' too. Qt
    writes what it was asked to read into 'other' alone.

    Parameters
    ----------

    other : QRhiReadbackResult
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiReadbackResult::QRhiReadbackResult(const QRhiReadbackResult
    #      &other)
    self._noteCreation(QRhiReadbackResult, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_readback_result_copy',
        self._valueOf(other), self._calledBack(),
    ))
    self._getUglySide()
    self.completed = other.completed

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _calledBack() -> int:
    """Gives the address of the function of C that every result has Qt call
    once it has written; see '_cuteReadbacks'."""
    call = QRhiReadbackResult._cuteReadbacks()[1]
    return ctypes.cast(call, ctypes.c_void_p).value

  @staticmethod
  def _cuteReadbacks() -> Tuple[Dict[int, Tuple], Any, Iterator]:
    """
    Gives what every read-back goes through, made once and kept by the
    module, as C++ holds only addresses: the results Qt has yet to write
    into, each with its address, by a number of its own; the function of C
    Qt calls once it has written; and the numbers to come. A result is held
    here once for each time it was asked for; see
    'QRhiResourceUpdateBatch._holdResult'.
    """
    state = globals().get('__cute_readbacks__', None)
    if state is None:
      waiting = dict()

      def call(address: int) -> None:
        """Lets go of a result Qt has written into, and runs the function
        the program set on it, for Qt."""
        for number, (held, result) in [*waiting.items()]:
          if held == address:
            waiting.pop(number, None)
            break
        else:
          return
        completed = result.completed
        if completed is None or Rituals.hasKeptException():
          return
        try:
          completed()
        except BaseException as exception:
          Rituals.keepException(exception)

      state = (
          waiting,
          ctypes.CFUNCTYPE(None, ctypes.c_void_p)(call),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__cute_readbacks__', state)
    return state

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
