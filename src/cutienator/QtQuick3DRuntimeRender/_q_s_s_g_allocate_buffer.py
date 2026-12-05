"""
QSSGAllocateBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGAllocateBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGRenderTextureCoordOp
from ..QtQuick3DUtils import QSSGRenderTextureFilterOp
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
  from . import QSSGAllocateBufferFlags
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']
  QSSGAllocateBufferFlags = WAIT['QSSGAllocateBufferFlags']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']


class QSSGAllocateBuffer(QSSGCommand):
  """
  The cute side of Qt's QSSGAllocateBuffer: a plain Python object standing in
  front of one C++ QSSGAllocateBuffer.

  It is built on the cute 'QSSGCommand', as Qt's QSSGAllocateBuffer is built
  on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGAllocateBuffer around as a copy, so every C++
  QSSGAllocateBuffer behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGAllocateBuffer that has a ritual and that Python
  can call so far, 1 name in all: 'addDebug'. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QSSGAllocateBuffer that
  Python can read are attributes, 6 in all: 'm_name', 'm_format',
  'm_filterOp', 'm_texCoordOp', 'm_sizeMultiplier', 'm_bufferFlags'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGAllocateBuffer::~QSSGAllocateBuffer()': the destructor: Python
    removes its C++ QSSGAllocateBuffer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGAllocateBuffer is created at the first use, not by
    'QSSGAllocateBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGAllocateBuffer back gives a copy the ritual made
    for Python, in a new cute QSSGAllocateBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGAllocateBuffer'

  #  Qt's '~QSSGAllocateBuffer()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGAllocateBuffer behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSSGAllocateBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGAllocateBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_format = Field()
  m_filterOp = Field()
  m_texCoordOp = Field()
  m_sizeMultiplier = Field()
  m_bufferFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGAllocateBuffer::m_name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGAllocateBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGAllocateBuffer::m_name
    address = self.uglySide.call('ritual_get_18QSSGAllocateBuffer6m_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_format.GET
  def _getM_format(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat
    QSSGAllocateBuffer::m_format' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGAllocateBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderTextureFormat
    #      QSSGAllocateBuffer::m_format
    address = self.uglySide.call('ritual_get_18QSSGAllocateBuffer8m_format')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  @m_filterOp.GET
  def _getM_filterOp(self) -> QSSGRenderTextureFilterOp:
    """
    Reads Qt's data member 'QSSGRenderTextureFilterOp
    QSSGAllocateBuffer::m_filterOp'.
    """
    #  reads the data member QSSGRenderTextureFilterOp
    #      QSSGAllocateBuffer::m_filterOp
    return QSSGRenderTextureFilterOp(self.uglySide.call(
        'ritual_get_18QSSGAllocateBuffer10m_filterOp',
    ))

  @m_texCoordOp.GET
  def _getM_texCoordOp(self) -> QSSGRenderTextureCoordOp:
    """
    Reads Qt's data member 'QSSGRenderTextureCoordOp
    QSSGAllocateBuffer::m_texCoordOp'.
    """
    #  reads the data member QSSGRenderTextureCoordOp
    #      QSSGAllocateBuffer::m_texCoordOp
    return QSSGRenderTextureCoordOp(self.uglySide.call(
        'ritual_get_18QSSGAllocateBuffer12m_texCoordOp',
    ))

  @m_sizeMultiplier.GET
  def _getM_sizeMultiplier(self) -> float:
    """
    Reads Qt's data member 'float QSSGAllocateBuffer::m_sizeMultiplier'.
    """
    #  reads the data member float QSSGAllocateBuffer::m_sizeMultiplier
    return self.uglySide.call(
        'ritual_get_18QSSGAllocateBuffer16m_sizeMultiplier',
    )

  @m_bufferFlags.GET
  def _getM_bufferFlags(self) -> QSSGAllocateBufferFlags:
    """
    Reads Qt's data member 'QSSGAllocateBufferFlags
    QSSGAllocateBuffer::m_bufferFlags' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGAllocateBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGAllocateBufferFlags
    #      QSSGAllocateBuffer::m_bufferFlags
    address = self.uglySide.call(
        'ritual_get_18QSSGAllocateBuffer13m_bufferFlags',
    )
    from . import QSSGAllocateBufferFlags
    return QSSGAllocateBufferFlags._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGAllocateBuffer::m_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray QSSGAllocateBuffer::m_name
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer6m_name', self._valueOf(value),
    )

  @m_format.SET
  def _setM_format(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGAllocateBuffer::m_format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('m_format', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat
    #      QSSGAllocateBuffer::m_format
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer8m_format', self._valueOf(value),
    )

  @m_filterOp.SET
  def _setM_filterOp(self, value: QSSGRenderTextureFilterOp) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFilterOp
    QSSGAllocateBuffer::m_filterOp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureFilterOp):
      raise TypeException('m_filterOp', value, QSSGRenderTextureFilterOp)
    #  writes the data member QSSGRenderTextureFilterOp
    #      QSSGAllocateBuffer::m_filterOp
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer10m_filterOp', value.value,
    )

  @m_texCoordOp.SET
  def _setM_texCoordOp(self, value: QSSGRenderTextureCoordOp) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureCoordOp
    QSSGAllocateBuffer::m_texCoordOp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureCoordOp):
      raise TypeException('m_texCoordOp', value, QSSGRenderTextureCoordOp)
    #  writes the data member QSSGRenderTextureCoordOp
    #      QSSGAllocateBuffer::m_texCoordOp
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer12m_texCoordOp', value.value,
    )

  @m_sizeMultiplier.SET
  def _setM_sizeMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGAllocateBuffer::m_sizeMultiplier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sizeMultiplier', value, int, float)
    #  writes the data member float QSSGAllocateBuffer::m_sizeMultiplier
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer16m_sizeMultiplier', value,
    )

  @m_bufferFlags.SET
  def _setM_bufferFlags(self, value: QSSGAllocateBufferFlags) -> None:
    """
    Writes Qt's data member 'QSSGAllocateBufferFlags
    QSSGAllocateBuffer::m_bufferFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGAllocateBufferFlags
    if not isinstance(value, QSSGAllocateBufferFlags):
      raise TypeException('m_bufferFlags', value, QSSGAllocateBufferFlags)
    #  writes the data member QSSGAllocateBufferFlags
    #      QSSGAllocateBuffer::m_bufferFlags
    self.uglySide.call(
        'ritual_set_18QSSGAllocateBuffer13m_bufferFlags',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGAllocateBuffer:
    """
    Gives a new QSSGAllocateBuffer made by Qt's copy constructor: a C++
    QSSGAllocateBuffer of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGAllocateBuffer(self)

  def __deepcopy__(self, memo: dict) -> QSSGAllocateBuffer:
    """As '__copy__': C++ copies a QSSGAllocateBuffer whole."""
    return QSSGAllocateBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAllocateBuffer::QSSGAllocateBuffer()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgallocatebuffer.html#QSSGAllocateBuffer
    """
    #  QSSGAllocateBuffer::QSSGAllocateBuffer()
    self._noteCreation(QSSGAllocateBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGAllocateBufferC1Ev',
    ))

  @overload(
      QByteArray, QSSGRenderTextureFormat, QSSGRenderTextureFilterOp,
      QSSGRenderTextureCoordOp, float, QSSGAllocateBufferFlags,
  )
  def __init__(
      self,
      inName: QByteArray,
      inFormat: QSSGRenderTextureFormat,
      inFilterOp: QSSGRenderTextureFilterOp,
      inCoordOp: QSSGRenderTextureCoordOp,
      inMultiplier: float,
      inFlags: QSSGAllocateBufferFlags,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAllocateBuffer::QSSGAllocateBuffer(const QByteArray &inName,
    QSSGRenderTextureFormat inFormat, QSSGRenderTextureFilterOp inFilterOp,
    QSSGRenderTextureCoordOp inCoordOp, float inMultiplier,
    QSSGAllocateBufferFlags inFlags)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgallocatebuffer.html#QSSGAllocateBuffer

    Parameters
    ----------

    inName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.

    inFilterOp : QSSGRenderTextureFilterOp
      Passed on as its number.

    inCoordOp : QSSGRenderTextureCoordOp
      Passed on as its number.

    inMultiplier : float
      Passed on as it is.

    inFlags : QSSGAllocateBufferFlags
      Passed on as a value: Qt reads the C++ QSSGAllocateBufferFlags, which
      stays Python's own.
    """
    #  QSSGAllocateBuffer::QSSGAllocateBuffer(const QByteArray &inName,
    #      QSSGRenderTextureFormat inFormat, QSSGRenderTextureFilterOp
    #      inFilterOp, QSSGRenderTextureCoordOp inCoordOp, float
    #      inMultiplier, QSSGAllocateBufferFlags inFlags)
    self._noteCreation(QSSGAllocateBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGAllocateBufferC1ERK10QByteArray23QSSGRenderTextureF'
        'ormat25QSSGRenderTextureFilterOp24QSSGRenderTextureCoordOpf23QSSGA'
        'llocateBufferFlags',
        self._valueOf(inName), self._valueOf(inFormat), inFilterOp.value,
        inCoordOp.value, inMultiplier, self._valueOf(inFlags),
    ))

  @overload(THIS)
  def __init__(self, command: QSSGAllocateBuffer) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAllocateBuffer::QSSGAllocateBuffer(const QSSGAllocateBuffer
    &command)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgallocatebuffer.html#QSSGAllocateBuffer

    Parameters
    ----------

    command : QSSGAllocateBuffer
      Passed on as a value: Qt reads the C++ QSSGAllocateBuffer, which stays
      Python's own.
    """
    #  QSSGAllocateBuffer::QSSGAllocateBuffer(const QSSGAllocateBuffer
    #      &command)
    self._noteCreation(QSSGAllocateBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGAllocateBufferC1ERKS_',
        self._valueOf(command),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGAllocateBuffer::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgallocatebuffer.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGAllocateBuffer::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK18QSSGAllocateBuffer8addDebugER6QDebug',
        self._addressOf(stream),
    )
