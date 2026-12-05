"""
QSSGRhiBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiBuffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtGui import QRhiBuffer, QRhiCommandBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGRhiContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRhiContext = WAIT['QSSGRhiContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiBuffer: a plain Python object standing in
  front of one C++ QSSGRhiBuffer.

  What exists
  -----------

  Every function of Qt's QSSGRhiBuffer that has a ritual and that Python can
  call so far, 4 names in all: 'buffer', 'stride', 'numVertices',
  'indexFormat'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSSGRhiBuffer that Python can read are attributes, 4
  in all: 'm_context', 'm_buffer', 'm_stride', 'm_indexFormat'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiBuffer::~QSSGRhiBuffer()': the destructor: Python never
    removes a C++ QSSGRhiBuffer.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRhiBuffer is created at the first use, not by
    'QSSGRhiBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRhiBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiBuffer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_context = Field()
  m_buffer = Field()
  m_stride = Field()
  m_indexFormat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRhiContext]:
    """
    Reads Qt's data member 'QSSGRhiContext & QSSGRhiBuffer::m_context'.
    """
    #  reads the data member QSSGRhiContext & QSSGRhiBuffer::m_context
    address = self.uglySide.call('ritual_get_13QSSGRhiBuffer9m_context')
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  @m_buffer.GET
  def _getM_buffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSSGRhiBuffer::m_buffer'.
    """
    #  reads the data member QRhiBuffer * QSSGRhiBuffer::m_buffer
    address = self.uglySide.call('ritual_get_13QSSGRhiBuffer8m_buffer')
    return QRhiBuffer._cuteAt(address)

  @m_stride.GET
  def _getM_stride(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRhiBuffer::m_stride'.
    """
    #  reads the data member quint32 QSSGRhiBuffer::m_stride
    return self.uglySide.call('ritual_get_13QSSGRhiBuffer8m_stride')

  @m_indexFormat.GET
  def _getM_indexFormat(self) -> QRhiCommandBuffer.IndexFormat:
    """
    Reads Qt's data member 'QRhiCommandBuffer::IndexFormat
    QSSGRhiBuffer::m_indexFormat'.
    """
    #  reads the data member QRhiCommandBuffer::IndexFormat
    #      QSSGRhiBuffer::m_indexFormat
    return QRhiCommandBuffer.IndexFormat(self.uglySide.call(
        'ritual_get_13QSSGRhiBuffer13m_indexFormat',
    ))

  def buffer(self) -> Optional[QRhiBuffer]:
    """
    Calls Qt's 'QRhiBuffer *QSSGRhiBuffer::buffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhibuffer.html#buffer

    Returns
    -------

    Optional[QRhiBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiBuffer *QSSGRhiBuffer::buffer() const
    address = self.uglySide.call('ritual_ZNK13QSSGRhiBuffer6bufferEv')
    return QRhiBuffer._cuteAt(address)

  def stride(self) -> int:
    """
    Calls Qt's 'quint32 QSSGRhiBuffer::stride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhibuffer.html#stride
    """
    #  quint32 QSSGRhiBuffer::stride() const
    return self.uglySide.call('ritual_ZNK13QSSGRhiBuffer6strideEv')

  def numVertices(self) -> int:
    """
    Calls Qt's 'quint32 QSSGRhiBuffer::numVertices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhibuffer.html#numVertices
    """
    #  quint32 QSSGRhiBuffer::numVertices() const
    return self.uglySide.call('ritual_ZNK13QSSGRhiBuffer11numVerticesEv')

  def indexFormat(self) -> QRhiCommandBuffer.IndexFormat:
    """
    Calls Qt's 'QRhiCommandBuffer::IndexFormat QSSGRhiBuffer::indexFormat()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhibuffer.html#indexFormat

    Returns
    -------

    QRhiCommandBuffer.IndexFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiCommandBuffer.IndexFormat(number)' gives.
    """
    #  QRhiCommandBuffer::IndexFormat QSSGRhiBuffer::indexFormat() const
    return QRhiCommandBuffer.IndexFormat(self.uglySide.call(
        'ritual_ZNK13QSSGRhiBuffer11indexFormatEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buffer.SET
  def _setM_buffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSSGRhiBuffer::m_buffer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('m_buffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSSGRhiBuffer::m_buffer
    self.uglySide.call(
        'ritual_set_13QSSGRhiBuffer8m_buffer', self._addressOf(value),
    )

  @m_stride.SET
  def _setM_stride(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRhiBuffer::m_stride'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stride', value, int)
    #  writes the data member quint32 QSSGRhiBuffer::m_stride
    self.uglySide.call('ritual_set_13QSSGRhiBuffer8m_stride', value)

  @m_indexFormat.SET
  def _setM_indexFormat(self, value: QRhiCommandBuffer.IndexFormat) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer::IndexFormat
    QSSGRhiBuffer::m_indexFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiCommandBuffer.IndexFormat):
      raise TypeException(
          'm_indexFormat', value, QRhiCommandBuffer.IndexFormat)
    #  writes the data member QRhiCommandBuffer::IndexFormat
    #      QSSGRhiBuffer::m_indexFormat
    self.uglySide.call(
        'ritual_set_13QSSGRhiBuffer13m_indexFormat', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRhiContext, QRhiBuffer.Type, QRhiBuffer.UsageFlags, int, int)
  @overload(
      QSSGRhiContext, QRhiBuffer.Type, QRhiBuffer.UsageFlags, int, int,
      QRhiCommandBuffer.IndexFormat,
  )
  def __init__(
      self,
      context: QSSGRhiContext,
      type: QRhiBuffer.Type,
      usageMask: QRhiBuffer.UsageFlags,
      stride: int,
      size: int,
      indexFormat: QRhiCommandBuffer.IndexFormat = (
          QRhiCommandBuffer.IndexFormat.IndexUInt16),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiBuffer::QSSGRhiBuffer(QSSGRhiContext &context, QRhiBuffer::Type
    type, QRhiBuffer::UsageFlags usageMask, quint32 stride, qsizetype size,
    QRhiCommandBuffer::IndexFormat indexFormat)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhibuffer.html#QSSGRhiBuffer

    Parameters
    ----------

    context : QSSGRhiContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : QRhiBuffer.Type
      Passed on as its number.

    usageMask : QRhiBuffer.UsageFlags
      Passed on as its number.

    stride : int
      Passed on as it is.

    size : int
      Passed on as it is.

    indexFormat : QRhiCommandBuffer.IndexFormat
      Passed on as its number. May be left out, as in Qt: it is then
      QRhiCommandBuffer.IndexFormat.IndexUInt16.
    """
    #  QSSGRhiBuffer::QSSGRhiBuffer(QSSGRhiContext &context, QRhiBuffer::Type
    #      type, QRhiBuffer::UsageFlags usageMask, quint32 stride, qsizetype
    #      size, QRhiCommandBuffer::IndexFormat indexFormat)
    self._noteCreation(QSSGRhiBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGRhiBufferC1ER14QSSGRhiContextN10QRhiBuffer4TypeE6QF'
        'lagsINS2_9UsageFlagEEjxN17QRhiCommandBuffer11IndexFormatE',
        self._addressOf(context), type.value, usageMask.value, stride, size,
        indexFormat.value,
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
