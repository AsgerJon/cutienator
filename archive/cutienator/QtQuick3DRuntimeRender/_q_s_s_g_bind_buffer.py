"""
QSSGBindBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGBindBuffer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGBindBuffer(QSSGCommand):
  """
  The cute side of Qt's QSSGBindBuffer: a plain Python object standing in
  front of one C++ QSSGBindBuffer.

  It is built on the cute 'QSSGCommand', as Qt's QSSGBindBuffer is built on
  Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGBindBuffer around as a copy, so every C++ QSSGBindBuffer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGBindBuffer that has a ritual and that Python can
  call so far, 1 name in all: 'addDebug'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGBindBuffer that Python
  can read are attributes, 1 in all: 'm_bufferName'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBindBuffer::~QSSGBindBuffer()': the destructor: Python removes
    its C++ QSSGBindBuffer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGBindBuffer is created at the first use, not by
    'QSSGBindBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBindBuffer back gives a copy the ritual made for
    Python, in a new cute QSSGBindBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBindBuffer'

  #  What C++ makes a QSSGBindBuffer of, unasked, where a QSSGBindBuffer is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSSGBindBuffer is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QSSGBindBuffer()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGBindBuffer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSSGBindBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBindBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_bufferName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferName.GET
  def _getM_bufferName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGBindBuffer::m_bufferName' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGBindBuffer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray QSSGBindBuffer::m_bufferName
    address = self.uglySide.call('ritual_get_14QSSGBindBuffer12m_bufferName')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferName.SET
  def _setM_bufferName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGBindBuffer::m_bufferName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_bufferName', value, QByteArray)
    #  writes the data member QByteArray QSSGBindBuffer::m_bufferName
    self.uglySide.call(
        'ritual_set_14QSSGBindBuffer12m_bufferName', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBindBuffer:
    """
    Gives a new QSSGBindBuffer made by Qt's copy constructor: a C++
    QSSGBindBuffer of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGBindBuffer(self)

  def __deepcopy__(self, memo: dict) -> QSSGBindBuffer:
    """As '__copy__': C++ copies a QSSGBindBuffer whole."""
    return QSSGBindBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, inBufName: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindBuffer::QSSGBindBuffer(const
    QByteArray &inBufName)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindbuffer.html#QSSGBindBuffer

    Parameters
    ----------

    inBufName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QSSGBindBuffer::QSSGBindBuffer(const QByteArray &inBufName)
    self._noteCreation(QSSGBindBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGBindBufferC1ERK10QByteArray',
        self._valueOf(inBufName),
    ))

  @overload(THIS)
  def __init__(self, command: QSSGBindBuffer) -> None:
    """
    Notes what was given, for Qt's 'QSSGBindBuffer::QSSGBindBuffer(const
    QSSGBindBuffer &command)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindbuffer.html#QSSGBindBuffer

    Parameters
    ----------

    command : QSSGBindBuffer
      Passed on as a value: Qt reads the C++ QSSGBindBuffer, which stays
      Python's own.
    """
    #  QSSGBindBuffer::QSSGBindBuffer(const QSSGBindBuffer &command)
    self._noteCreation(QSSGBindBuffer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGBindBufferC1ERKS_',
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
    Calls Qt's 'void QSSGBindBuffer::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbindbuffer.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGBindBuffer::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK14QSSGBindBuffer8addDebugER6QDebug',
        self._addressOf(stream),
    )
