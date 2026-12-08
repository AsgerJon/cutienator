"""
QRhiRenderBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiResource, QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiRenderBuffer(QRhiResource):
  """
  The cute side of Qt's QRhiRenderBuffer: a plain Python object standing in
  front of one C++ QRhiRenderBuffer.

  It is built on the cute 'QRhiResource', as Qt's QRhiRenderBuffer is built
  on Qt's QRhiResource, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiRenderBuffer that has a ritual and that Python
  can call so far, 12 names in all: 'resourceType', 'type', 'setType',
  'pixelSize', 'setPixelSize', 'sampleCount', 'setSampleCount', 'flags',
  'setFlags', 'create', 'createFrom', 'backingFormat'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QRhiRenderBuffer
  that Python can read are attributes, 5 in all: 'm_type', 'm_pixelSize',
  'm_sampleCount', 'm_flags', 'm_backingFormatHint'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QRhiRenderBuffer is created at the first use, not by
    'QRhiRenderBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiRenderBuffer.
  """

  #  The enums Qt writes inside QRhiRenderBuffer, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QRhiRenderBuffer::Flag' of Qt, with the 1 names Qt gives
    in it. Qt names the type of its combinations 'QRhiRenderBuffer::Flags'.
    """

    UsedWithSwapChainOnly = 0x1

  Flags = Flag

  class Type(CuteNum):
    """
    The enum 'QRhiRenderBuffer::Type' of Qt, with the 2 names Qt gives in it.
    """

    DepthStencil = Kee[int](0)
    Color = Kee[int](1)

  #  The classes Qt writes inside QRhiRenderBuffer, each a class in here as
  #  in C++.

  class NativeRenderBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiRenderBuffer::NativeRenderBuffer: a plain
    Python object standing in front of one C++
    QRhiRenderBuffer::NativeRenderBuffer.

    C++ hands a QRhiRenderBuffer::NativeRenderBuffer around as a copy, so
    every C++ QRhiRenderBuffer::NativeRenderBuffer behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiRenderBuffer::NativeRenderBuffer yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiRenderBuffer::NativeRenderBuffer that Python can read are attributes,
    1 in all: 'object'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiRenderBuffer::NativeRenderBuffer::~NativeRenderBuffer()': the
      destructor: Python removes its C++ QRhiRenderBuffer::NativeRenderBuffer
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiRenderBuffer::NativeRenderBuffer is created at the first
      use, not by 'QRhiRenderBuffer::NativeRenderBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiRenderBuffer::NativeRenderBuffer back gives a
      copy the ritual made for Python, in a new cute
      QRhiRenderBuffer::NativeRenderBuffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiRenderBuffer::NativeRenderBuffer'

    #  Qt's '~QRhiRenderBuffer::NativeRenderBuffer()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QRhiRenderBuffer::NativeRenderBuffer behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN16QRhiRenderBuffer18NativeRenderBufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiRenderBuffer::NativeRenderBuffer, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    object = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64
      QRhiRenderBuffer::NativeRenderBuffer::object'.
      """
      #  reads the data member quint64
      #      QRhiRenderBuffer::NativeRenderBuffer::object
      return self.uglySide.call(
          'ritual_get_16QRhiRenderBuffer18NativeRenderBuffer6object',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QRhiRenderBuffer::NativeRenderBuffer::object'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64
      #      QRhiRenderBuffer::NativeRenderBuffer::object
      self.uglySide.call(
          'ritual_set_16QRhiRenderBuffer18NativeRenderBuffer6object', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeRenderBuffer:
      """
      Gives a new QRhiRenderBuffer::NativeRenderBuffer made by Qt's copy
      constructor: a C++ QRhiRenderBuffer::NativeRenderBuffer of its own,
      which Python owns, holding what this one holds.
      """
      return QRhiRenderBuffer.NativeRenderBuffer(self)

    def __deepcopy__(self, memo: dict) -> NativeRenderBuffer:
      """As '__copy__': C++ copies a QRhiRenderBuffer::NativeRenderBuffer whole."""
      return QRhiRenderBuffer.NativeRenderBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhirenderbuffer-nativerenderbuffer.html
      """
      #  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer()
      self._noteCreation(
          QRhiRenderBuffer.NativeRenderBuffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN16QRhiRenderBuffer18NativeRenderBufferC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiRenderBuffer.NativeRenderBuffer) -> None:
      """
      Notes what was given, for Qt's
      'QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
      QRhiRenderBuffer::NativeRenderBuffer &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhirenderbuffer-nativerenderbuffer.html

      Parameters
      ----------

      other : QRhiRenderBuffer.NativeRenderBuffer
        Passed on as a value: Qt reads the C++
        QRhiRenderBuffer::NativeRenderBuffer, which stays Python's own.
      """
      #  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
      #      QRhiRenderBuffer::NativeRenderBuffer &other)
      self._noteCreation(
          QRhiRenderBuffer.NativeRenderBuffer, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN16QRhiRenderBuffer18NativeRenderBufferC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiRenderBuffer'

  #  A C++ QRhiRenderBuffer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiRenderBuffer'

  #  The functions Qt calls itself that QRhiRenderBuffer is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN16QRhiRenderBuffer6createEv',
           ('bool', 'number', ''),
           ()),
      ),
      'createFrom': (
          ('_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBufferE',
           ('bool', 'number', ''),
           (
               ('address', 'value',
                'QtGui:QRhiRenderBuffer.NativeRenderBuffer'),
           )),
      ),
      'backingFormat': (
          ('_ZNK16QRhiRenderBuffer13backingFormatEv',
           ('int', 'enum', 'QtGui:QRhiTexture.Format'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiRenderBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_pixelSize = Field()
  m_sampleCount = Field()
  m_flags = Field()
  m_backingFormatHint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QRhiRenderBuffer::Type QRhiRenderBuffer::m_type'.
    """
    #  reads the data member Type QRhiRenderBuffer::m_type
    return QRhiRenderBuffer.Type(self.uglySide.call(
        'ritual_get_16QRhiRenderBuffer6m_type',
    ))

  @m_pixelSize.GET
  def _getM_pixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QRhiRenderBuffer::m_pixelSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiRenderBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QRhiRenderBuffer::m_pixelSize
    address = self.uglySide.call(
        'ritual_get_16QRhiRenderBuffer11m_pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_sampleCount.GET
  def _getM_sampleCount(self) -> int:
    """
    Reads Qt's data member 'int QRhiRenderBuffer::m_sampleCount'.
    """
    #  reads the data member int QRhiRenderBuffer::m_sampleCount
    return self.uglySide.call('ritual_get_16QRhiRenderBuffer13m_sampleCount')

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QRhiRenderBuffer::Flags
    QRhiRenderBuffer::m_flags'.
    """
    #  reads the data member Flags QRhiRenderBuffer::m_flags
    return QRhiRenderBuffer.Flags(self.uglySide.call(
        'ritual_get_16QRhiRenderBuffer7m_flags',
    ))

  @m_backingFormatHint.GET
  def _getM_backingFormatHint(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format
    QRhiRenderBuffer::m_backingFormatHint'.
    """
    #  reads the data member QRhiTexture::Format
    #      QRhiRenderBuffer::m_backingFormatHint
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_16QRhiRenderBuffer19m_backingFormatHint',
    ))

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiRenderBuffer::resourceType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiRenderBuffer::resourceType() const
    ritual = 'ritual_ZNK16QRhiRenderBuffer12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QRhiRenderBuffer12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  def type(self) -> Type:
    """
    Calls Qt's 'Type QRhiRenderBuffer::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QRhiRenderBuffer::type() const
    return QRhiRenderBuffer.Type(self.uglySide.call(
        'ritual_ZNK16QRhiRenderBuffer4typeEv',
    ))

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiRenderBuffer::pixelSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#pixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiRenderBuffer::pixelSize() const
    address = self.uglySide.call('ritual_ZNK16QRhiRenderBuffer9pixelSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def sampleCount(self) -> int:
    """
    Calls Qt's 'int QRhiRenderBuffer::sampleCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#sampleCount
    """
    #  int QRhiRenderBuffer::sampleCount() const
    return self.uglySide.call('ritual_ZNK16QRhiRenderBuffer11sampleCountEv')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiRenderBuffer::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiRenderBuffer::flags() const
    return QRhiRenderBuffer.Flags(self.uglySide.call(
        'ritual_ZNK16QRhiRenderBuffer5flagsEv',
    ))

  @abstract
  def backingFormat(self) -> QRhiTexture.Format:
    """
    Qt's 'QRhiTexture::Format QRhiRenderBuffer::backingFormat() const', an
    abstract method: a class built on QRhiRenderBuffer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderbuffer.html#backingFormat

    Returns
    -------

    QRhiTexture.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiTexture.Format(number)' gives.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer::Type
    QRhiRenderBuffer::m_type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QRhiRenderBuffer.Type):
      raise TypeException('m_type', value, QRhiRenderBuffer.Type)
    #  writes the data member Type QRhiRenderBuffer::m_type
    self.uglySide.call('ritual_set_16QRhiRenderBuffer6m_type', value.value)

  @m_pixelSize.SET
  def _setM_pixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QRhiRenderBuffer::m_pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_pixelSize', value, QSize)
    #  writes the data member QSize QRhiRenderBuffer::m_pixelSize
    self.uglySide.call(
        'ritual_set_16QRhiRenderBuffer11m_pixelSize', self._valueOf(value),
    )

  @m_sampleCount.SET
  def _setM_sampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiRenderBuffer::m_sampleCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sampleCount', value, int)
    #  writes the data member int QRhiRenderBuffer::m_sampleCount
    self.uglySide.call('ritual_set_16QRhiRenderBuffer13m_sampleCount', value)

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer::Flags
    QRhiRenderBuffer::m_flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QRhiRenderBuffer.Flags):
      raise TypeException('m_flags', value, QRhiRenderBuffer.Flags)
    #  writes the data member Flags QRhiRenderBuffer::m_flags
    self.uglySide.call('ritual_set_16QRhiRenderBuffer7m_flags', value.value)

  @m_backingFormatHint.SET
  def _setM_backingFormatHint(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format
    QRhiRenderBuffer::m_backingFormatHint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('m_backingFormatHint', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format
    #      QRhiRenderBuffer::m_backingFormatHint
    self.uglySide.call(
        'ritual_set_16QRhiRenderBuffer19m_backingFormatHint', value.value,
    )

  @overload(Type)
  def setType(self, t: Type) -> None:
    """
    Calls Qt's 'void QRhiRenderBuffer::setType(Type t)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#setType

    Parameters
    ----------

    t : Type
      Passed on as its number.
    """
    #  void QRhiRenderBuffer::setType(Type t)
    self.uglySide.call(
        'ritual_ZN16QRhiRenderBuffer7setTypeENS_4TypeE', t.value,
    )

  @overload(QSize)
  def setPixelSize(self, sz: QSize) -> None:
    """
    Calls Qt's 'void QRhiRenderBuffer::setPixelSize(const QSize &sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#setPixelSize

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRhiRenderBuffer::setPixelSize(const QSize &sz)
    self.uglySide.call(
        'ritual_ZN16QRhiRenderBuffer12setPixelSizeERK5QSize',
        self._valueOf(sz),
    )

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """
    Calls Qt's 'void QRhiRenderBuffer::setSampleCount(int s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderbuffer.html#setSampleCount

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QRhiRenderBuffer::setSampleCount(int s)
    self.uglySide.call('ritual_ZN16QRhiRenderBuffer14setSampleCountEi', s)

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """
    Calls Qt's 'void QRhiRenderBuffer::setFlags(Flags f)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#setFlags

    Parameters
    ----------

    f : Flags
      Passed on as its number.
    """
    #  void QRhiRenderBuffer::setFlags(Flags f)
    self.uglySide.call(
        'ritual_ZN16QRhiRenderBuffer8setFlagsE6QFlagsINS_4FlagEE', f.value,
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

  @overload(QRhiImplementation, Type, QSize, int, Flags, QRhiTexture.Format)
  @overload(NoneType, Type, QSize, int, Flags, QRhiTexture.Format)
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      type_: Type,
      pixelSize_: QSize,
      sampleCount_: int,
      flags_: Flags,
      backingFormatHint_: QRhiTexture.Format,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiRenderBuffer::QRhiRenderBuffer(QRhiImplementation *rhi, Type type_,
    const QSize &pixelSize_, int sampleCount_, Flags flags_,
    QRhiTexture::Format backingFormatHint_)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderbuffer.html#QRhiRenderBuffer

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type_ : Type
      Passed on as its number.

    pixelSize_ : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount_ : int
      Passed on as it is.

    flags_ : Flags
      Passed on as its number.

    backingFormatHint_ : QRhiTexture.Format
      Passed on as its number.
    """
    #  QRhiRenderBuffer::QRhiRenderBuffer(QRhiImplementation *rhi, Type
    #      type_, const QSize &pixelSize_, int sampleCount_, Flags flags_,
    #      QRhiTexture::Format backingFormatHint_)
    self._noteCreation(QRhiRenderBuffer, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QRhiRenderBufferC1EP18QRhiImplementationNS_4TypeERK5QSi'
        'zei6QFlagsINS_4FlagEEN11QRhiTexture6FormatE',
        self._addressOf(rhi), type_.value, self._valueOf(pixelSize_),
        sampleCount_, flags_.value, backingFormatHint_.value,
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

  @abstract
  def create(self) -> bool:
    """
    Qt's 'bool QRhiRenderBuffer::create()', an abstract method: a class built
    on QRhiRenderBuffer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#create
    """

  @overload(NativeRenderBuffer)
  def createFrom(self, src: NativeRenderBuffer) -> bool:
    """
    Calls Qt's 'bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhirenderbuffer.html#createFrom

    Parameters
    ----------

    src : NativeRenderBuffer
      Passed on as a value: Qt reads the C++
      QRhiRenderBuffer::NativeRenderBuffer, which stays Python's own.
    """
    #  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
    ritual = (
        'ritual_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBufferE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBuf'
          'ferE')
    return self.uglySide.call(ritual, self._valueOf(src))


#  Qt's 'QList<QRhiRenderBuffer *>': the list of QRhiRenderBuffer, which
#  'QList[QRhiRenderBuffer]' gives. It is made here, so that there is one as
#  soon as there can be a QRhiRenderBuffer.
QList.createSpecialization(
    QRhiRenderBuffer, 'address',
    make='ritual_list_make_QRhiRenderBuffer_ptr',
    add='ritual_list_add_QRhiRenderBuffer_ptr',
    size='ritual_list_size_QRhiRenderBuffer_ptr',
    at='ritual_list_at_QRhiRenderBuffer_ptr',
    drop='ritual_list_drop_QRhiRenderBuffer_ptr',
)
