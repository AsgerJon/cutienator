"""
QSSGColorAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGColorAttachment to be private: it declares the class in a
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
from . import CommandType, QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QDebug
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGColorAttachment(QSSGCommand):
  """
  The cute side of Qt's QSSGColorAttachment: a plain Python object standing
  in front of one C++ QSSGColorAttachment.

  It is built on the cute 'QSSGCommand', as Qt's QSSGColorAttachment is built
  on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGColorAttachment around as a copy, so every C++
  QSSGColorAttachment behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGColorAttachment that has a ritual and that
  Python can call so far, 2 names in all: 'addDebug', 'format'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGColorAttachment that Python can read are attributes, 2 in all:
  'm_name', 'm_textureCmd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGColorAttachment::~QSSGColorAttachment()': the destructor:
    Python removes its C++ QSSGColorAttachment by it, and has no other use
    for it.
  - Qt's 'writes the data member QSSGAllocateTexturePtr
    QSSGColorAttachment::m_textureCmd': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGColorAttachment is created at the first use, not by
    'QSSGColorAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGColorAttachment back gives a copy the ritual made
    for Python, in a new cute QSSGColorAttachment.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGColorAttachment'

  #  What C++ makes a QSSGColorAttachment of, unasked, where a
  #  QSSGColorAttachment is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSSGColorAttachment is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QSSGColorAttachment()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGColorAttachment behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGColorAttachmentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGColorAttachment, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_textureCmd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGColorAttachment::m_name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGColorAttachment. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGColorAttachment::m_name
    address = self.uglySide.call('ritual_get_19QSSGColorAttachment6m_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_textureCmd.GET
  def _getM_textureCmd(self) -> Optional[QSSGAllocateTexture]:
    """
    Reads Qt's data member 'QSSGAllocateTexturePtr
    QSSGColorAttachment::m_textureCmd'.
    """
    #  reads the data member QSSGAllocateTexturePtr
    #      QSSGColorAttachment::m_textureCmd
    address = self.uglySide.call(
        'ritual_get_19QSSGColorAttachment12m_textureCmd',
    )
    from . import QSSGAllocateTexture
    return QSSGAllocateTexture._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGColorAttachment__ssp_QSSGAllocateTexture')

  def format(self) -> QSSGRenderTextureFormat:
    """
    Calls Qt's 'QSSGRenderTextureFormat QSSGColorAttachment::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcolorattachment.html#format

    Returns
    -------

    QSSGRenderTextureFormat
      A new cute QSSGRenderTextureFormat around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderTextureFormat QSSGColorAttachment::format() const
    address = self.uglySide.call('ritual_ZNK19QSSGColorAttachment6formatEv')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGColorAttachment::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray QSSGColorAttachment::m_name
    self.uglySide.call(
        'ritual_set_19QSSGColorAttachment6m_name', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGColorAttachment:
    """
    Gives a new QSSGColorAttachment made by Qt's copy constructor: a C++
    QSSGColorAttachment of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGColorAttachment(self)

  def __deepcopy__(self, memo: dict) -> QSSGColorAttachment:
    """As '__copy__': C++ copies a QSSGColorAttachment whole."""
    return QSSGColorAttachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, name: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcolorattachment.html#QSSGColorAttachment

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name)
    self._noteCreation(QSSGColorAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGColorAttachmentC1ERK10QByteArray',
        self._valueOf(name),
    ))

  @overload(QByteArray, CommandType)
  def __init__(self, name: QByteArray, type: CommandType) -> None:
    """
    Notes what was given, for Qt's
    'QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name,
    CommandType type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcolorattachment.html#QSSGColorAttachment

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : CommandType
      Passed on as its number.
    """
    #  QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name,
    #      CommandType type)
    self._noteCreation(QSSGColorAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGColorAttachmentC1ERK10QByteArray11CommandType',
        self._valueOf(name), type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGColorAttachment) -> None:
    """
    Notes what was given, for Qt's
    'QSSGColorAttachment::QSSGColorAttachment(const QSSGColorAttachment
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcolorattachment.html#QSSGColorAttachment

    Parameters
    ----------

    other : QSSGColorAttachment
      Passed on as a value: Qt reads the C++ QSSGColorAttachment, which stays
      Python's own.
    """
    #  QSSGColorAttachment::QSSGColorAttachment(const QSSGColorAttachment
    #      &other)
    self._noteCreation(QSSGColorAttachment, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGColorAttachmentC1ERKS_',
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGColorAttachment::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcolorattachment.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGColorAttachment::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK19QSSGColorAttachment8addDebugER6QDebug',
        self._addressOf(stream),
    )
